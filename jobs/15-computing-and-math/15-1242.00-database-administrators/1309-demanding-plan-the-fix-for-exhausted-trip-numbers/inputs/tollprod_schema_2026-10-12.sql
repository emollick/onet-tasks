--
-- PostgreSQL database dump
--

\restrict 6SkwBbib00a3wyq2tCOxpaYfiJ2OdQu05Uhph90iLYbl0wuS8pmLXNqBiZgbdUj

-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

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
-- Name: account; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA account;


ALTER SCHEMA account OWNER TO tollprod_owner;

--
-- Name: audit; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA audit;


ALTER SCHEMA audit OWNER TO tollprod_owner;

--
-- Name: billing; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA billing;


ALTER SCHEMA billing OWNER TO tollprod_owner;

--
-- Name: enforcement; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA enforcement;


ALTER SCHEMA enforcement OWNER TO tollprod_owner;

--
-- Name: interop; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA interop;


ALTER SCHEMA interop OWNER TO tollprod_owner;

--
-- Name: ops; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA ops;


ALTER SCHEMA ops OWNER TO tollprod_owner;

--
-- Name: ref; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA ref;


ALTER SCHEMA ref OWNER TO tollprod_owner;

--
-- Name: roadside; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA roadside;


ALTER SCHEMA roadside OWNER TO tollprod_owner;

--
-- Name: toll; Type: SCHEMA; Schema: -; Owner: tollprod_owner
--

CREATE SCHEMA toll;


ALTER SCHEMA toll OWNER TO tollprod_owner;

--
-- Name: trip_ack; Type: TYPE; Schema: interop; Owner: tollprod_owner
--

CREATE TYPE interop.trip_ack AS (
	home_trip_no integer,
	home_date date,
	disposition character(2),
	amount_cents integer
);


ALTER TYPE interop.trip_ack OWNER TO tollprod_owner;

--
-- Name: trip_key; Type: DOMAIN; Schema: toll; Owner: tollprod_owner
--

CREATE DOMAIN toll.trip_key AS integer
	CONSTRAINT trip_key_positive CHECK ((VALUE > 0));


ALTER DOMAIN toll.trip_key OWNER TO tollprod_owner;

--
-- Name: DOMAIN trip_key; Type: COMMENT; Schema: toll; Owner: tollprod_owner
--

COMMENT ON DOMAIN toll.trip_key IS 'Trip number where the trip row itself may have been written off';


--
-- Name: adjust_balance(bigint, integer, character varying); Type: FUNCTION; Schema: account; Owner: tollprod_owner
--

CREATE FUNCTION account.adjust_balance(p_account bigint, p_cents integer, p_kind character varying) RETURNS bigint
    LANGUAGE sql
    AS $$
  INSERT INTO account.ledger(account_id, kind, amount_cents) VALUES (p_account, p_kind, p_cents);
  UPDATE account.account SET balance_cents = balance_cents + p_cents WHERE account_id = p_account RETURNING balance_cents;
$$;


ALTER FUNCTION account.adjust_balance(p_account bigint, p_cents integer, p_kind character varying) OWNER TO tollprod_owner;

--
-- Name: add_invoice_line(bigint, integer, date, integer); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.add_invoice_line(p_invoice_id bigint, p_trip_id integer, p_trip_date date, p_amount_cents integer) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE v_line integer;
BEGIN
  INSERT INTO billing.invoice_line(invoice_id, trip_id, trip_date, amount_cents)
  VALUES (p_invoice_id, p_trip_id, p_trip_date, p_amount_cents)
  RETURNING invoice_line_id INTO v_line;
  UPDATE toll.trip SET trip_status = 'B' WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  RETURN v_line;
END $$;


ALTER FUNCTION billing.add_invoice_line(p_invoice_id bigint, p_trip_id integer, p_trip_date date, p_amount_cents integer) OWNER TO tollprod_owner;

--
-- Name: credit_line(integer, integer, character varying, character varying); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.credit_line(p_line_id integer, p_cents integer, p_reason character varying, p_who character varying) RETURNS integer
    LANGUAGE sql
    AS $$
  INSERT INTO billing.line_credit(invoice_line_id, credit_cents, reason_code, issued_by) VALUES (p_line_id, p_cents, p_reason, p_who) RETURNING credit_id;
$$;


ALTER FUNCTION billing.credit_line(p_line_id integer, p_cents integer, p_reason character varying, p_who character varying) OWNER TO tollprod_owner;

--
-- Name: post_payment(bigint, bigint, integer, character varying); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.post_payment(p_account bigint, p_invoice bigint, p_cents integer, p_method character varying) RETURNS integer
    LANGUAGE sql
    AS $$
  INSERT INTO billing.payment(account_id, invoice_id, amount_cents, method, received_at) VALUES (p_account, p_invoice, p_cents, p_method, now()) RETURNING payment_id;
$$;


ALTER FUNCTION billing.post_payment(p_account bigint, p_invoice bigint, p_cents integer, p_method character varying) OWNER TO tollprod_owner;

--
-- Name: render_batch(integer, bigint); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.render_batch(p_cycle integer, p_account bigint) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_trips integer[];
  v_batch integer;
BEGIN
  SELECT array_agg(l.trip_id ORDER BY l.trip_date, l.trip_id) INTO v_trips
    FROM billing.invoice_line l JOIN billing.invoice i USING (invoice_id)
   WHERE i.cycle_id = p_cycle AND i.account_id = p_account AND l.line_kind = 'T';
  INSERT INTO billing.statement_batch(cycle_id, account_id, trip_list) VALUES (p_cycle, p_account, coalesce(v_trips,'{}')) RETURNING batch_id INTO v_batch;
  RETURN v_batch;
END $$;


ALTER FUNCTION billing.render_batch(p_cycle integer, p_account bigint) OWNER TO tollprod_owner;

--
-- Name: roll_invoice_total(); Type: FUNCTION; Schema: billing; Owner: tollprod_owner
--

CREATE FUNCTION billing.roll_invoice_total() RETURNS trigger
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
BEGIN
  IF TG_OP IN ('UPDATE','DELETE') THEN
    UPDATE billing.invoice SET total_cents = total_cents - OLD.amount_cents WHERE invoice_id = OLD.invoice_id;
  END IF;
  IF TG_OP IN ('INSERT','UPDATE') THEN
    UPDATE billing.invoice SET total_cents = total_cents + NEW.amount_cents WHERE invoice_id = NEW.invoice_id;
  END IF;
  RETURN NULL;
END $$;


ALTER FUNCTION billing.roll_invoice_total() OWNER TO tollprod_owner;

--
-- Name: open_case(character, character varying, integer[], bigint); Type: FUNCTION; Schema: enforcement; Owner: tollprod_owner
--

CREATE FUNCTION enforcement.open_case(p_state character, p_plate character varying, p_trips integer[], p_balance bigint) RETURNS integer
    LANGUAGE sql
    AS $$
  INSERT INTO enforcement.violation_case(plate_state, plate_no, opened_on, lead_trip, trip_count, balance_cents, stage)
  VALUES (p_state, p_plate, current_date, p_trips[1], cardinality(p_trips), p_balance, 'NOTICE1') RETURNING case_id;
$$;


ALTER FUNCTION enforcement.open_case(p_state character, p_plate character varying, p_trips integer[], p_balance bigint) OWNER TO tollprod_owner;

--
-- Name: apply_acks(smallint, interop.trip_ack[]); Type: FUNCTION; Schema: interop; Owner: tollprod_owner
--

CREATE FUNCTION interop.apply_acks(p_partner smallint, p_acks interop.trip_ack[]) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  a interop.trip_ack;
  n integer := 0;
BEGIN
  FOREACH a IN ARRAY p_acks LOOP
    UPDATE interop.away_trip SET disposition = a.disposition
     WHERE partner_id = p_partner AND home_ref = a.home_trip_no AND home_date = a.home_date;
    n := n + 1;
  END LOOP;
  RETURN n;
END $$;


ALTER FUNCTION interop.apply_acks(p_partner smallint, p_acks interop.trip_ack[]) OWNER TO tollprod_owner;

--
-- Name: build_outbound(smallint, integer); Type: FUNCTION; Schema: interop; Owner: tollprod_owner
--

CREATE FUNCTION interop.build_outbound(p_partner smallint, p_file_id integer) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_last integer;
  v_hi   integer;
  n      integer;
BEGIN
  SELECT last_trip_id INTO v_last FROM interop.outbound_watermark WHERE partner_id = p_partner FOR UPDATE;
  INSERT INTO interop.away_trip(partner_id, home_ref, home_date, tag_serial, amount_cents, file_id)
  SELECT p_partner, home_trip_no, home_date, tag_serial, amount_cents, p_file_id
    FROM interop.v_outbound_trip WHERE home_trip_no > v_last AND home_date >= current_date - 10 ORDER BY home_trip_no;
  GET DIAGNOSTICS n = ROW_COUNT;
  SELECT max(home_ref) INTO v_hi FROM interop.away_trip WHERE file_id = p_file_id;
  UPDATE interop.outbound_watermark SET last_trip_id = greatest(v_last, coalesce(v_hi, v_last)), last_file_seq = last_file_seq + 1, updated_at = now() WHERE partner_id = p_partner;
  RETURN n;
END $$;


ALTER FUNCTION interop.build_outbound(p_partner smallint, p_file_id integer) OWNER TO tollprod_owner;

--
-- Name: note_job(character varying, character varying, text); Type: FUNCTION; Schema: ops; Owner: tollprod_owner
--

CREATE FUNCTION ops.note_job(p_job character varying, p_result character varying, p_detail text) RETURNS void
    LANGUAGE sql
    AS $$
  INSERT INTO ops.job_run(job_name, started_at, ended_at, result, detail) VALUES (p_job, now(), now(), p_result, p_detail);
$$;


ALTER FUNCTION ops.note_job(p_job character varying, p_result character varying, p_detail text) OWNER TO tollprod_owner;

--
-- Name: adjust_fare(integer, date, integer, character varying, character varying); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.adjust_fare(p_trip_id integer, p_trip_date date, p_new_cents integer, p_reason character varying, p_who character varying) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_old integer;
  v_adj integer;
BEGIN
  PERFORM toll.lock_trip(p_trip_id);
  SELECT fare_cents INTO STRICT v_old FROM toll.trip WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  UPDATE toll.trip SET fare_cents = p_new_cents WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  INSERT INTO toll.trip_adjustment(trip_id, trip_date, reason_code, old_fare_cents, new_fare_cents, adjusted_by)
  VALUES (p_trip_id, p_trip_date, p_reason, v_old, p_new_cents, p_who) RETURNING adjustment_id INTO v_adj;
  RETURN v_adj;
END $$;


ALTER FUNCTION toll.adjust_fare(p_trip_id integer, p_trip_date date, p_new_cents integer, p_reason character varying, p_who character varying) OWNER TO tollprod_owner;

--
-- Name: ensure_trip_partition(integer); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.ensure_trip_partition(p_months_ahead integer DEFAULT 3) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_from date := (date_trunc('month', current_date) + make_interval(months => p_months_ahead))::date;
  v_name text := format('trip_y%sm%s', to_char(v_from,'YYYY'), to_char(v_from,'MM'));
BEGIN
  IF to_regclass('toll.' || v_name) IS NOT NULL THEN
    RETURN v_name || ' already there';
  END IF;
  EXECUTE format('CREATE TABLE toll.%I PARTITION OF toll.trip FOR VALUES FROM (%L) TO (%L) WITH (fillfactor=90, autovacuum_vacuum_scale_factor=0.02)',
                 v_name, v_from, (v_from + interval '1 month')::date);
  RETURN v_name || ' created';
END $$;


ALTER FUNCTION toll.ensure_trip_partition(p_months_ahead integer) OWNER TO tollprod_owner;

--
-- Name: format_trip_no(integer); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.format_trip_no(p_trip_id integer) RETURNS text
    LANGUAGE sql IMMUTABLE
    AS $$
  SELECT 'BC' || lpad(p_trip_id::text, 10, '0');
$$;


ALTER FUNCTION toll.format_trip_no(p_trip_id integer) OWNER TO tollprod_owner;

--
-- Name: lock_trip(integer); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.lock_trip(p_trip_id integer) RETURNS void
    LANGUAGE sql
    AS $$
  SELECT pg_advisory_xact_lock(4102, p_trip_id);
$$;


ALTER FUNCTION toll.lock_trip(p_trip_id integer) OWNER TO tollprod_owner;

--
-- Name: log_trip_change(); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.log_trip_change() RETURNS trigger
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
BEGIN
  INSERT INTO audit.trip_change(trip_id, trip_date, changed_by, before_row, after_row)
  VALUES (OLD.trip_id, OLD.trip_date, session_user, to_jsonb(OLD), to_jsonb(NEW));
  RETURN NULL;
END $$;


ALTER FUNCTION toll.log_trip_change() OWNER TO tollprod_owner;

--
-- Name: post_trip(integer, timestamp with time zone, bigint, bigint, character, character varying, smallint, integer, character); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.post_trip(p_lane_id integer, p_passage_ts timestamp with time zone, p_account_id bigint, p_tag_id bigint, p_plate_state character, p_plate_no character varying, p_axle smallint, p_fare_cents integer, p_payment_kind character) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_trip_id integer;
  v_date    date := (p_passage_ts AT TIME ZONE 'America/Chicago')::date;
  v_plaza   smallint;
BEGIN
  SELECT plaza_id INTO STRICT v_plaza FROM roadside.lane WHERE lane_id = p_lane_id;
  INSERT INTO toll.trip(trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no, axle_class, fare_cents, payment_kind)
  VALUES (v_date, v_plaza, p_lane_id, p_passage_ts, p_account_id, p_tag_id, p_plate_state, p_plate_no, p_axle, p_fare_cents, p_payment_kind)
  ON CONFLICT (lane_id, passage_ts, trip_date) DO NOTHING
  RETURNING trip_id INTO v_trip_id;
  IF v_trip_id IS NULL THEN   -- lane sent it again
    SELECT trip_id INTO v_trip_id FROM toll.trip
     WHERE lane_id = p_lane_id AND passage_ts = p_passage_ts AND trip_date = v_date;
  END IF;
  RETURN v_trip_id;
END $$;


ALTER FUNCTION toll.post_trip(p_lane_id integer, p_passage_ts timestamp with time zone, p_account_id bigint, p_tag_id bigint, p_plate_state character, p_plate_no character varying, p_axle smallint, p_fare_cents integer, p_payment_kind character) OWNER TO tollprod_owner;

--
-- Name: refuse_delete(); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.refuse_delete() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  RAISE EXCEPTION 'trips are voided, not deleted (trip %)', OLD.trip_id;
END $$;


ALTER FUNCTION toll.refuse_delete() OWNER TO tollprod_owner;

--
-- Name: touch_last_modified(); Type: FUNCTION; Schema: toll; Owner: tollprod_owner
--

CREATE FUNCTION toll.touch_last_modified() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  NEW.last_modified := now();
  RETURN NEW;
END $$;


ALTER FUNCTION toll.touch_last_modified() OWNER TO tollprod_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: account; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.account (
    account_id bigint NOT NULL,
    account_no character varying(14) NOT NULL,
    account_kind character(1) NOT NULL,
    status character(1) DEFAULT 'A'::bpchar NOT NULL,
    balance_cents bigint DEFAULT 0 NOT NULL,
    low_balance_cents integer DEFAULT 1000 NOT NULL,
    opened_on date NOT NULL,
    closed_on date,
    last_modified timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE account.account OWNER TO tollprod_owner;

--
-- Name: account_account_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.account_account_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.account_account_id_seq OWNER TO tollprod_owner;

--
-- Name: account_account_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.account_account_id_seq OWNED BY account.account.account_id;


--
-- Name: address; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.address (
    address_id bigint NOT NULL,
    account_id bigint NOT NULL,
    line1 character varying(120),
    line2 character varying(120),
    city character varying(60),
    state character(2),
    zip character varying(10),
    kind character(1) NOT NULL
);


ALTER TABLE account.address OWNER TO tollprod_owner;

--
-- Name: address_address_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.address_address_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.address_address_id_seq OWNER TO tollprod_owner;

--
-- Name: address_address_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.address_address_id_seq OWNED BY account.address.address_id;


--
-- Name: auto_replenish; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.auto_replenish (
    account_id bigint NOT NULL,
    trigger_cents integer NOT NULL,
    amount_cents integer NOT NULL,
    token_ref character varying(40)
);


ALTER TABLE account.auto_replenish OWNER TO tollprod_owner;

--
-- Name: contact_log; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.contact_log (
    contact_id bigint NOT NULL,
    account_id bigint NOT NULL,
    channel character varying(10),
    contacted_at timestamp with time zone,
    agent character varying(40),
    notes text
);


ALTER TABLE account.contact_log OWNER TO tollprod_owner;

--
-- Name: contact_log_contact_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.contact_log_contact_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.contact_log_contact_id_seq OWNER TO tollprod_owner;

--
-- Name: contact_log_contact_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.contact_log_contact_id_seq OWNED BY account.contact_log.contact_id;


--
-- Name: holder; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.holder (
    holder_id bigint NOT NULL,
    account_id bigint NOT NULL,
    full_name character varying(120) NOT NULL,
    email character varying(160),
    phone character varying(20),
    is_primary boolean DEFAULT false NOT NULL
);


ALTER TABLE account.holder OWNER TO tollprod_owner;

--
-- Name: holder_holder_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.holder_holder_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.holder_holder_id_seq OWNER TO tollprod_owner;

--
-- Name: holder_holder_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.holder_holder_id_seq OWNED BY account.holder.holder_id;


--
-- Name: ledger; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.ledger (
    ledger_id bigint NOT NULL,
    account_id bigint NOT NULL,
    entry_ts timestamp with time zone DEFAULT now() NOT NULL,
    kind character varying(10) NOT NULL,
    amount_cents integer NOT NULL,
    ref_kind character(1),
    ref_no bigint
);


ALTER TABLE account.ledger OWNER TO tollprod_owner;

--
-- Name: COLUMN ledger.ref_no; Type: COMMENT; Schema: account; Owner: tollprod_owner
--

COMMENT ON COLUMN account.ledger.ref_no IS 'Trip, payment or credit number depending on ref_kind';


--
-- Name: ledger_ledger_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.ledger_ledger_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.ledger_ledger_id_seq OWNER TO tollprod_owner;

--
-- Name: ledger_ledger_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.ledger_ledger_id_seq OWNED BY account.ledger.ledger_id;


--
-- Name: tag; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.tag (
    tag_id bigint NOT NULL,
    tag_serial character varying(20) NOT NULL,
    account_id bigint,
    issued_on date,
    status character(1) NOT NULL
);


ALTER TABLE account.tag OWNER TO tollprod_owner;

--
-- Name: tag_tag_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.tag_tag_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.tag_tag_id_seq OWNER TO tollprod_owner;

--
-- Name: tag_tag_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.tag_tag_id_seq OWNED BY account.tag.tag_id;


--
-- Name: v_low_balance; Type: VIEW; Schema: account; Owner: tollprod_owner
--

CREATE VIEW account.v_low_balance AS
 SELECT account_id,
    account_no,
    balance_cents
   FROM account.account
  WHERE ((balance_cents < low_balance_cents) AND (status = 'A'::bpchar));


ALTER VIEW account.v_low_balance OWNER TO tollprod_owner;

--
-- Name: payment; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.payment (
    payment_id integer NOT NULL,
    account_id bigint,
    invoice_id bigint,
    amount_cents integer NOT NULL,
    method character varying(10) NOT NULL,
    received_at timestamp with time zone NOT NULL,
    gateway_ref character varying(60)
);


ALTER TABLE billing.payment OWNER TO tollprod_owner;

--
-- Name: trip; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
PARTITION BY RANGE (trip_date);


ALTER TABLE toll.trip OWNER TO tollprod_owner;

--
-- Name: TABLE trip; Type: COMMENT; Schema: toll; Owner: tollprod_owner
--

COMMENT ON TABLE toll.trip IS 'One row per posted passage. Rows are never deleted; voids are trip_status V.';


--
-- Name: v_recent_activity; Type: VIEW; Schema: account; Owner: tollprod_owner
--

CREATE VIEW account.v_recent_activity AS
 SELECT t.account_id,
    t.passage_ts AS at,
    'TRIP'::text AS kind,
    toll.format_trip_no(t.trip_id) AS ref,
    (- t.fare_cents) AS amount_cents
   FROM toll.trip t
  WHERE (t.trip_date >= (CURRENT_DATE - 90))
UNION ALL
 SELECT p.account_id,
    p.received_at AS at,
    'PAYMENT'::text AS kind,
    (p.payment_id)::text AS ref,
    p.amount_cents
   FROM billing.payment p;


ALTER VIEW account.v_recent_activity OWNER TO tollprod_owner;

--
-- Name: vehicle; Type: TABLE; Schema: account; Owner: tollprod_owner
--

CREATE TABLE account.vehicle (
    vehicle_id bigint NOT NULL,
    account_id bigint NOT NULL,
    plate_state character(2) NOT NULL,
    plate_no character varying(10) NOT NULL,
    axle_class smallint,
    valid_from date,
    valid_to date
);


ALTER TABLE account.vehicle OWNER TO tollprod_owner;

--
-- Name: vehicle_vehicle_id_seq; Type: SEQUENCE; Schema: account; Owner: tollprod_owner
--

CREATE SEQUENCE account.vehicle_vehicle_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE account.vehicle_vehicle_id_seq OWNER TO tollprod_owner;

--
-- Name: vehicle_vehicle_id_seq; Type: SEQUENCE OWNED BY; Schema: account; Owner: tollprod_owner
--

ALTER SEQUENCE account.vehicle_vehicle_id_seq OWNED BY account.vehicle.vehicle_id;


--
-- Name: account_change; Type: TABLE; Schema: audit; Owner: tollprod_owner
--

CREATE TABLE audit.account_change (
    change_id bigint NOT NULL,
    account_id bigint NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    changed_by name,
    before_row jsonb,
    after_row jsonb
);


ALTER TABLE audit.account_change OWNER TO tollprod_owner;

--
-- Name: account_change_change_id_seq; Type: SEQUENCE; Schema: audit; Owner: tollprod_owner
--

CREATE SEQUENCE audit.account_change_change_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE audit.account_change_change_id_seq OWNER TO tollprod_owner;

--
-- Name: account_change_change_id_seq; Type: SEQUENCE OWNED BY; Schema: audit; Owner: tollprod_owner
--

ALTER SEQUENCE audit.account_change_change_id_seq OWNED BY audit.account_change.change_id;


--
-- Name: login_event; Type: TABLE; Schema: audit; Owner: tollprod_owner
--

CREATE TABLE audit.login_event (
    login_event_id bigint NOT NULL,
    role_name name,
    client_addr inet,
    logged_at timestamp with time zone
);


ALTER TABLE audit.login_event OWNER TO tollprod_owner;

--
-- Name: login_event_login_event_id_seq; Type: SEQUENCE; Schema: audit; Owner: tollprod_owner
--

CREATE SEQUENCE audit.login_event_login_event_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE audit.login_event_login_event_id_seq OWNER TO tollprod_owner;

--
-- Name: login_event_login_event_id_seq; Type: SEQUENCE OWNED BY; Schema: audit; Owner: tollprod_owner
--

ALTER SEQUENCE audit.login_event_login_event_id_seq OWNED BY audit.login_event.login_event_id;


--
-- Name: trip_change; Type: TABLE; Schema: audit; Owner: tollprod_owner
--

CREATE TABLE audit.trip_change (
    change_id bigint NOT NULL,
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    changed_by name DEFAULT CURRENT_USER NOT NULL,
    before_row jsonb,
    after_row jsonb
);


ALTER TABLE audit.trip_change OWNER TO tollprod_owner;

--
-- Name: trip_change_change_id_seq; Type: SEQUENCE; Schema: audit; Owner: tollprod_owner
--

CREATE SEQUENCE audit.trip_change_change_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE audit.trip_change_change_id_seq OWNER TO tollprod_owner;

--
-- Name: trip_change_change_id_seq; Type: SEQUENCE OWNED BY; Schema: audit; Owner: tollprod_owner
--

ALTER SEQUENCE audit.trip_change_change_id_seq OWNED BY audit.trip_change.change_id;


--
-- Name: billing_cycle; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.billing_cycle (
    cycle_id integer NOT NULL,
    label character varying(20) NOT NULL,
    opens_on date NOT NULL,
    closes_on date NOT NULL,
    status character(1) DEFAULT 'O'::bpchar NOT NULL
);


ALTER TABLE billing.billing_cycle OWNER TO tollprod_owner;

--
-- Name: billing_cycle_cycle_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.billing_cycle_cycle_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.billing_cycle_cycle_id_seq OWNER TO tollprod_owner;

--
-- Name: billing_cycle_cycle_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.billing_cycle_cycle_id_seq OWNED BY billing.billing_cycle.cycle_id;


--
-- Name: collection_placement; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.collection_placement (
    placement_id integer NOT NULL,
    invoice_id bigint NOT NULL,
    agency character varying(40),
    placed_on date,
    recalled_on date,
    balance_cents bigint
);


ALTER TABLE billing.collection_placement OWNER TO tollprod_owner;

--
-- Name: collection_placement_placement_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.collection_placement_placement_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.collection_placement_placement_id_seq OWNER TO tollprod_owner;

--
-- Name: collection_placement_placement_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.collection_placement_placement_id_seq OWNED BY billing.collection_placement.placement_id;


--
-- Name: dispute; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.dispute (
    dispute_id integer NOT NULL,
    account_id bigint,
    invoice_id bigint,
    opened_at timestamp with time zone DEFAULT now() NOT NULL,
    closed_at timestamp with time zone,
    outcome character(1),
    channel character varying(10)
);


ALTER TABLE billing.dispute OWNER TO tollprod_owner;

--
-- Name: dispute_dispute_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.dispute_dispute_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.dispute_dispute_id_seq OWNER TO tollprod_owner;

--
-- Name: dispute_dispute_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.dispute_dispute_id_seq OWNED BY billing.dispute.dispute_id;


--
-- Name: dispute_item; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.dispute_item (
    dispute_item_id integer NOT NULL,
    dispute_id integer NOT NULL,
    source_txn integer NOT NULL,
    source_line integer,
    claimed_cents integer,
    finding character(1),
    worked_by character varying(40)
);


ALTER TABLE billing.dispute_item OWNER TO tollprod_owner;

--
-- Name: COLUMN dispute_item.source_txn; Type: COMMENT; Schema: billing; Owner: tollprod_owner
--

COMMENT ON COLUMN billing.dispute_item.source_txn IS 'Number the customer quotes from the statement';


--
-- Name: COLUMN dispute_item.source_line; Type: COMMENT; Schema: billing; Owner: tollprod_owner
--

COMMENT ON COLUMN billing.dispute_item.source_line IS 'invoice_line at time of dispute; line may since have been rebilled';


--
-- Name: dispute_item_dispute_item_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.dispute_item_dispute_item_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.dispute_item_dispute_item_id_seq OWNER TO tollprod_owner;

--
-- Name: dispute_item_dispute_item_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.dispute_item_dispute_item_id_seq OWNED BY billing.dispute_item.dispute_item_id;


--
-- Name: invoice; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.invoice (
    invoice_id bigint NOT NULL,
    account_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    cycle_id integer,
    issued_on date,
    due_on date,
    total_cents bigint DEFAULT 0 NOT NULL,
    status character(1) DEFAULT 'D'::bpchar NOT NULL
);


ALTER TABLE billing.invoice OWNER TO tollprod_owner;

--
-- Name: invoice_invoice_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.invoice_invoice_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.invoice_invoice_id_seq OWNER TO tollprod_owner;

--
-- Name: invoice_invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.invoice_invoice_id_seq OWNED BY billing.invoice.invoice_id;


--
-- Name: invoice_line; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.invoice_line (
    invoice_line_id integer NOT NULL,
    invoice_id bigint NOT NULL,
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    line_kind character(1) DEFAULT 'T'::bpchar NOT NULL,
    amount_cents integer NOT NULL,
    fee_code character varying(12),
    line_status character(1) DEFAULT 'O'::bpchar NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL
)
WITH (fillfactor='95', autovacuum_vacuum_scale_factor='0.01', autovacuum_analyze_scale_factor='0.005');
ALTER TABLE ONLY billing.invoice_line ALTER COLUMN fee_code SET STATISTICS 500;


ALTER TABLE billing.invoice_line OWNER TO tollprod_owner;

--
-- Name: invoice_line_invoice_line_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.invoice_line_invoice_line_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNER TO tollprod_owner;

--
-- Name: invoice_line_invoice_line_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNED BY billing.invoice_line.invoice_line_id;


--
-- Name: line_credit; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.line_credit (
    credit_id integer NOT NULL,
    invoice_line_id integer NOT NULL,
    credit_cents integer NOT NULL,
    reason_code character varying(8),
    issued_by character varying(40),
    issued_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE billing.line_credit OWNER TO tollprod_owner;

--
-- Name: line_credit_credit_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.line_credit_credit_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.line_credit_credit_id_seq OWNER TO tollprod_owner;

--
-- Name: line_credit_credit_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.line_credit_credit_id_seq OWNED BY billing.line_credit.credit_id;


--
-- Name: payment_payment_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.payment_payment_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.payment_payment_id_seq OWNER TO tollprod_owner;

--
-- Name: payment_payment_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.payment_payment_id_seq OWNED BY billing.payment.payment_id;


--
-- Name: print_file; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.print_file (
    print_file_id integer NOT NULL,
    cycle_id integer,
    file_name character varying(120),
    pages integer,
    sent_at timestamp with time zone
);


ALTER TABLE billing.print_file OWNER TO tollprod_owner;

--
-- Name: print_file_print_file_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.print_file_print_file_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.print_file_print_file_id_seq OWNER TO tollprod_owner;

--
-- Name: print_file_print_file_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.print_file_print_file_id_seq OWNED BY billing.print_file.print_file_id;


--
-- Name: refund; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.refund (
    refund_id integer NOT NULL,
    payment_id integer NOT NULL,
    amount_cents integer NOT NULL,
    approved_by character varying(40),
    refunded_at timestamp with time zone
);


ALTER TABLE billing.refund OWNER TO tollprod_owner;

--
-- Name: refund_refund_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.refund_refund_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.refund_refund_id_seq OWNER TO tollprod_owner;

--
-- Name: refund_refund_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.refund_refund_id_seq OWNED BY billing.refund.refund_id;


--
-- Name: statement_batch; Type: TABLE; Schema: billing; Owner: tollprod_owner
--

CREATE TABLE billing.statement_batch (
    batch_id integer NOT NULL,
    cycle_id integer NOT NULL,
    account_id bigint NOT NULL,
    trip_list integer[] NOT NULL,
    page_count smallint,
    rendered_at timestamp with time zone,
    object_key character varying(120)
);


ALTER TABLE billing.statement_batch OWNER TO tollprod_owner;

--
-- Name: statement_batch_batch_id_seq; Type: SEQUENCE; Schema: billing; Owner: tollprod_owner
--

CREATE SEQUENCE billing.statement_batch_batch_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE billing.statement_batch_batch_id_seq OWNER TO tollprod_owner;

--
-- Name: statement_batch_batch_id_seq; Type: SEQUENCE OWNED BY; Schema: billing; Owner: tollprod_owner
--

ALTER SEQUENCE billing.statement_batch_batch_id_seq OWNED BY billing.statement_batch.batch_id;


--
-- Name: v_line_net; Type: VIEW; Schema: billing; Owner: tollprod_owner
--

CREATE VIEW billing.v_line_net AS
SELECT
    NULL::integer AS invoice_line_id,
    NULL::bigint AS invoice_id,
    NULL::bigint AS net_cents;


ALTER VIEW billing.v_line_net OWNER TO tollprod_owner;

--
-- Name: plaza; Type: TABLE; Schema: roadside; Owner: tollprod_owner
--

CREATE TABLE roadside.plaza (
    plaza_id smallint NOT NULL,
    name character varying(60) NOT NULL,
    roadway character varying(20) NOT NULL,
    direction character(2),
    opened_on date
);


ALTER TABLE roadside.plaza OWNER TO tollprod_owner;

--
-- Name: v_statement_line; Type: VIEW; Schema: billing; Owner: tollprod_owner
--

CREATE VIEW billing.v_statement_line AS
 SELECT l.invoice_id,
    l.invoice_line_id,
    toll.format_trip_no(l.trip_id) AS trip_no,
    p.name AS plaza,
    t.passage_ts,
    l.amount_cents
   FROM ((billing.invoice_line l
     JOIN toll.trip t ON (((t.trip_id = l.trip_id) AND (t.trip_date = l.trip_date))))
     JOIN roadside.plaza p ON ((p.plaza_id = t.plaza_id)));


ALTER VIEW billing.v_statement_line OWNER TO tollprod_owner;

--
-- Name: v_unbilled_trip; Type: VIEW; Schema: billing; Owner: tollprod_owner
--

CREATE VIEW billing.v_unbilled_trip AS
 SELECT t.trip_id,
    t.trip_date,
    t.account_id,
    t.plate_state,
    t.plate_no,
    t.fare_cents
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date) AND (l.line_status <> 'X'::bpchar))))
  WHERE ((l.invoice_line_id IS NULL) AND (t.trip_status = 'P'::bpchar));


ALTER VIEW billing.v_unbilled_trip OWNER TO tollprod_owner;

--
-- Name: hearing; Type: TABLE; Schema: enforcement; Owner: tollprod_owner
--

CREATE TABLE enforcement.hearing (
    hearing_id integer NOT NULL,
    case_id integer NOT NULL,
    scheduled_for timestamp with time zone,
    outcome character varying(20)
);


ALTER TABLE enforcement.hearing OWNER TO tollprod_owner;

--
-- Name: hearing_hearing_id_seq; Type: SEQUENCE; Schema: enforcement; Owner: tollprod_owner
--

CREATE SEQUENCE enforcement.hearing_hearing_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE enforcement.hearing_hearing_id_seq OWNER TO tollprod_owner;

--
-- Name: hearing_hearing_id_seq; Type: SEQUENCE OWNED BY; Schema: enforcement; Owner: tollprod_owner
--

ALTER SEQUENCE enforcement.hearing_hearing_id_seq OWNED BY enforcement.hearing.hearing_id;


--
-- Name: notice; Type: TABLE; Schema: enforcement; Owner: tollprod_owner
--

CREATE TABLE enforcement.notice (
    notice_id integer NOT NULL,
    case_id integer NOT NULL,
    notice_kind character varying(10),
    mailed_on date,
    returned boolean
);


ALTER TABLE enforcement.notice OWNER TO tollprod_owner;

--
-- Name: notice_notice_id_seq; Type: SEQUENCE; Schema: enforcement; Owner: tollprod_owner
--

CREATE SEQUENCE enforcement.notice_notice_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE enforcement.notice_notice_id_seq OWNER TO tollprod_owner;

--
-- Name: notice_notice_id_seq; Type: SEQUENCE OWNED BY; Schema: enforcement; Owner: tollprod_owner
--

ALTER SEQUENCE enforcement.notice_notice_id_seq OWNED BY enforcement.notice.notice_id;


--
-- Name: registration_block; Type: TABLE; Schema: enforcement; Owner: tollprod_owner
--

CREATE TABLE enforcement.registration_block (
    block_id integer NOT NULL,
    case_id integer NOT NULL,
    placed_on date,
    lifted_on date
);


ALTER TABLE enforcement.registration_block OWNER TO tollprod_owner;

--
-- Name: registration_block_block_id_seq; Type: SEQUENCE; Schema: enforcement; Owner: tollprod_owner
--

CREATE SEQUENCE enforcement.registration_block_block_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE enforcement.registration_block_block_id_seq OWNER TO tollprod_owner;

--
-- Name: registration_block_block_id_seq; Type: SEQUENCE OWNED BY; Schema: enforcement; Owner: tollprod_owner
--

ALTER SEQUENCE enforcement.registration_block_block_id_seq OWNED BY enforcement.registration_block.block_id;


--
-- Name: violation_case; Type: TABLE; Schema: enforcement; Owner: tollprod_owner
--

CREATE TABLE enforcement.violation_case (
    case_id integer NOT NULL,
    plate_state character(2) NOT NULL,
    plate_no character varying(10) NOT NULL,
    opened_on date NOT NULL,
    lead_trip toll.trip_key NOT NULL,
    trip_count integer NOT NULL,
    balance_cents bigint NOT NULL,
    stage character varying(12) NOT NULL
);


ALTER TABLE enforcement.violation_case OWNER TO tollprod_owner;

--
-- Name: v_case_lead; Type: VIEW; Schema: enforcement; Owner: tollprod_owner
--

CREATE VIEW enforcement.v_case_lead AS
 SELECT c.case_id,
    c.stage,
    c.balance_cents,
    t.trip_id,
    t.trip_date,
    t.plaza_id
   FROM (enforcement.violation_case c
     LEFT JOIN toll.trip t ON ((t.trip_id = (c.lead_trip)::integer)));


ALTER VIEW enforcement.v_case_lead OWNER TO tollprod_owner;

--
-- Name: violation_case_case_id_seq; Type: SEQUENCE; Schema: enforcement; Owner: tollprod_owner
--

CREATE SEQUENCE enforcement.violation_case_case_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE enforcement.violation_case_case_id_seq OWNER TO tollprod_owner;

--
-- Name: violation_case_case_id_seq; Type: SEQUENCE OWNED BY; Schema: enforcement; Owner: tollprod_owner
--

ALTER SEQUENCE enforcement.violation_case_case_id_seq OWNED BY enforcement.violation_case.case_id;


--
-- Name: away_trip; Type: TABLE; Schema: interop; Owner: tollprod_owner
--

CREATE TABLE interop.away_trip (
    away_trip_id integer NOT NULL,
    partner_id smallint NOT NULL,
    home_ref integer NOT NULL,
    home_date date NOT NULL,
    tag_serial character varying(20),
    amount_cents integer NOT NULL,
    disposition character(2),
    file_id integer,
    settled_on date
);


ALTER TABLE interop.away_trip OWNER TO tollprod_owner;

--
-- Name: COLUMN away_trip.home_ref; Type: COMMENT; Schema: interop; Owner: tollprod_owner
--

COMMENT ON COLUMN interop.away_trip.home_ref IS 'HOME_TRIP_NO as sent to the partner hub';


--
-- Name: away_trip_away_trip_id_seq; Type: SEQUENCE; Schema: interop; Owner: tollprod_owner
--

CREATE SEQUENCE interop.away_trip_away_trip_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE interop.away_trip_away_trip_id_seq OWNER TO tollprod_owner;

--
-- Name: away_trip_away_trip_id_seq; Type: SEQUENCE OWNED BY; Schema: interop; Owner: tollprod_owner
--

ALTER SEQUENCE interop.away_trip_away_trip_id_seq OWNED BY interop.away_trip.away_trip_id;


--
-- Name: file_log; Type: TABLE; Schema: interop; Owner: tollprod_owner
--

CREATE TABLE interop.file_log (
    file_id integer NOT NULL,
    partner_id smallint NOT NULL,
    direction character(1) NOT NULL,
    file_name character varying(80),
    record_count integer,
    result_code character varying(4),
    processed_at timestamp with time zone
);


ALTER TABLE interop.file_log OWNER TO tollprod_owner;

--
-- Name: file_log_file_id_seq; Type: SEQUENCE; Schema: interop; Owner: tollprod_owner
--

CREATE SEQUENCE interop.file_log_file_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE interop.file_log_file_id_seq OWNER TO tollprod_owner;

--
-- Name: file_log_file_id_seq; Type: SEQUENCE OWNED BY; Schema: interop; Owner: tollprod_owner
--

ALTER SEQUENCE interop.file_log_file_id_seq OWNED BY interop.file_log.file_id;


--
-- Name: outbound_watermark; Type: TABLE; Schema: interop; Owner: tollprod_owner
--

CREATE TABLE interop.outbound_watermark (
    partner_id smallint NOT NULL,
    last_trip_id integer NOT NULL,
    last_file_seq integer NOT NULL,
    updated_at timestamp with time zone NOT NULL
);


ALTER TABLE interop.outbound_watermark OWNER TO tollprod_owner;

--
-- Name: partner; Type: TABLE; Schema: interop; Owner: tollprod_owner
--

CREATE TABLE interop.partner (
    partner_id smallint NOT NULL,
    agency_code character(4) NOT NULL,
    name character varying(80) NOT NULL,
    profile character(1) NOT NULL,
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE interop.partner OWNER TO tollprod_owner;

--
-- Name: settlement; Type: TABLE; Schema: interop; Owner: tollprod_owner
--

CREATE TABLE interop.settlement (
    settlement_id integer NOT NULL,
    partner_id smallint NOT NULL,
    period_start date,
    period_end date,
    net_cents bigint,
    status character(1)
);


ALTER TABLE interop.settlement OWNER TO tollprod_owner;

--
-- Name: settlement_settlement_id_seq; Type: SEQUENCE; Schema: interop; Owner: tollprod_owner
--

CREATE SEQUENCE interop.settlement_settlement_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE interop.settlement_settlement_id_seq OWNER TO tollprod_owner;

--
-- Name: settlement_settlement_id_seq; Type: SEQUENCE OWNED BY; Schema: interop; Owner: tollprod_owner
--

ALTER SEQUENCE interop.settlement_settlement_id_seq OWNED BY interop.settlement.settlement_id;


--
-- Name: v_outbound_trip; Type: VIEW; Schema: interop; Owner: tollprod_owner
--

CREATE VIEW interop.v_outbound_trip AS
 SELECT t.trip_id AS home_trip_no,
    t.trip_date AS home_date,
    g.tag_serial,
    t.fare_cents AS amount_cents,
    t.last_modified
   FROM (toll.trip t
     JOIN account.tag g ON ((g.tag_id = t.tag_id)))
  WHERE ((t.payment_kind = 'I'::bpchar) AND (t.trip_status <> 'V'::bpchar));


ALTER VIEW interop.v_outbound_trip OWNER TO tollprod_owner;

--
-- Name: change_log; Type: TABLE; Schema: ops; Owner: tollprod_owner
--

CREATE TABLE ops.change_log (
    change_no character varying(12) NOT NULL,
    applied_at timestamp with time zone,
    applied_by name,
    summary text
);


ALTER TABLE ops.change_log OWNER TO tollprod_owner;

--
-- Name: config; Type: TABLE; Schema: ops; Owner: tollprod_owner
--

CREATE TABLE ops.config (
    key character varying(60) NOT NULL,
    value text,
    updated_at timestamp with time zone
);


ALTER TABLE ops.config OWNER TO tollprod_owner;

--
-- Name: job_run; Type: TABLE; Schema: ops; Owner: tollprod_owner
--

CREATE TABLE ops.job_run (
    job_run_id bigint NOT NULL,
    job_name character varying(60) NOT NULL,
    started_at timestamp with time zone,
    ended_at timestamp with time zone,
    result character varying(10),
    detail text
);


ALTER TABLE ops.job_run OWNER TO tollprod_owner;

--
-- Name: job_run_job_run_id_seq; Type: SEQUENCE; Schema: ops; Owner: tollprod_owner
--

CREATE SEQUENCE ops.job_run_job_run_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ops.job_run_job_run_id_seq OWNER TO tollprod_owner;

--
-- Name: job_run_job_run_id_seq; Type: SEQUENCE OWNED BY; Schema: ops; Owner: tollprod_owner
--

ALTER SEQUENCE ops.job_run_job_run_id_seq OWNED BY ops.job_run.job_run_id;


--
-- Name: axle_class; Type: TABLE; Schema: ref; Owner: tollprod_owner
--

CREATE TABLE ref.axle_class (
    axle_class smallint NOT NULL,
    label character varying(30) NOT NULL,
    multiplier numeric(4,2) NOT NULL
);


ALTER TABLE ref.axle_class OWNER TO tollprod_owner;

--
-- Name: fee_schedule; Type: TABLE; Schema: ref; Owner: tollprod_owner
--

CREATE TABLE ref.fee_schedule (
    fee_id integer NOT NULL,
    fee_code character varying(12) NOT NULL,
    amount_cents integer NOT NULL,
    effective_from date NOT NULL,
    effective_to date
);


ALTER TABLE ref.fee_schedule OWNER TO tollprod_owner;

--
-- Name: fee_schedule_fee_id_seq; Type: SEQUENCE; Schema: ref; Owner: tollprod_owner
--

CREATE SEQUENCE ref.fee_schedule_fee_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ref.fee_schedule_fee_id_seq OWNER TO tollprod_owner;

--
-- Name: fee_schedule_fee_id_seq; Type: SEQUENCE OWNED BY; Schema: ref; Owner: tollprod_owner
--

ALTER SEQUENCE ref.fee_schedule_fee_id_seq OWNED BY ref.fee_schedule.fee_id;


--
-- Name: holiday; Type: TABLE; Schema: ref; Owner: tollprod_owner
--

CREATE TABLE ref.holiday (
    holiday date NOT NULL,
    label character varying(60)
);


ALTER TABLE ref.holiday OWNER TO tollprod_owner;

--
-- Name: state_code; Type: TABLE; Schema: ref; Owner: tollprod_owner
--

CREATE TABLE ref.state_code (
    code character(2) NOT NULL,
    name character varying(40) NOT NULL
);


ALTER TABLE ref.state_code OWNER TO tollprod_owner;

--
-- Name: status_code; Type: TABLE; Schema: ref; Owner: tollprod_owner
--

CREATE TABLE ref.status_code (
    domain character varying(20) NOT NULL,
    code character(1) NOT NULL,
    label character varying(60)
);


ALTER TABLE ref.status_code OWNER TO tollprod_owner;

--
-- Name: toll_rate; Type: TABLE; Schema: ref; Owner: tollprod_owner
--

CREATE TABLE ref.toll_rate (
    rate_id integer NOT NULL,
    plaza_id smallint NOT NULL,
    axle_class smallint NOT NULL,
    payment_kind character(1) NOT NULL,
    rate_cents integer NOT NULL,
    effective_from date NOT NULL,
    effective_to date
);


ALTER TABLE ref.toll_rate OWNER TO tollprod_owner;

--
-- Name: toll_rate_rate_id_seq; Type: SEQUENCE; Schema: ref; Owner: tollprod_owner
--

CREATE SEQUENCE ref.toll_rate_rate_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ref.toll_rate_rate_id_seq OWNER TO tollprod_owner;

--
-- Name: toll_rate_rate_id_seq; Type: SEQUENCE OWNED BY; Schema: ref; Owner: tollprod_owner
--

ALTER SEQUENCE ref.toll_rate_rate_id_seq OWNED BY ref.toll_rate.rate_id;


--
-- Name: firmware_release; Type: TABLE; Schema: roadside; Owner: tollprod_owner
--

CREATE TABLE roadside.firmware_release (
    release_id integer NOT NULL,
    version character varying(20) NOT NULL,
    released_on date,
    notes text
);


ALTER TABLE roadside.firmware_release OWNER TO tollprod_owner;

--
-- Name: firmware_release_release_id_seq; Type: SEQUENCE; Schema: roadside; Owner: tollprod_owner
--

CREATE SEQUENCE roadside.firmware_release_release_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE roadside.firmware_release_release_id_seq OWNER TO tollprod_owner;

--
-- Name: firmware_release_release_id_seq; Type: SEQUENCE OWNED BY; Schema: roadside; Owner: tollprod_owner
--

ALTER SEQUENCE roadside.firmware_release_release_id_seq OWNED BY roadside.firmware_release.release_id;


--
-- Name: lane; Type: TABLE; Schema: roadside; Owner: tollprod_owner
--

CREATE TABLE roadside.lane (
    lane_id integer NOT NULL,
    plaza_id smallint NOT NULL,
    lane_no smallint NOT NULL,
    lane_kind character varying(10) NOT NULL,
    firmware character varying(20),
    in_service boolean DEFAULT true NOT NULL
);


ALTER TABLE roadside.lane OWNER TO tollprod_owner;

--
-- Name: lane_heartbeat; Type: TABLE; Schema: roadside; Owner: tollprod_owner
--

CREATE TABLE roadside.lane_heartbeat (
    lane_id integer NOT NULL,
    beat_ts timestamp with time zone NOT NULL,
    status character(1),
    queue_depth integer
);


ALTER TABLE roadside.lane_heartbeat OWNER TO tollprod_owner;

--
-- Name: maintenance_ticket; Type: TABLE; Schema: roadside; Owner: tollprod_owner
--

CREATE TABLE roadside.maintenance_ticket (
    ticket_id integer NOT NULL,
    lane_id integer NOT NULL,
    opened_at timestamp with time zone NOT NULL,
    closed_at timestamp with time zone,
    summary text
);


ALTER TABLE roadside.maintenance_ticket OWNER TO tollprod_owner;

--
-- Name: maintenance_ticket_ticket_id_seq; Type: SEQUENCE; Schema: roadside; Owner: tollprod_owner
--

CREATE SEQUENCE roadside.maintenance_ticket_ticket_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE roadside.maintenance_ticket_ticket_id_seq OWNER TO tollprod_owner;

--
-- Name: maintenance_ticket_ticket_id_seq; Type: SEQUENCE OWNED BY; Schema: roadside; Owner: tollprod_owner
--

ALTER SEQUENCE roadside.maintenance_ticket_ticket_id_seq OWNED BY roadside.maintenance_ticket.ticket_id;


--
-- Name: read_event; Type: TABLE; Schema: roadside; Owner: tollprod_owner
--

CREATE TABLE roadside.read_event (
    read_event_id bigint NOT NULL,
    lane_id integer NOT NULL,
    read_ts timestamp with time zone NOT NULL,
    tag_id bigint,
    plate_no character varying(10),
    confidence numeric(5,2),
    raw jsonb
);


ALTER TABLE roadside.read_event OWNER TO tollprod_owner;

--
-- Name: read_event_read_event_id_seq; Type: SEQUENCE; Schema: roadside; Owner: tollprod_owner
--

CREATE SEQUENCE roadside.read_event_read_event_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE roadside.read_event_read_event_id_seq OWNER TO tollprod_owner;

--
-- Name: read_event_read_event_id_seq; Type: SEQUENCE OWNED BY; Schema: roadside; Owner: tollprod_owner
--

ALTER SEQUENCE roadside.read_event_read_event_id_seq OWNED BY roadside.read_event.read_event_id;


--
-- Name: trip_stage; Type: TABLE; Schema: roadside; Owner: tollprod_owner
--

CREATE TABLE roadside.trip_stage (
    stage_id bigint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    payload jsonb NOT NULL,
    posted_trip_id integer,
    received_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE roadside.trip_stage OWNER TO tollprod_owner;

--
-- Name: TABLE trip_stage; Type: COMMENT; Schema: roadside; Owner: tollprod_owner
--

COMMENT ON TABLE roadside.trip_stage IS 'Inbound lane messages. Rows deleted 3 days after posting.';


--
-- Name: trip_stage_stage_id_seq; Type: SEQUENCE; Schema: roadside; Owner: tollprod_owner
--

CREATE SEQUENCE roadside.trip_stage_stage_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE roadside.trip_stage_stage_id_seq OWNER TO tollprod_owner;

--
-- Name: trip_stage_stage_id_seq; Type: SEQUENCE OWNED BY; Schema: roadside; Owner: tollprod_owner
--

ALTER SEQUENCE roadside.trip_stage_stage_id_seq OWNED BY roadside.trip_stage.stage_id;


--
-- Name: v_lane_status; Type: VIEW; Schema: roadside; Owner: tollprod_owner
--

CREATE VIEW roadside.v_lane_status AS
SELECT
    NULL::integer AS lane_id,
    NULL::smallint AS plaza_id,
    NULL::timestamp with time zone AS last_beat;


ALTER VIEW roadside.v_lane_status OWNER TO tollprod_owner;

--
-- Name: exempt_plate; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.exempt_plate (
    plate_state character(2) NOT NULL,
    plate_no character varying(10) NOT NULL,
    reason character varying(40),
    valid_from date NOT NULL,
    valid_to date
);


ALTER TABLE toll.exempt_plate OWNER TO tollprod_owner;

--
-- Name: mv_plaza_month; Type: MATERIALIZED VIEW; Schema: toll; Owner: tollprod_owner
--

CREATE MATERIALIZED VIEW toll.mv_plaza_month AS
 SELECT plaza_id,
    (date_trunc('month'::text, (trip_date)::timestamp with time zone))::date AS month,
    count(*) AS trips,
    sum(fare_cents) AS fares_cents
   FROM toll.trip
  GROUP BY plaza_id, ((date_trunc('month'::text, (trip_date)::timestamp with time zone))::date)
  WITH NO DATA;


ALTER MATERIALIZED VIEW toll.mv_plaza_month OWNER TO tollprod_owner;

--
-- Name: trip_adjustment; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_adjustment (
    adjustment_id integer NOT NULL,
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    reason_code character varying(8) NOT NULL,
    old_fare_cents integer NOT NULL,
    new_fare_cents integer NOT NULL,
    adjusted_by character varying(40) NOT NULL,
    adjusted_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE toll.trip_adjustment OWNER TO tollprod_owner;

--
-- Name: trip_adjustment_adjustment_id_seq; Type: SEQUENCE; Schema: toll; Owner: tollprod_owner
--

CREATE SEQUENCE toll.trip_adjustment_adjustment_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE toll.trip_adjustment_adjustment_id_seq OWNER TO tollprod_owner;

--
-- Name: trip_adjustment_adjustment_id_seq; Type: SEQUENCE OWNED BY; Schema: toll; Owner: tollprod_owner
--

ALTER SEQUENCE toll.trip_adjustment_adjustment_id_seq OWNED BY toll.trip_adjustment.adjustment_id;


--
-- Name: trip_count_hourly; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_count_hourly (
    plaza_id smallint NOT NULL,
    hour_start timestamp with time zone NOT NULL,
    trips integer NOT NULL,
    fares_cents bigint NOT NULL
);


ALTER TABLE toll.trip_count_hourly OWNER TO tollprod_owner;

--
-- Name: trip_image; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_image (
    image_id bigint NOT NULL,
    trip_id bigint NOT NULL,
    camera character(1) NOT NULL,
    object_key character varying(120) NOT NULL,
    captured_at timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_image OWNER TO tollprod_owner;

--
-- Name: TABLE trip_image; Type: COMMENT; Schema: toll; Owner: tollprod_owner
--

COMMENT ON TABLE toll.trip_image IS 'Image pointers only. Rebuilt Feb 2024 (CHG0038112).';


--
-- Name: trip_image_image_id_seq; Type: SEQUENCE; Schema: toll; Owner: tollprod_owner
--

CREATE SEQUENCE toll.trip_image_image_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE toll.trip_image_image_id_seq OWNER TO tollprod_owner;

--
-- Name: trip_image_image_id_seq; Type: SEQUENCE OWNED BY; Schema: toll; Owner: tollprod_owner
--

ALTER SEQUENCE toll.trip_image_image_id_seq OWNED BY toll.trip_image.image_id;


--
-- Name: trip_trip_id_seq; Type: SEQUENCE; Schema: toll; Owner: tollprod_owner
--

CREATE SEQUENCE toll.trip_trip_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE toll.trip_trip_id_seq OWNER TO tollprod_owner;

--
-- Name: trip_trip_id_seq; Type: SEQUENCE OWNED BY; Schema: toll; Owner: tollprod_owner
--

ALTER SEQUENCE toll.trip_trip_id_seq OWNED BY toll.trip.trip_id;


--
-- Name: trip_y2019m01; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m01 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m01 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m02; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m02 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m02 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m03; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m03 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m03 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m04; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m04 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m04 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m05; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m05 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m05 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m06; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m06 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m06 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m07; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m07 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m07 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m08; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m08 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m08 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m09; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m09 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m09 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m10; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m10 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m10 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m11; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m11 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m11 OWNER TO tollprod_owner;

--
-- Name: trip_y2019m12; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2019m12 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2019m12 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m01; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m01 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m01 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m02; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m02 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m02 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m03; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m03 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m03 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m04; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m04 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m04 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m05; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m05 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m05 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m06; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m06 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m06 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m07; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m07 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m07 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m08; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m08 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m08 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m09; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m09 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m09 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m10; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m10 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m10 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m11; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m11 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m11 OWNER TO tollprod_owner;

--
-- Name: trip_y2020m12; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2020m12 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2020m12 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m01; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m01 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m01 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m02; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m02 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m02 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m03; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m03 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m03 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m04; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m04 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m04 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m05; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m05 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m05 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m06; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m06 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m06 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m07; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m07 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m07 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m08; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m08 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m08 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m09; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m09 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m09 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m10; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m10 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m10 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m11; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m11 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m11 OWNER TO tollprod_owner;

--
-- Name: trip_y2021m12; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2021m12 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2021m12 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m01; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m01 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m01 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m02; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m02 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m02 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m03; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m03 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m03 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m04; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m04 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m04 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m05; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m05 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m05 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m06; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m06 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m06 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m07; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m07 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m07 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m08; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m08 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m08 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m09; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m09 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m09 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m10; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m10 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m10 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m11; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m11 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m11 OWNER TO tollprod_owner;

--
-- Name: trip_y2022m12; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2022m12 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2022m12 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m01; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m01 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m01 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m02; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m02 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m02 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m03; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m03 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m03 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m04; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m04 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m04 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m05; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m05 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m05 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m06; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m06 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m06 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m07; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m07 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m07 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m08; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m08 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m08 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m09; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m09 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m09 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m10; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m10 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m10 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m11; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m11 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m11 OWNER TO tollprod_owner;

--
-- Name: trip_y2023m12; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2023m12 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2023m12 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m01; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m01 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m01 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m02; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m02 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m02 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m03; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m03 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m03 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m04; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m04 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m04 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m05; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m05 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m05 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m06; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m06 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m06 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m07; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m07 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m07 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m08; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m08 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m08 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m09; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m09 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m09 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m10; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m10 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m10 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m11; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m11 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m11 OWNER TO tollprod_owner;

--
-- Name: trip_y2024m12; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2024m12 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2024m12 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m01; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m01 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m01 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m02; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m02 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m02 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m03; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m03 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m03 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m04; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m04 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m04 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m05; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m05 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m05 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m06; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m06 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m06 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m07; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m07 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m07 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m08; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m08 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m08 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m09; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m09 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m09 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m10; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m10 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
);


ALTER TABLE toll.trip_y2025m10 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m11; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m11 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2025m11 OWNER TO tollprod_owner;

--
-- Name: trip_y2025m12; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2025m12 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2025m12 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m01; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m01 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m01 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m02; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m02 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m02 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m03; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m03 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m03 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m04; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m04 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m04 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m05; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m05 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m05 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m06; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m06 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m06 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m07; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m07 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m07 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m08; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m08 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m08 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m09; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m09 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m09 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m10; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m10 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m10 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m11; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m11 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m11 OWNER TO tollprod_owner;

--
-- Name: trip_y2026m12; Type: TABLE; Schema: toll; Owner: tollprod_owner
--

CREATE TABLE toll.trip_y2026m12 (
    trip_id integer DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK ((fare_cents >= 0))
)
WITH (fillfactor='90', autovacuum_vacuum_scale_factor='0.02');


ALTER TABLE toll.trip_y2026m12 OWNER TO tollprod_owner;

--
-- Name: v_trip_current; Type: VIEW; Schema: toll; Owner: tollprod_owner
--

CREATE VIEW toll.v_trip_current AS
 SELECT trip_id,
    trip_date,
    plaza_id,
    lane_id,
    passage_ts,
    account_id,
    plate_state,
    plate_no,
    fare_cents,
    trip_status
   FROM toll.trip
  WHERE (trip_date >= (CURRENT_DATE - 45));


ALTER VIEW toll.v_trip_current OWNER TO tollprod_owner;

--
-- Name: trip_y2019m01; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m01 FOR VALUES FROM ('2019-01-01') TO ('2019-02-01');


--
-- Name: trip_y2019m02; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m02 FOR VALUES FROM ('2019-02-01') TO ('2019-03-01');


--
-- Name: trip_y2019m03; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m03 FOR VALUES FROM ('2019-03-01') TO ('2019-04-01');


--
-- Name: trip_y2019m04; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m04 FOR VALUES FROM ('2019-04-01') TO ('2019-05-01');


--
-- Name: trip_y2019m05; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m05 FOR VALUES FROM ('2019-05-01') TO ('2019-06-01');


--
-- Name: trip_y2019m06; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m06 FOR VALUES FROM ('2019-06-01') TO ('2019-07-01');


--
-- Name: trip_y2019m07; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m07 FOR VALUES FROM ('2019-07-01') TO ('2019-08-01');


--
-- Name: trip_y2019m08; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m08 FOR VALUES FROM ('2019-08-01') TO ('2019-09-01');


--
-- Name: trip_y2019m09; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m09 FOR VALUES FROM ('2019-09-01') TO ('2019-10-01');


--
-- Name: trip_y2019m10; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m10 FOR VALUES FROM ('2019-10-01') TO ('2019-11-01');


--
-- Name: trip_y2019m11; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m11 FOR VALUES FROM ('2019-11-01') TO ('2019-12-01');


--
-- Name: trip_y2019m12; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m12 FOR VALUES FROM ('2019-12-01') TO ('2020-01-01');


--
-- Name: trip_y2020m01; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m01 FOR VALUES FROM ('2020-01-01') TO ('2020-02-01');


--
-- Name: trip_y2020m02; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m02 FOR VALUES FROM ('2020-02-01') TO ('2020-03-01');


--
-- Name: trip_y2020m03; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m03 FOR VALUES FROM ('2020-03-01') TO ('2020-04-01');


--
-- Name: trip_y2020m04; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m04 FOR VALUES FROM ('2020-04-01') TO ('2020-05-01');


--
-- Name: trip_y2020m05; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m05 FOR VALUES FROM ('2020-05-01') TO ('2020-06-01');


--
-- Name: trip_y2020m06; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m06 FOR VALUES FROM ('2020-06-01') TO ('2020-07-01');


--
-- Name: trip_y2020m07; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m07 FOR VALUES FROM ('2020-07-01') TO ('2020-08-01');


--
-- Name: trip_y2020m08; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m08 FOR VALUES FROM ('2020-08-01') TO ('2020-09-01');


--
-- Name: trip_y2020m09; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m09 FOR VALUES FROM ('2020-09-01') TO ('2020-10-01');


--
-- Name: trip_y2020m10; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m10 FOR VALUES FROM ('2020-10-01') TO ('2020-11-01');


--
-- Name: trip_y2020m11; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m11 FOR VALUES FROM ('2020-11-01') TO ('2020-12-01');


--
-- Name: trip_y2020m12; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m12 FOR VALUES FROM ('2020-12-01') TO ('2021-01-01');


--
-- Name: trip_y2021m01; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m01 FOR VALUES FROM ('2021-01-01') TO ('2021-02-01');


--
-- Name: trip_y2021m02; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m02 FOR VALUES FROM ('2021-02-01') TO ('2021-03-01');


--
-- Name: trip_y2021m03; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m03 FOR VALUES FROM ('2021-03-01') TO ('2021-04-01');


--
-- Name: trip_y2021m04; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m04 FOR VALUES FROM ('2021-04-01') TO ('2021-05-01');


--
-- Name: trip_y2021m05; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m05 FOR VALUES FROM ('2021-05-01') TO ('2021-06-01');


--
-- Name: trip_y2021m06; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m06 FOR VALUES FROM ('2021-06-01') TO ('2021-07-01');


--
-- Name: trip_y2021m07; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m07 FOR VALUES FROM ('2021-07-01') TO ('2021-08-01');


--
-- Name: trip_y2021m08; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m08 FOR VALUES FROM ('2021-08-01') TO ('2021-09-01');


--
-- Name: trip_y2021m09; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m09 FOR VALUES FROM ('2021-09-01') TO ('2021-10-01');


--
-- Name: trip_y2021m10; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m10 FOR VALUES FROM ('2021-10-01') TO ('2021-11-01');


--
-- Name: trip_y2021m11; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m11 FOR VALUES FROM ('2021-11-01') TO ('2021-12-01');


--
-- Name: trip_y2021m12; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m12 FOR VALUES FROM ('2021-12-01') TO ('2022-01-01');


--
-- Name: trip_y2022m01; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m01 FOR VALUES FROM ('2022-01-01') TO ('2022-02-01');


--
-- Name: trip_y2022m02; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m02 FOR VALUES FROM ('2022-02-01') TO ('2022-03-01');


--
-- Name: trip_y2022m03; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m03 FOR VALUES FROM ('2022-03-01') TO ('2022-04-01');


--
-- Name: trip_y2022m04; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m04 FOR VALUES FROM ('2022-04-01') TO ('2022-05-01');


--
-- Name: trip_y2022m05; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m05 FOR VALUES FROM ('2022-05-01') TO ('2022-06-01');


--
-- Name: trip_y2022m06; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m06 FOR VALUES FROM ('2022-06-01') TO ('2022-07-01');


--
-- Name: trip_y2022m07; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m07 FOR VALUES FROM ('2022-07-01') TO ('2022-08-01');


--
-- Name: trip_y2022m08; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m08 FOR VALUES FROM ('2022-08-01') TO ('2022-09-01');


--
-- Name: trip_y2022m09; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m09 FOR VALUES FROM ('2022-09-01') TO ('2022-10-01');


--
-- Name: trip_y2022m10; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m10 FOR VALUES FROM ('2022-10-01') TO ('2022-11-01');


--
-- Name: trip_y2022m11; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m11 FOR VALUES FROM ('2022-11-01') TO ('2022-12-01');


--
-- Name: trip_y2022m12; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m12 FOR VALUES FROM ('2022-12-01') TO ('2023-01-01');


--
-- Name: trip_y2023m01; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m01 FOR VALUES FROM ('2023-01-01') TO ('2023-02-01');


--
-- Name: trip_y2023m02; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m02 FOR VALUES FROM ('2023-02-01') TO ('2023-03-01');


--
-- Name: trip_y2023m03; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m03 FOR VALUES FROM ('2023-03-01') TO ('2023-04-01');


--
-- Name: trip_y2023m04; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m04 FOR VALUES FROM ('2023-04-01') TO ('2023-05-01');


--
-- Name: trip_y2023m05; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m05 FOR VALUES FROM ('2023-05-01') TO ('2023-06-01');


--
-- Name: trip_y2023m06; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m06 FOR VALUES FROM ('2023-06-01') TO ('2023-07-01');


--
-- Name: trip_y2023m07; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m07 FOR VALUES FROM ('2023-07-01') TO ('2023-08-01');


--
-- Name: trip_y2023m08; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m08 FOR VALUES FROM ('2023-08-01') TO ('2023-09-01');


--
-- Name: trip_y2023m09; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m09 FOR VALUES FROM ('2023-09-01') TO ('2023-10-01');


--
-- Name: trip_y2023m10; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m10 FOR VALUES FROM ('2023-10-01') TO ('2023-11-01');


--
-- Name: trip_y2023m11; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m11 FOR VALUES FROM ('2023-11-01') TO ('2023-12-01');


--
-- Name: trip_y2023m12; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m12 FOR VALUES FROM ('2023-12-01') TO ('2024-01-01');


--
-- Name: trip_y2024m01; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m01 FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');


--
-- Name: trip_y2024m02; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m02 FOR VALUES FROM ('2024-02-01') TO ('2024-03-01');


--
-- Name: trip_y2024m03; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m03 FOR VALUES FROM ('2024-03-01') TO ('2024-04-01');


--
-- Name: trip_y2024m04; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m04 FOR VALUES FROM ('2024-04-01') TO ('2024-05-01');


--
-- Name: trip_y2024m05; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m05 FOR VALUES FROM ('2024-05-01') TO ('2024-06-01');


--
-- Name: trip_y2024m06; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m06 FOR VALUES FROM ('2024-06-01') TO ('2024-07-01');


--
-- Name: trip_y2024m07; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m07 FOR VALUES FROM ('2024-07-01') TO ('2024-08-01');


--
-- Name: trip_y2024m08; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m08 FOR VALUES FROM ('2024-08-01') TO ('2024-09-01');


--
-- Name: trip_y2024m09; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m09 FOR VALUES FROM ('2024-09-01') TO ('2024-10-01');


--
-- Name: trip_y2024m10; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m10 FOR VALUES FROM ('2024-10-01') TO ('2024-11-01');


--
-- Name: trip_y2024m11; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m11 FOR VALUES FROM ('2024-11-01') TO ('2024-12-01');


--
-- Name: trip_y2024m12; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m12 FOR VALUES FROM ('2024-12-01') TO ('2025-01-01');


--
-- Name: trip_y2025m01; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m01 FOR VALUES FROM ('2025-01-01') TO ('2025-02-01');


--
-- Name: trip_y2025m02; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m02 FOR VALUES FROM ('2025-02-01') TO ('2025-03-01');


--
-- Name: trip_y2025m03; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m03 FOR VALUES FROM ('2025-03-01') TO ('2025-04-01');


--
-- Name: trip_y2025m04; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m04 FOR VALUES FROM ('2025-04-01') TO ('2025-05-01');


--
-- Name: trip_y2025m05; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m05 FOR VALUES FROM ('2025-05-01') TO ('2025-06-01');


--
-- Name: trip_y2025m06; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m06 FOR VALUES FROM ('2025-06-01') TO ('2025-07-01');


--
-- Name: trip_y2025m07; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m07 FOR VALUES FROM ('2025-07-01') TO ('2025-08-01');


--
-- Name: trip_y2025m08; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m08 FOR VALUES FROM ('2025-08-01') TO ('2025-09-01');


--
-- Name: trip_y2025m09; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m09 FOR VALUES FROM ('2025-09-01') TO ('2025-10-01');


--
-- Name: trip_y2025m10; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m10 FOR VALUES FROM ('2025-10-01') TO ('2025-11-01');


--
-- Name: trip_y2025m11; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m11 FOR VALUES FROM ('2025-11-01') TO ('2025-12-01');


--
-- Name: trip_y2025m12; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m12 FOR VALUES FROM ('2025-12-01') TO ('2026-01-01');


--
-- Name: trip_y2026m01; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m01 FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');


--
-- Name: trip_y2026m02; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m02 FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');


--
-- Name: trip_y2026m03; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m03 FOR VALUES FROM ('2026-03-01') TO ('2026-04-01');


--
-- Name: trip_y2026m04; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m04 FOR VALUES FROM ('2026-04-01') TO ('2026-05-01');


--
-- Name: trip_y2026m05; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m05 FOR VALUES FROM ('2026-05-01') TO ('2026-06-01');


--
-- Name: trip_y2026m06; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m06 FOR VALUES FROM ('2026-06-01') TO ('2026-07-01');


--
-- Name: trip_y2026m07; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m07 FOR VALUES FROM ('2026-07-01') TO ('2026-08-01');


--
-- Name: trip_y2026m08; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m08 FOR VALUES FROM ('2026-08-01') TO ('2026-09-01');


--
-- Name: trip_y2026m09; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m09 FOR VALUES FROM ('2026-09-01') TO ('2026-10-01');


--
-- Name: trip_y2026m10; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m10 FOR VALUES FROM ('2026-10-01') TO ('2026-11-01');


--
-- Name: trip_y2026m11; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m11 FOR VALUES FROM ('2026-11-01') TO ('2026-12-01');


--
-- Name: trip_y2026m12; Type: TABLE ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m12 FOR VALUES FROM ('2026-12-01') TO ('2027-01-01');


--
-- Name: account account_id; Type: DEFAULT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.account ALTER COLUMN account_id SET DEFAULT nextval('account.account_account_id_seq'::regclass);


--
-- Name: address address_id; Type: DEFAULT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.address ALTER COLUMN address_id SET DEFAULT nextval('account.address_address_id_seq'::regclass);


--
-- Name: contact_log contact_id; Type: DEFAULT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.contact_log ALTER COLUMN contact_id SET DEFAULT nextval('account.contact_log_contact_id_seq'::regclass);


--
-- Name: holder holder_id; Type: DEFAULT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.holder ALTER COLUMN holder_id SET DEFAULT nextval('account.holder_holder_id_seq'::regclass);


--
-- Name: ledger ledger_id; Type: DEFAULT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.ledger ALTER COLUMN ledger_id SET DEFAULT nextval('account.ledger_ledger_id_seq'::regclass);


--
-- Name: tag tag_id; Type: DEFAULT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.tag ALTER COLUMN tag_id SET DEFAULT nextval('account.tag_tag_id_seq'::regclass);


--
-- Name: vehicle vehicle_id; Type: DEFAULT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.vehicle ALTER COLUMN vehicle_id SET DEFAULT nextval('account.vehicle_vehicle_id_seq'::regclass);


--
-- Name: account_change change_id; Type: DEFAULT; Schema: audit; Owner: tollprod_owner
--

ALTER TABLE ONLY audit.account_change ALTER COLUMN change_id SET DEFAULT nextval('audit.account_change_change_id_seq'::regclass);


--
-- Name: login_event login_event_id; Type: DEFAULT; Schema: audit; Owner: tollprod_owner
--

ALTER TABLE ONLY audit.login_event ALTER COLUMN login_event_id SET DEFAULT nextval('audit.login_event_login_event_id_seq'::regclass);


--
-- Name: trip_change change_id; Type: DEFAULT; Schema: audit; Owner: tollprod_owner
--

ALTER TABLE ONLY audit.trip_change ALTER COLUMN change_id SET DEFAULT nextval('audit.trip_change_change_id_seq'::regclass);


--
-- Name: billing_cycle cycle_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.billing_cycle ALTER COLUMN cycle_id SET DEFAULT nextval('billing.billing_cycle_cycle_id_seq'::regclass);


--
-- Name: collection_placement placement_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.collection_placement ALTER COLUMN placement_id SET DEFAULT nextval('billing.collection_placement_placement_id_seq'::regclass);


--
-- Name: dispute dispute_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.dispute ALTER COLUMN dispute_id SET DEFAULT nextval('billing.dispute_dispute_id_seq'::regclass);


--
-- Name: dispute_item dispute_item_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.dispute_item ALTER COLUMN dispute_item_id SET DEFAULT nextval('billing.dispute_item_dispute_item_id_seq'::regclass);


--
-- Name: invoice invoice_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.invoice ALTER COLUMN invoice_id SET DEFAULT nextval('billing.invoice_invoice_id_seq'::regclass);


--
-- Name: invoice_line invoice_line_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.invoice_line ALTER COLUMN invoice_line_id SET DEFAULT nextval('billing.invoice_line_invoice_line_id_seq'::regclass);


--
-- Name: line_credit credit_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.line_credit ALTER COLUMN credit_id SET DEFAULT nextval('billing.line_credit_credit_id_seq'::regclass);


--
-- Name: payment payment_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.payment ALTER COLUMN payment_id SET DEFAULT nextval('billing.payment_payment_id_seq'::regclass);


--
-- Name: print_file print_file_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.print_file ALTER COLUMN print_file_id SET DEFAULT nextval('billing.print_file_print_file_id_seq'::regclass);


--
-- Name: refund refund_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.refund ALTER COLUMN refund_id SET DEFAULT nextval('billing.refund_refund_id_seq'::regclass);


--
-- Name: statement_batch batch_id; Type: DEFAULT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.statement_batch ALTER COLUMN batch_id SET DEFAULT nextval('billing.statement_batch_batch_id_seq'::regclass);


--
-- Name: hearing hearing_id; Type: DEFAULT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.hearing ALTER COLUMN hearing_id SET DEFAULT nextval('enforcement.hearing_hearing_id_seq'::regclass);


--
-- Name: notice notice_id; Type: DEFAULT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.notice ALTER COLUMN notice_id SET DEFAULT nextval('enforcement.notice_notice_id_seq'::regclass);


--
-- Name: registration_block block_id; Type: DEFAULT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.registration_block ALTER COLUMN block_id SET DEFAULT nextval('enforcement.registration_block_block_id_seq'::regclass);


--
-- Name: violation_case case_id; Type: DEFAULT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.violation_case ALTER COLUMN case_id SET DEFAULT nextval('enforcement.violation_case_case_id_seq'::regclass);


--
-- Name: away_trip away_trip_id; Type: DEFAULT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.away_trip ALTER COLUMN away_trip_id SET DEFAULT nextval('interop.away_trip_away_trip_id_seq'::regclass);


--
-- Name: file_log file_id; Type: DEFAULT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.file_log ALTER COLUMN file_id SET DEFAULT nextval('interop.file_log_file_id_seq'::regclass);


--
-- Name: settlement settlement_id; Type: DEFAULT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.settlement ALTER COLUMN settlement_id SET DEFAULT nextval('interop.settlement_settlement_id_seq'::regclass);


--
-- Name: job_run job_run_id; Type: DEFAULT; Schema: ops; Owner: tollprod_owner
--

ALTER TABLE ONLY ops.job_run ALTER COLUMN job_run_id SET DEFAULT nextval('ops.job_run_job_run_id_seq'::regclass);


--
-- Name: fee_schedule fee_id; Type: DEFAULT; Schema: ref; Owner: tollprod_owner
--

ALTER TABLE ONLY ref.fee_schedule ALTER COLUMN fee_id SET DEFAULT nextval('ref.fee_schedule_fee_id_seq'::regclass);


--
-- Name: toll_rate rate_id; Type: DEFAULT; Schema: ref; Owner: tollprod_owner
--

ALTER TABLE ONLY ref.toll_rate ALTER COLUMN rate_id SET DEFAULT nextval('ref.toll_rate_rate_id_seq'::regclass);


--
-- Name: firmware_release release_id; Type: DEFAULT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.firmware_release ALTER COLUMN release_id SET DEFAULT nextval('roadside.firmware_release_release_id_seq'::regclass);


--
-- Name: maintenance_ticket ticket_id; Type: DEFAULT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.maintenance_ticket ALTER COLUMN ticket_id SET DEFAULT nextval('roadside.maintenance_ticket_ticket_id_seq'::regclass);


--
-- Name: read_event read_event_id; Type: DEFAULT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.read_event ALTER COLUMN read_event_id SET DEFAULT nextval('roadside.read_event_read_event_id_seq'::regclass);


--
-- Name: trip_stage stage_id; Type: DEFAULT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.trip_stage ALTER COLUMN stage_id SET DEFAULT nextval('roadside.trip_stage_stage_id_seq'::regclass);


--
-- Name: trip trip_id; Type: DEFAULT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip ALTER COLUMN trip_id SET DEFAULT nextval('toll.trip_trip_id_seq'::regclass);


--
-- Name: trip_adjustment adjustment_id; Type: DEFAULT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_adjustment ALTER COLUMN adjustment_id SET DEFAULT nextval('toll.trip_adjustment_adjustment_id_seq'::regclass);


--
-- Name: trip_image image_id; Type: DEFAULT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_image ALTER COLUMN image_id SET DEFAULT nextval('toll.trip_image_image_id_seq'::regclass);


--
-- Name: account account_account_no_key; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.account
    ADD CONSTRAINT account_account_no_key UNIQUE (account_no);


--
-- Name: account account_pkey; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.account
    ADD CONSTRAINT account_pkey PRIMARY KEY (account_id);


--
-- Name: address address_pkey; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.address
    ADD CONSTRAINT address_pkey PRIMARY KEY (address_id);


--
-- Name: auto_replenish auto_replenish_pkey; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.auto_replenish
    ADD CONSTRAINT auto_replenish_pkey PRIMARY KEY (account_id);


--
-- Name: contact_log contact_log_pkey; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.contact_log
    ADD CONSTRAINT contact_log_pkey PRIMARY KEY (contact_id);


--
-- Name: holder holder_pkey; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.holder
    ADD CONSTRAINT holder_pkey PRIMARY KEY (holder_id);


--
-- Name: ledger ledger_pkey; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.ledger
    ADD CONSTRAINT ledger_pkey PRIMARY KEY (ledger_id);


--
-- Name: tag tag_pkey; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.tag
    ADD CONSTRAINT tag_pkey PRIMARY KEY (tag_id);


--
-- Name: tag tag_tag_serial_key; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.tag
    ADD CONSTRAINT tag_tag_serial_key UNIQUE (tag_serial);


--
-- Name: vehicle vehicle_pkey; Type: CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.vehicle
    ADD CONSTRAINT vehicle_pkey PRIMARY KEY (vehicle_id);


--
-- Name: account_change account_change_pkey; Type: CONSTRAINT; Schema: audit; Owner: tollprod_owner
--

ALTER TABLE ONLY audit.account_change
    ADD CONSTRAINT account_change_pkey PRIMARY KEY (change_id);


--
-- Name: login_event login_event_pkey; Type: CONSTRAINT; Schema: audit; Owner: tollprod_owner
--

ALTER TABLE ONLY audit.login_event
    ADD CONSTRAINT login_event_pkey PRIMARY KEY (login_event_id);


--
-- Name: trip_change trip_change_pkey; Type: CONSTRAINT; Schema: audit; Owner: tollprod_owner
--

ALTER TABLE ONLY audit.trip_change
    ADD CONSTRAINT trip_change_pkey PRIMARY KEY (change_id);


--
-- Name: billing_cycle billing_cycle_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.billing_cycle
    ADD CONSTRAINT billing_cycle_pkey PRIMARY KEY (cycle_id);


--
-- Name: collection_placement collection_placement_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.collection_placement
    ADD CONSTRAINT collection_placement_pkey PRIMARY KEY (placement_id);


--
-- Name: dispute_item dispute_item_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.dispute_item
    ADD CONSTRAINT dispute_item_pkey PRIMARY KEY (dispute_item_id);


--
-- Name: dispute dispute_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.dispute
    ADD CONSTRAINT dispute_pkey PRIMARY KEY (dispute_id);


--
-- Name: invoice_line invoice_line_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.invoice_line
    ADD CONSTRAINT invoice_line_pkey PRIMARY KEY (invoice_line_id);


--
-- Name: invoice invoice_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.invoice
    ADD CONSTRAINT invoice_pkey PRIMARY KEY (invoice_id);


--
-- Name: line_credit line_credit_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.line_credit
    ADD CONSTRAINT line_credit_pkey PRIMARY KEY (credit_id);


--
-- Name: payment payment_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.payment
    ADD CONSTRAINT payment_pkey PRIMARY KEY (payment_id);


--
-- Name: print_file print_file_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.print_file
    ADD CONSTRAINT print_file_pkey PRIMARY KEY (print_file_id);


--
-- Name: refund refund_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.refund
    ADD CONSTRAINT refund_pkey PRIMARY KEY (refund_id);


--
-- Name: statement_batch statement_batch_pkey; Type: CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.statement_batch
    ADD CONSTRAINT statement_batch_pkey PRIMARY KEY (batch_id);


--
-- Name: hearing hearing_pkey; Type: CONSTRAINT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.hearing
    ADD CONSTRAINT hearing_pkey PRIMARY KEY (hearing_id);


--
-- Name: notice notice_pkey; Type: CONSTRAINT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.notice
    ADD CONSTRAINT notice_pkey PRIMARY KEY (notice_id);


--
-- Name: registration_block registration_block_pkey; Type: CONSTRAINT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.registration_block
    ADD CONSTRAINT registration_block_pkey PRIMARY KEY (block_id);


--
-- Name: violation_case violation_case_pkey; Type: CONSTRAINT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.violation_case
    ADD CONSTRAINT violation_case_pkey PRIMARY KEY (case_id);


--
-- Name: away_trip away_trip_pkey; Type: CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.away_trip
    ADD CONSTRAINT away_trip_pkey PRIMARY KEY (away_trip_id);


--
-- Name: file_log file_log_pkey; Type: CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.file_log
    ADD CONSTRAINT file_log_pkey PRIMARY KEY (file_id);


--
-- Name: outbound_watermark outbound_watermark_pkey; Type: CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.outbound_watermark
    ADD CONSTRAINT outbound_watermark_pkey PRIMARY KEY (partner_id);


--
-- Name: partner partner_agency_code_key; Type: CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.partner
    ADD CONSTRAINT partner_agency_code_key UNIQUE (agency_code);


--
-- Name: partner partner_pkey; Type: CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.partner
    ADD CONSTRAINT partner_pkey PRIMARY KEY (partner_id);


--
-- Name: settlement settlement_pkey; Type: CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.settlement
    ADD CONSTRAINT settlement_pkey PRIMARY KEY (settlement_id);


--
-- Name: change_log change_log_pkey; Type: CONSTRAINT; Schema: ops; Owner: tollprod_owner
--

ALTER TABLE ONLY ops.change_log
    ADD CONSTRAINT change_log_pkey PRIMARY KEY (change_no);


--
-- Name: config config_pkey; Type: CONSTRAINT; Schema: ops; Owner: tollprod_owner
--

ALTER TABLE ONLY ops.config
    ADD CONSTRAINT config_pkey PRIMARY KEY (key);


--
-- Name: job_run job_run_pkey; Type: CONSTRAINT; Schema: ops; Owner: tollprod_owner
--

ALTER TABLE ONLY ops.job_run
    ADD CONSTRAINT job_run_pkey PRIMARY KEY (job_run_id);


--
-- Name: axle_class axle_class_pkey; Type: CONSTRAINT; Schema: ref; Owner: tollprod_owner
--

ALTER TABLE ONLY ref.axle_class
    ADD CONSTRAINT axle_class_pkey PRIMARY KEY (axle_class);


--
-- Name: fee_schedule fee_schedule_pkey; Type: CONSTRAINT; Schema: ref; Owner: tollprod_owner
--

ALTER TABLE ONLY ref.fee_schedule
    ADD CONSTRAINT fee_schedule_pkey PRIMARY KEY (fee_id);


--
-- Name: holiday holiday_pkey; Type: CONSTRAINT; Schema: ref; Owner: tollprod_owner
--

ALTER TABLE ONLY ref.holiday
    ADD CONSTRAINT holiday_pkey PRIMARY KEY (holiday);


--
-- Name: state_code state_code_pkey; Type: CONSTRAINT; Schema: ref; Owner: tollprod_owner
--

ALTER TABLE ONLY ref.state_code
    ADD CONSTRAINT state_code_pkey PRIMARY KEY (code);


--
-- Name: status_code status_code_pkey; Type: CONSTRAINT; Schema: ref; Owner: tollprod_owner
--

ALTER TABLE ONLY ref.status_code
    ADD CONSTRAINT status_code_pkey PRIMARY KEY (domain, code);


--
-- Name: toll_rate toll_rate_pkey; Type: CONSTRAINT; Schema: ref; Owner: tollprod_owner
--

ALTER TABLE ONLY ref.toll_rate
    ADD CONSTRAINT toll_rate_pkey PRIMARY KEY (rate_id);


--
-- Name: firmware_release firmware_release_pkey; Type: CONSTRAINT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.firmware_release
    ADD CONSTRAINT firmware_release_pkey PRIMARY KEY (release_id);


--
-- Name: lane_heartbeat lane_heartbeat_pkey; Type: CONSTRAINT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.lane_heartbeat
    ADD CONSTRAINT lane_heartbeat_pkey PRIMARY KEY (lane_id, beat_ts);


--
-- Name: lane lane_pkey; Type: CONSTRAINT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.lane
    ADD CONSTRAINT lane_pkey PRIMARY KEY (lane_id);


--
-- Name: maintenance_ticket maintenance_ticket_pkey; Type: CONSTRAINT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.maintenance_ticket
    ADD CONSTRAINT maintenance_ticket_pkey PRIMARY KEY (ticket_id);


--
-- Name: plaza plaza_pkey; Type: CONSTRAINT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.plaza
    ADD CONSTRAINT plaza_pkey PRIMARY KEY (plaza_id);


--
-- Name: read_event read_event_pkey; Type: CONSTRAINT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.read_event
    ADD CONSTRAINT read_event_pkey PRIMARY KEY (read_event_id);


--
-- Name: trip_stage trip_stage_pkey; Type: CONSTRAINT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.trip_stage
    ADD CONSTRAINT trip_stage_pkey PRIMARY KEY (stage_id);


--
-- Name: exempt_plate exempt_plate_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.exempt_plate
    ADD CONSTRAINT exempt_plate_pkey PRIMARY KEY (plate_state, plate_no, valid_from);


--
-- Name: trip_adjustment trip_adjustment_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_adjustment
    ADD CONSTRAINT trip_adjustment_pkey PRIMARY KEY (adjustment_id);


--
-- Name: trip_count_hourly trip_count_hourly_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_count_hourly
    ADD CONSTRAINT trip_count_hourly_pkey PRIMARY KEY (plaza_id, hour_start);


--
-- Name: trip_image trip_image_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_image
    ADD CONSTRAINT trip_image_pkey PRIMARY KEY (image_id);


--
-- Name: trip trip_passage_uq; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip
    ADD CONSTRAINT trip_passage_uq UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip trip_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip
    ADD CONSTRAINT trip_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m01 trip_y2019m01_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m01
    ADD CONSTRAINT trip_y2019m01_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m01 trip_y2019m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m01
    ADD CONSTRAINT trip_y2019m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m02 trip_y2019m02_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m02
    ADD CONSTRAINT trip_y2019m02_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m02 trip_y2019m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m02
    ADD CONSTRAINT trip_y2019m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m03 trip_y2019m03_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m03
    ADD CONSTRAINT trip_y2019m03_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m03 trip_y2019m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m03
    ADD CONSTRAINT trip_y2019m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m04 trip_y2019m04_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m04
    ADD CONSTRAINT trip_y2019m04_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m04 trip_y2019m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m04
    ADD CONSTRAINT trip_y2019m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m05 trip_y2019m05_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m05
    ADD CONSTRAINT trip_y2019m05_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m05 trip_y2019m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m05
    ADD CONSTRAINT trip_y2019m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m06 trip_y2019m06_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m06
    ADD CONSTRAINT trip_y2019m06_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m06 trip_y2019m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m06
    ADD CONSTRAINT trip_y2019m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m07 trip_y2019m07_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m07
    ADD CONSTRAINT trip_y2019m07_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m07 trip_y2019m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m07
    ADD CONSTRAINT trip_y2019m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m08 trip_y2019m08_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m08
    ADD CONSTRAINT trip_y2019m08_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m08 trip_y2019m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m08
    ADD CONSTRAINT trip_y2019m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m09 trip_y2019m09_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m09
    ADD CONSTRAINT trip_y2019m09_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m09 trip_y2019m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m09
    ADD CONSTRAINT trip_y2019m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m10 trip_y2019m10_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m10
    ADD CONSTRAINT trip_y2019m10_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m10 trip_y2019m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m10
    ADD CONSTRAINT trip_y2019m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m11 trip_y2019m11_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m11
    ADD CONSTRAINT trip_y2019m11_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m11 trip_y2019m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m11
    ADD CONSTRAINT trip_y2019m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m12 trip_y2019m12_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m12
    ADD CONSTRAINT trip_y2019m12_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2019m12 trip_y2019m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2019m12
    ADD CONSTRAINT trip_y2019m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m01 trip_y2020m01_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m01
    ADD CONSTRAINT trip_y2020m01_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m01 trip_y2020m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m01
    ADD CONSTRAINT trip_y2020m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m02 trip_y2020m02_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m02
    ADD CONSTRAINT trip_y2020m02_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m02 trip_y2020m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m02
    ADD CONSTRAINT trip_y2020m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m03 trip_y2020m03_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m03
    ADD CONSTRAINT trip_y2020m03_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m03 trip_y2020m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m03
    ADD CONSTRAINT trip_y2020m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m04 trip_y2020m04_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m04
    ADD CONSTRAINT trip_y2020m04_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m04 trip_y2020m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m04
    ADD CONSTRAINT trip_y2020m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m05 trip_y2020m05_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m05
    ADD CONSTRAINT trip_y2020m05_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m05 trip_y2020m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m05
    ADD CONSTRAINT trip_y2020m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m06 trip_y2020m06_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m06
    ADD CONSTRAINT trip_y2020m06_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m06 trip_y2020m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m06
    ADD CONSTRAINT trip_y2020m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m07 trip_y2020m07_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m07
    ADD CONSTRAINT trip_y2020m07_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m07 trip_y2020m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m07
    ADD CONSTRAINT trip_y2020m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m08 trip_y2020m08_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m08
    ADD CONSTRAINT trip_y2020m08_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m08 trip_y2020m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m08
    ADD CONSTRAINT trip_y2020m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m09 trip_y2020m09_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m09
    ADD CONSTRAINT trip_y2020m09_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m09 trip_y2020m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m09
    ADD CONSTRAINT trip_y2020m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m10 trip_y2020m10_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m10
    ADD CONSTRAINT trip_y2020m10_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m10 trip_y2020m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m10
    ADD CONSTRAINT trip_y2020m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m11 trip_y2020m11_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m11
    ADD CONSTRAINT trip_y2020m11_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m11 trip_y2020m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m11
    ADD CONSTRAINT trip_y2020m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m12 trip_y2020m12_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m12
    ADD CONSTRAINT trip_y2020m12_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2020m12 trip_y2020m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2020m12
    ADD CONSTRAINT trip_y2020m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m01 trip_y2021m01_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m01
    ADD CONSTRAINT trip_y2021m01_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m01 trip_y2021m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m01
    ADD CONSTRAINT trip_y2021m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m02 trip_y2021m02_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m02
    ADD CONSTRAINT trip_y2021m02_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m02 trip_y2021m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m02
    ADD CONSTRAINT trip_y2021m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m03 trip_y2021m03_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m03
    ADD CONSTRAINT trip_y2021m03_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m03 trip_y2021m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m03
    ADD CONSTRAINT trip_y2021m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m04 trip_y2021m04_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m04
    ADD CONSTRAINT trip_y2021m04_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m04 trip_y2021m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m04
    ADD CONSTRAINT trip_y2021m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m05 trip_y2021m05_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m05
    ADD CONSTRAINT trip_y2021m05_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m05 trip_y2021m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m05
    ADD CONSTRAINT trip_y2021m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m06 trip_y2021m06_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m06
    ADD CONSTRAINT trip_y2021m06_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m06 trip_y2021m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m06
    ADD CONSTRAINT trip_y2021m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m07 trip_y2021m07_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m07
    ADD CONSTRAINT trip_y2021m07_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m07 trip_y2021m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m07
    ADD CONSTRAINT trip_y2021m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m08 trip_y2021m08_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m08
    ADD CONSTRAINT trip_y2021m08_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m08 trip_y2021m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m08
    ADD CONSTRAINT trip_y2021m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m09 trip_y2021m09_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m09
    ADD CONSTRAINT trip_y2021m09_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m09 trip_y2021m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m09
    ADD CONSTRAINT trip_y2021m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m10 trip_y2021m10_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m10
    ADD CONSTRAINT trip_y2021m10_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m10 trip_y2021m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m10
    ADD CONSTRAINT trip_y2021m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m11 trip_y2021m11_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m11
    ADD CONSTRAINT trip_y2021m11_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m11 trip_y2021m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m11
    ADD CONSTRAINT trip_y2021m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m12 trip_y2021m12_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m12
    ADD CONSTRAINT trip_y2021m12_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2021m12 trip_y2021m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2021m12
    ADD CONSTRAINT trip_y2021m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m01 trip_y2022m01_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m01
    ADD CONSTRAINT trip_y2022m01_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m01 trip_y2022m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m01
    ADD CONSTRAINT trip_y2022m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m02 trip_y2022m02_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m02
    ADD CONSTRAINT trip_y2022m02_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m02 trip_y2022m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m02
    ADD CONSTRAINT trip_y2022m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m03 trip_y2022m03_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m03
    ADD CONSTRAINT trip_y2022m03_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m03 trip_y2022m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m03
    ADD CONSTRAINT trip_y2022m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m04 trip_y2022m04_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m04
    ADD CONSTRAINT trip_y2022m04_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m04 trip_y2022m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m04
    ADD CONSTRAINT trip_y2022m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m05 trip_y2022m05_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m05
    ADD CONSTRAINT trip_y2022m05_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m05 trip_y2022m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m05
    ADD CONSTRAINT trip_y2022m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m06 trip_y2022m06_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m06
    ADD CONSTRAINT trip_y2022m06_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m06 trip_y2022m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m06
    ADD CONSTRAINT trip_y2022m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m07 trip_y2022m07_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m07
    ADD CONSTRAINT trip_y2022m07_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m07 trip_y2022m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m07
    ADD CONSTRAINT trip_y2022m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m08 trip_y2022m08_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m08
    ADD CONSTRAINT trip_y2022m08_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m08 trip_y2022m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m08
    ADD CONSTRAINT trip_y2022m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m09 trip_y2022m09_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m09
    ADD CONSTRAINT trip_y2022m09_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m09 trip_y2022m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m09
    ADD CONSTRAINT trip_y2022m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m10 trip_y2022m10_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m10
    ADD CONSTRAINT trip_y2022m10_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m10 trip_y2022m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m10
    ADD CONSTRAINT trip_y2022m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m11 trip_y2022m11_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m11
    ADD CONSTRAINT trip_y2022m11_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m11 trip_y2022m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m11
    ADD CONSTRAINT trip_y2022m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m12 trip_y2022m12_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m12
    ADD CONSTRAINT trip_y2022m12_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2022m12 trip_y2022m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2022m12
    ADD CONSTRAINT trip_y2022m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m01 trip_y2023m01_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m01
    ADD CONSTRAINT trip_y2023m01_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m01 trip_y2023m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m01
    ADD CONSTRAINT trip_y2023m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m02 trip_y2023m02_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m02
    ADD CONSTRAINT trip_y2023m02_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m02 trip_y2023m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m02
    ADD CONSTRAINT trip_y2023m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m03 trip_y2023m03_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m03
    ADD CONSTRAINT trip_y2023m03_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m03 trip_y2023m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m03
    ADD CONSTRAINT trip_y2023m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m04 trip_y2023m04_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m04
    ADD CONSTRAINT trip_y2023m04_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m04 trip_y2023m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m04
    ADD CONSTRAINT trip_y2023m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m05 trip_y2023m05_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m05
    ADD CONSTRAINT trip_y2023m05_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m05 trip_y2023m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m05
    ADD CONSTRAINT trip_y2023m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m06 trip_y2023m06_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m06
    ADD CONSTRAINT trip_y2023m06_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m06 trip_y2023m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m06
    ADD CONSTRAINT trip_y2023m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m07 trip_y2023m07_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m07
    ADD CONSTRAINT trip_y2023m07_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m07 trip_y2023m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m07
    ADD CONSTRAINT trip_y2023m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m08 trip_y2023m08_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m08
    ADD CONSTRAINT trip_y2023m08_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m08 trip_y2023m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m08
    ADD CONSTRAINT trip_y2023m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m09 trip_y2023m09_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m09
    ADD CONSTRAINT trip_y2023m09_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m09 trip_y2023m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m09
    ADD CONSTRAINT trip_y2023m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m10 trip_y2023m10_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m10
    ADD CONSTRAINT trip_y2023m10_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m10 trip_y2023m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m10
    ADD CONSTRAINT trip_y2023m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m11 trip_y2023m11_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m11
    ADD CONSTRAINT trip_y2023m11_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m11 trip_y2023m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m11
    ADD CONSTRAINT trip_y2023m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m12 trip_y2023m12_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m12
    ADD CONSTRAINT trip_y2023m12_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2023m12 trip_y2023m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2023m12
    ADD CONSTRAINT trip_y2023m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m01 trip_y2024m01_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m01
    ADD CONSTRAINT trip_y2024m01_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m01 trip_y2024m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m01
    ADD CONSTRAINT trip_y2024m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m02 trip_y2024m02_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m02
    ADD CONSTRAINT trip_y2024m02_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m02 trip_y2024m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m02
    ADD CONSTRAINT trip_y2024m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m03 trip_y2024m03_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m03
    ADD CONSTRAINT trip_y2024m03_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m03 trip_y2024m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m03
    ADD CONSTRAINT trip_y2024m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m04 trip_y2024m04_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m04
    ADD CONSTRAINT trip_y2024m04_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m04 trip_y2024m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m04
    ADD CONSTRAINT trip_y2024m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m05 trip_y2024m05_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m05
    ADD CONSTRAINT trip_y2024m05_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m05 trip_y2024m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m05
    ADD CONSTRAINT trip_y2024m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m06 trip_y2024m06_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m06
    ADD CONSTRAINT trip_y2024m06_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m06 trip_y2024m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m06
    ADD CONSTRAINT trip_y2024m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m07 trip_y2024m07_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m07
    ADD CONSTRAINT trip_y2024m07_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m07 trip_y2024m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m07
    ADD CONSTRAINT trip_y2024m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m08 trip_y2024m08_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m08
    ADD CONSTRAINT trip_y2024m08_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m08 trip_y2024m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m08
    ADD CONSTRAINT trip_y2024m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m09 trip_y2024m09_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m09
    ADD CONSTRAINT trip_y2024m09_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m09 trip_y2024m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m09
    ADD CONSTRAINT trip_y2024m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m10 trip_y2024m10_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m10
    ADD CONSTRAINT trip_y2024m10_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m10 trip_y2024m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m10
    ADD CONSTRAINT trip_y2024m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m11 trip_y2024m11_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m11
    ADD CONSTRAINT trip_y2024m11_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m11 trip_y2024m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m11
    ADD CONSTRAINT trip_y2024m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m12 trip_y2024m12_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m12
    ADD CONSTRAINT trip_y2024m12_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2024m12 trip_y2024m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2024m12
    ADD CONSTRAINT trip_y2024m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m01 trip_y2025m01_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m01
    ADD CONSTRAINT trip_y2025m01_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m01 trip_y2025m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m01
    ADD CONSTRAINT trip_y2025m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m02 trip_y2025m02_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m02
    ADD CONSTRAINT trip_y2025m02_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m02 trip_y2025m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m02
    ADD CONSTRAINT trip_y2025m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m03 trip_y2025m03_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m03
    ADD CONSTRAINT trip_y2025m03_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m03 trip_y2025m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m03
    ADD CONSTRAINT trip_y2025m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m04 trip_y2025m04_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m04
    ADD CONSTRAINT trip_y2025m04_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m04 trip_y2025m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m04
    ADD CONSTRAINT trip_y2025m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m05 trip_y2025m05_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m05
    ADD CONSTRAINT trip_y2025m05_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m05 trip_y2025m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m05
    ADD CONSTRAINT trip_y2025m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m06 trip_y2025m06_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m06
    ADD CONSTRAINT trip_y2025m06_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m06 trip_y2025m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m06
    ADD CONSTRAINT trip_y2025m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m07 trip_y2025m07_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m07
    ADD CONSTRAINT trip_y2025m07_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m07 trip_y2025m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m07
    ADD CONSTRAINT trip_y2025m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m08 trip_y2025m08_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m08
    ADD CONSTRAINT trip_y2025m08_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m08 trip_y2025m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m08
    ADD CONSTRAINT trip_y2025m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m09 trip_y2025m09_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m09
    ADD CONSTRAINT trip_y2025m09_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m09 trip_y2025m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m09
    ADD CONSTRAINT trip_y2025m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m10 trip_y2025m10_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m10
    ADD CONSTRAINT trip_y2025m10_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m10 trip_y2025m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m10
    ADD CONSTRAINT trip_y2025m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m11 trip_y2025m11_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m11
    ADD CONSTRAINT trip_y2025m11_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m11 trip_y2025m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m11
    ADD CONSTRAINT trip_y2025m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m12 trip_y2025m12_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m12
    ADD CONSTRAINT trip_y2025m12_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2025m12 trip_y2025m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2025m12
    ADD CONSTRAINT trip_y2025m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m01 trip_y2026m01_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m01
    ADD CONSTRAINT trip_y2026m01_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m01 trip_y2026m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m01
    ADD CONSTRAINT trip_y2026m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m02 trip_y2026m02_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m02
    ADD CONSTRAINT trip_y2026m02_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m02 trip_y2026m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m02
    ADD CONSTRAINT trip_y2026m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m03 trip_y2026m03_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m03
    ADD CONSTRAINT trip_y2026m03_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m03 trip_y2026m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m03
    ADD CONSTRAINT trip_y2026m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m04 trip_y2026m04_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m04
    ADD CONSTRAINT trip_y2026m04_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m04 trip_y2026m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m04
    ADD CONSTRAINT trip_y2026m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m05 trip_y2026m05_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m05
    ADD CONSTRAINT trip_y2026m05_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m05 trip_y2026m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m05
    ADD CONSTRAINT trip_y2026m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m06 trip_y2026m06_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m06
    ADD CONSTRAINT trip_y2026m06_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m06 trip_y2026m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m06
    ADD CONSTRAINT trip_y2026m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m07 trip_y2026m07_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m07
    ADD CONSTRAINT trip_y2026m07_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m07 trip_y2026m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m07
    ADD CONSTRAINT trip_y2026m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m08 trip_y2026m08_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m08
    ADD CONSTRAINT trip_y2026m08_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m08 trip_y2026m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m08
    ADD CONSTRAINT trip_y2026m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m09 trip_y2026m09_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m09
    ADD CONSTRAINT trip_y2026m09_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m09 trip_y2026m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m09
    ADD CONSTRAINT trip_y2026m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m10 trip_y2026m10_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m10
    ADD CONSTRAINT trip_y2026m10_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m10 trip_y2026m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m10
    ADD CONSTRAINT trip_y2026m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m11 trip_y2026m11_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m11
    ADD CONSTRAINT trip_y2026m11_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m11 trip_y2026m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m11
    ADD CONSTRAINT trip_y2026m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m12 trip_y2026m12_lane_id_passage_ts_trip_date_key; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m12
    ADD CONSTRAINT trip_y2026m12_lane_id_passage_ts_trip_date_key UNIQUE (lane_id, passage_ts, trip_date);


--
-- Name: trip_y2026m12 trip_y2026m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_y2026m12
    ADD CONSTRAINT trip_y2026m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: vehicle_plate_idx; Type: INDEX; Schema: account; Owner: tollprod_owner
--

CREATE INDEX vehicle_plate_idx ON account.vehicle USING btree (plate_state, plate_no);


--
-- Name: trip_change_trip_idx; Type: INDEX; Schema: audit; Owner: tollprod_owner
--

CREATE INDEX trip_change_trip_idx ON audit.trip_change USING btree (trip_id);


--
-- Name: dispute_item_txn_idx; Type: INDEX; Schema: billing; Owner: tollprod_owner
--

CREATE INDEX dispute_item_txn_idx ON billing.dispute_item USING btree (source_txn);


--
-- Name: invoice_account_idx; Type: INDEX; Schema: billing; Owner: tollprod_owner
--

CREATE INDEX invoice_account_idx ON billing.invoice USING btree (account_id, issued_on);


--
-- Name: invoice_line_invoice_idx; Type: INDEX; Schema: billing; Owner: tollprod_owner
--

CREATE INDEX invoice_line_invoice_idx ON billing.invoice_line USING btree (invoice_id);


--
-- Name: invoice_line_modified_idx; Type: INDEX; Schema: billing; Owner: tollprod_owner
--

CREATE INDEX invoice_line_modified_idx ON billing.invoice_line USING btree (last_modified);


--
-- Name: invoice_line_trip_kind_uq; Type: INDEX; Schema: billing; Owner: tollprod_owner
--

CREATE UNIQUE INDEX invoice_line_trip_kind_uq ON billing.invoice_line USING btree (trip_id, trip_date, line_kind) WHERE (line_status <> 'X'::bpchar);


--
-- Name: line_credit_line_idx; Type: INDEX; Schema: billing; Owner: tollprod_owner
--

CREATE INDEX line_credit_line_idx ON billing.line_credit USING btree (invoice_line_id);


--
-- Name: violation_case_plate_idx; Type: INDEX; Schema: enforcement; Owner: tollprod_owner
--

CREATE INDEX violation_case_plate_idx ON enforcement.violation_case USING btree (plate_state, plate_no);


--
-- Name: away_trip_file_idx; Type: INDEX; Schema: interop; Owner: tollprod_owner
--

CREATE INDEX away_trip_file_idx ON interop.away_trip USING btree (file_id);


--
-- Name: away_trip_home_idx; Type: INDEX; Schema: interop; Owner: tollprod_owner
--

CREATE INDEX away_trip_home_idx ON interop.away_trip USING btree (home_ref);


--
-- Name: read_event_ts_idx; Type: INDEX; Schema: roadside; Owner: tollprod_owner
--

CREATE INDEX read_event_ts_idx ON roadside.read_event USING brin (read_ts);


--
-- Name: mv_plaza_month_uq; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE UNIQUE INDEX mv_plaza_month_uq ON toll.mv_plaza_month USING btree (plaza_id, month);


--
-- Name: trip_account_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_account_idx ON ONLY toll.trip USING btree (account_id, trip_date);


--
-- Name: trip_adjustment_trip_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_adjustment_trip_idx ON toll.trip_adjustment USING btree (trip_id, trip_date);


--
-- Name: trip_image_trip_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_image_trip_idx ON toll.trip_image USING btree (trip_id);


--
-- Name: trip_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_modified_idx ON ONLY toll.trip USING btree (last_modified);


--
-- Name: trip_plate_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_plate_idx ON ONLY toll.trip USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m01_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m01_account_id_trip_date_idx ON toll.trip_y2019m01 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m01_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m01_last_modified_idx ON toll.trip_y2019m01 USING btree (last_modified);


--
-- Name: trip_y2019m01_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m01_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m01 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m02_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m02_account_id_trip_date_idx ON toll.trip_y2019m02 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m02_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m02_last_modified_idx ON toll.trip_y2019m02 USING btree (last_modified);


--
-- Name: trip_y2019m02_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m02_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m02 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m03_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m03_account_id_trip_date_idx ON toll.trip_y2019m03 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m03_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m03_last_modified_idx ON toll.trip_y2019m03 USING btree (last_modified);


--
-- Name: trip_y2019m03_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m03_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m03 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m04_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m04_account_id_trip_date_idx ON toll.trip_y2019m04 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m04_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m04_last_modified_idx ON toll.trip_y2019m04 USING btree (last_modified);


--
-- Name: trip_y2019m04_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m04_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m04 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m05_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m05_account_id_trip_date_idx ON toll.trip_y2019m05 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m05_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m05_last_modified_idx ON toll.trip_y2019m05 USING btree (last_modified);


--
-- Name: trip_y2019m05_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m05_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m05 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m06_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m06_account_id_trip_date_idx ON toll.trip_y2019m06 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m06_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m06_last_modified_idx ON toll.trip_y2019m06 USING btree (last_modified);


--
-- Name: trip_y2019m06_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m06_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m06 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m07_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m07_account_id_trip_date_idx ON toll.trip_y2019m07 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m07_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m07_last_modified_idx ON toll.trip_y2019m07 USING btree (last_modified);


--
-- Name: trip_y2019m07_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m07_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m07 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m08_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m08_account_id_trip_date_idx ON toll.trip_y2019m08 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m08_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m08_last_modified_idx ON toll.trip_y2019m08 USING btree (last_modified);


--
-- Name: trip_y2019m08_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m08_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m08 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m09_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m09_account_id_trip_date_idx ON toll.trip_y2019m09 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m09_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m09_last_modified_idx ON toll.trip_y2019m09 USING btree (last_modified);


--
-- Name: trip_y2019m09_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m09_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m09 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m10_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m10_account_id_trip_date_idx ON toll.trip_y2019m10 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m10_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m10_last_modified_idx ON toll.trip_y2019m10 USING btree (last_modified);


--
-- Name: trip_y2019m10_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m10_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m10 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m11_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m11_account_id_trip_date_idx ON toll.trip_y2019m11 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m11_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m11_last_modified_idx ON toll.trip_y2019m11 USING btree (last_modified);


--
-- Name: trip_y2019m11_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m11_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m11 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m12_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m12_account_id_trip_date_idx ON toll.trip_y2019m12 USING btree (account_id, trip_date);


--
-- Name: trip_y2019m12_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m12_last_modified_idx ON toll.trip_y2019m12 USING btree (last_modified);


--
-- Name: trip_y2019m12_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2019m12_plate_state_plate_no_trip_date_idx ON toll.trip_y2019m12 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m01_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m01_account_id_trip_date_idx ON toll.trip_y2020m01 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m01_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m01_last_modified_idx ON toll.trip_y2020m01 USING btree (last_modified);


--
-- Name: trip_y2020m01_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m01_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m01 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m02_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m02_account_id_trip_date_idx ON toll.trip_y2020m02 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m02_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m02_last_modified_idx ON toll.trip_y2020m02 USING btree (last_modified);


--
-- Name: trip_y2020m02_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m02_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m02 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m03_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m03_account_id_trip_date_idx ON toll.trip_y2020m03 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m03_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m03_last_modified_idx ON toll.trip_y2020m03 USING btree (last_modified);


--
-- Name: trip_y2020m03_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m03_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m03 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m04_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m04_account_id_trip_date_idx ON toll.trip_y2020m04 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m04_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m04_last_modified_idx ON toll.trip_y2020m04 USING btree (last_modified);


--
-- Name: trip_y2020m04_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m04_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m04 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m05_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m05_account_id_trip_date_idx ON toll.trip_y2020m05 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m05_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m05_last_modified_idx ON toll.trip_y2020m05 USING btree (last_modified);


--
-- Name: trip_y2020m05_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m05_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m05 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m06_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m06_account_id_trip_date_idx ON toll.trip_y2020m06 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m06_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m06_last_modified_idx ON toll.trip_y2020m06 USING btree (last_modified);


--
-- Name: trip_y2020m06_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m06_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m06 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m07_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m07_account_id_trip_date_idx ON toll.trip_y2020m07 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m07_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m07_last_modified_idx ON toll.trip_y2020m07 USING btree (last_modified);


--
-- Name: trip_y2020m07_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m07_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m07 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m08_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m08_account_id_trip_date_idx ON toll.trip_y2020m08 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m08_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m08_last_modified_idx ON toll.trip_y2020m08 USING btree (last_modified);


--
-- Name: trip_y2020m08_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m08_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m08 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m09_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m09_account_id_trip_date_idx ON toll.trip_y2020m09 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m09_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m09_last_modified_idx ON toll.trip_y2020m09 USING btree (last_modified);


--
-- Name: trip_y2020m09_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m09_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m09 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m10_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m10_account_id_trip_date_idx ON toll.trip_y2020m10 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m10_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m10_last_modified_idx ON toll.trip_y2020m10 USING btree (last_modified);


--
-- Name: trip_y2020m10_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m10_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m10 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m11_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m11_account_id_trip_date_idx ON toll.trip_y2020m11 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m11_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m11_last_modified_idx ON toll.trip_y2020m11 USING btree (last_modified);


--
-- Name: trip_y2020m11_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m11_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m11 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2020m12_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m12_account_id_trip_date_idx ON toll.trip_y2020m12 USING btree (account_id, trip_date);


--
-- Name: trip_y2020m12_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m12_last_modified_idx ON toll.trip_y2020m12 USING btree (last_modified);


--
-- Name: trip_y2020m12_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2020m12_plate_state_plate_no_trip_date_idx ON toll.trip_y2020m12 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m01_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m01_account_id_trip_date_idx ON toll.trip_y2021m01 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m01_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m01_last_modified_idx ON toll.trip_y2021m01 USING btree (last_modified);


--
-- Name: trip_y2021m01_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m01_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m01 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m02_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m02_account_id_trip_date_idx ON toll.trip_y2021m02 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m02_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m02_last_modified_idx ON toll.trip_y2021m02 USING btree (last_modified);


--
-- Name: trip_y2021m02_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m02_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m02 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m03_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m03_account_id_trip_date_idx ON toll.trip_y2021m03 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m03_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m03_last_modified_idx ON toll.trip_y2021m03 USING btree (last_modified);


--
-- Name: trip_y2021m03_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m03_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m03 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m04_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m04_account_id_trip_date_idx ON toll.trip_y2021m04 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m04_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m04_last_modified_idx ON toll.trip_y2021m04 USING btree (last_modified);


--
-- Name: trip_y2021m04_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m04_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m04 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m05_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m05_account_id_trip_date_idx ON toll.trip_y2021m05 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m05_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m05_last_modified_idx ON toll.trip_y2021m05 USING btree (last_modified);


--
-- Name: trip_y2021m05_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m05_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m05 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m06_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m06_account_id_trip_date_idx ON toll.trip_y2021m06 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m06_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m06_last_modified_idx ON toll.trip_y2021m06 USING btree (last_modified);


--
-- Name: trip_y2021m06_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m06_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m06 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m07_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m07_account_id_trip_date_idx ON toll.trip_y2021m07 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m07_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m07_last_modified_idx ON toll.trip_y2021m07 USING btree (last_modified);


--
-- Name: trip_y2021m07_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m07_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m07 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m08_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m08_account_id_trip_date_idx ON toll.trip_y2021m08 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m08_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m08_last_modified_idx ON toll.trip_y2021m08 USING btree (last_modified);


--
-- Name: trip_y2021m08_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m08_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m08 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m09_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m09_account_id_trip_date_idx ON toll.trip_y2021m09 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m09_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m09_last_modified_idx ON toll.trip_y2021m09 USING btree (last_modified);


--
-- Name: trip_y2021m09_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m09_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m09 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m10_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m10_account_id_trip_date_idx ON toll.trip_y2021m10 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m10_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m10_last_modified_idx ON toll.trip_y2021m10 USING btree (last_modified);


--
-- Name: trip_y2021m10_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m10_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m10 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m11_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m11_account_id_trip_date_idx ON toll.trip_y2021m11 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m11_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m11_last_modified_idx ON toll.trip_y2021m11 USING btree (last_modified);


--
-- Name: trip_y2021m11_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m11_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m11 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2021m12_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m12_account_id_trip_date_idx ON toll.trip_y2021m12 USING btree (account_id, trip_date);


--
-- Name: trip_y2021m12_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m12_last_modified_idx ON toll.trip_y2021m12 USING btree (last_modified);


--
-- Name: trip_y2021m12_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2021m12_plate_state_plate_no_trip_date_idx ON toll.trip_y2021m12 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m01_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m01_account_id_trip_date_idx ON toll.trip_y2022m01 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m01_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m01_last_modified_idx ON toll.trip_y2022m01 USING btree (last_modified);


--
-- Name: trip_y2022m01_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m01_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m01 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m02_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m02_account_id_trip_date_idx ON toll.trip_y2022m02 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m02_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m02_last_modified_idx ON toll.trip_y2022m02 USING btree (last_modified);


--
-- Name: trip_y2022m02_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m02_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m02 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m03_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m03_account_id_trip_date_idx ON toll.trip_y2022m03 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m03_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m03_last_modified_idx ON toll.trip_y2022m03 USING btree (last_modified);


--
-- Name: trip_y2022m03_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m03_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m03 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m04_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m04_account_id_trip_date_idx ON toll.trip_y2022m04 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m04_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m04_last_modified_idx ON toll.trip_y2022m04 USING btree (last_modified);


--
-- Name: trip_y2022m04_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m04_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m04 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m05_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m05_account_id_trip_date_idx ON toll.trip_y2022m05 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m05_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m05_last_modified_idx ON toll.trip_y2022m05 USING btree (last_modified);


--
-- Name: trip_y2022m05_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m05_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m05 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m06_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m06_account_id_trip_date_idx ON toll.trip_y2022m06 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m06_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m06_last_modified_idx ON toll.trip_y2022m06 USING btree (last_modified);


--
-- Name: trip_y2022m06_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m06_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m06 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m07_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m07_account_id_trip_date_idx ON toll.trip_y2022m07 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m07_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m07_last_modified_idx ON toll.trip_y2022m07 USING btree (last_modified);


--
-- Name: trip_y2022m07_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m07_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m07 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m08_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m08_account_id_trip_date_idx ON toll.trip_y2022m08 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m08_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m08_last_modified_idx ON toll.trip_y2022m08 USING btree (last_modified);


--
-- Name: trip_y2022m08_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m08_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m08 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m09_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m09_account_id_trip_date_idx ON toll.trip_y2022m09 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m09_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m09_last_modified_idx ON toll.trip_y2022m09 USING btree (last_modified);


--
-- Name: trip_y2022m09_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m09_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m09 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m10_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m10_account_id_trip_date_idx ON toll.trip_y2022m10 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m10_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m10_last_modified_idx ON toll.trip_y2022m10 USING btree (last_modified);


--
-- Name: trip_y2022m10_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m10_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m10 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m11_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m11_account_id_trip_date_idx ON toll.trip_y2022m11 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m11_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m11_last_modified_idx ON toll.trip_y2022m11 USING btree (last_modified);


--
-- Name: trip_y2022m11_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m11_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m11 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2022m12_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m12_account_id_trip_date_idx ON toll.trip_y2022m12 USING btree (account_id, trip_date);


--
-- Name: trip_y2022m12_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m12_last_modified_idx ON toll.trip_y2022m12 USING btree (last_modified);


--
-- Name: trip_y2022m12_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2022m12_plate_state_plate_no_trip_date_idx ON toll.trip_y2022m12 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m01_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m01_account_id_trip_date_idx ON toll.trip_y2023m01 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m01_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m01_last_modified_idx ON toll.trip_y2023m01 USING btree (last_modified);


--
-- Name: trip_y2023m01_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m01_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m01 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m02_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m02_account_id_trip_date_idx ON toll.trip_y2023m02 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m02_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m02_last_modified_idx ON toll.trip_y2023m02 USING btree (last_modified);


--
-- Name: trip_y2023m02_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m02_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m02 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m03_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m03_account_id_trip_date_idx ON toll.trip_y2023m03 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m03_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m03_last_modified_idx ON toll.trip_y2023m03 USING btree (last_modified);


--
-- Name: trip_y2023m03_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m03_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m03 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m04_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m04_account_id_trip_date_idx ON toll.trip_y2023m04 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m04_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m04_last_modified_idx ON toll.trip_y2023m04 USING btree (last_modified);


--
-- Name: trip_y2023m04_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m04_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m04 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m05_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m05_account_id_trip_date_idx ON toll.trip_y2023m05 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m05_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m05_last_modified_idx ON toll.trip_y2023m05 USING btree (last_modified);


--
-- Name: trip_y2023m05_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m05_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m05 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m06_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m06_account_id_trip_date_idx ON toll.trip_y2023m06 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m06_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m06_last_modified_idx ON toll.trip_y2023m06 USING btree (last_modified);


--
-- Name: trip_y2023m06_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m06_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m06 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m07_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m07_account_id_trip_date_idx ON toll.trip_y2023m07 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m07_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m07_last_modified_idx ON toll.trip_y2023m07 USING btree (last_modified);


--
-- Name: trip_y2023m07_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m07_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m07 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m08_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m08_account_id_trip_date_idx ON toll.trip_y2023m08 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m08_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m08_last_modified_idx ON toll.trip_y2023m08 USING btree (last_modified);


--
-- Name: trip_y2023m08_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m08_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m08 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m09_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m09_account_id_trip_date_idx ON toll.trip_y2023m09 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m09_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m09_last_modified_idx ON toll.trip_y2023m09 USING btree (last_modified);


--
-- Name: trip_y2023m09_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m09_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m09 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m10_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m10_account_id_trip_date_idx ON toll.trip_y2023m10 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m10_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m10_last_modified_idx ON toll.trip_y2023m10 USING btree (last_modified);


--
-- Name: trip_y2023m10_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m10_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m10 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m11_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m11_account_id_trip_date_idx ON toll.trip_y2023m11 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m11_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m11_last_modified_idx ON toll.trip_y2023m11 USING btree (last_modified);


--
-- Name: trip_y2023m11_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m11_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m11 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2023m12_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m12_account_id_trip_date_idx ON toll.trip_y2023m12 USING btree (account_id, trip_date);


--
-- Name: trip_y2023m12_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m12_last_modified_idx ON toll.trip_y2023m12 USING btree (last_modified);


--
-- Name: trip_y2023m12_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2023m12_plate_state_plate_no_trip_date_idx ON toll.trip_y2023m12 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m01_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m01_account_id_trip_date_idx ON toll.trip_y2024m01 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m01_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m01_last_modified_idx ON toll.trip_y2024m01 USING btree (last_modified);


--
-- Name: trip_y2024m01_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m01_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m01 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m02_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m02_account_id_trip_date_idx ON toll.trip_y2024m02 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m02_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m02_last_modified_idx ON toll.trip_y2024m02 USING btree (last_modified);


--
-- Name: trip_y2024m02_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m02_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m02 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m03_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m03_account_id_trip_date_idx ON toll.trip_y2024m03 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m03_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m03_last_modified_idx ON toll.trip_y2024m03 USING btree (last_modified);


--
-- Name: trip_y2024m03_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m03_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m03 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m04_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m04_account_id_trip_date_idx ON toll.trip_y2024m04 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m04_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m04_last_modified_idx ON toll.trip_y2024m04 USING btree (last_modified);


--
-- Name: trip_y2024m04_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m04_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m04 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m05_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m05_account_id_trip_date_idx ON toll.trip_y2024m05 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m05_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m05_last_modified_idx ON toll.trip_y2024m05 USING btree (last_modified);


--
-- Name: trip_y2024m05_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m05_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m05 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m06_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m06_account_id_trip_date_idx ON toll.trip_y2024m06 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m06_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m06_last_modified_idx ON toll.trip_y2024m06 USING btree (last_modified);


--
-- Name: trip_y2024m06_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m06_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m06 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m07_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m07_account_id_trip_date_idx ON toll.trip_y2024m07 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m07_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m07_last_modified_idx ON toll.trip_y2024m07 USING btree (last_modified);


--
-- Name: trip_y2024m07_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m07_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m07 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m08_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m08_account_id_trip_date_idx ON toll.trip_y2024m08 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m08_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m08_last_modified_idx ON toll.trip_y2024m08 USING btree (last_modified);


--
-- Name: trip_y2024m08_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m08_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m08 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m09_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m09_account_id_trip_date_idx ON toll.trip_y2024m09 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m09_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m09_last_modified_idx ON toll.trip_y2024m09 USING btree (last_modified);


--
-- Name: trip_y2024m09_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m09_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m09 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m10_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m10_account_id_trip_date_idx ON toll.trip_y2024m10 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m10_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m10_last_modified_idx ON toll.trip_y2024m10 USING btree (last_modified);


--
-- Name: trip_y2024m10_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m10_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m10 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m11_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m11_account_id_trip_date_idx ON toll.trip_y2024m11 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m11_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m11_last_modified_idx ON toll.trip_y2024m11 USING btree (last_modified);


--
-- Name: trip_y2024m11_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m11_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m11 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2024m12_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m12_account_id_trip_date_idx ON toll.trip_y2024m12 USING btree (account_id, trip_date);


--
-- Name: trip_y2024m12_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m12_last_modified_idx ON toll.trip_y2024m12 USING btree (last_modified);


--
-- Name: trip_y2024m12_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2024m12_plate_state_plate_no_trip_date_idx ON toll.trip_y2024m12 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m01_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m01_account_id_trip_date_idx ON toll.trip_y2025m01 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m01_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m01_last_modified_idx ON toll.trip_y2025m01 USING btree (last_modified);


--
-- Name: trip_y2025m01_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m01_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m01 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m02_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m02_account_id_trip_date_idx ON toll.trip_y2025m02 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m02_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m02_last_modified_idx ON toll.trip_y2025m02 USING btree (last_modified);


--
-- Name: trip_y2025m02_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m02_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m02 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m03_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m03_account_id_trip_date_idx ON toll.trip_y2025m03 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m03_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m03_last_modified_idx ON toll.trip_y2025m03 USING btree (last_modified);


--
-- Name: trip_y2025m03_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m03_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m03 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m04_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m04_account_id_trip_date_idx ON toll.trip_y2025m04 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m04_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m04_last_modified_idx ON toll.trip_y2025m04 USING btree (last_modified);


--
-- Name: trip_y2025m04_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m04_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m04 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m05_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m05_account_id_trip_date_idx ON toll.trip_y2025m05 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m05_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m05_last_modified_idx ON toll.trip_y2025m05 USING btree (last_modified);


--
-- Name: trip_y2025m05_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m05_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m05 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m06_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m06_account_id_trip_date_idx ON toll.trip_y2025m06 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m06_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m06_last_modified_idx ON toll.trip_y2025m06 USING btree (last_modified);


--
-- Name: trip_y2025m06_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m06_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m06 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m07_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m07_account_id_trip_date_idx ON toll.trip_y2025m07 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m07_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m07_last_modified_idx ON toll.trip_y2025m07 USING btree (last_modified);


--
-- Name: trip_y2025m07_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m07_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m07 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m08_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m08_account_id_trip_date_idx ON toll.trip_y2025m08 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m08_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m08_last_modified_idx ON toll.trip_y2025m08 USING btree (last_modified);


--
-- Name: trip_y2025m08_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m08_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m08 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m09_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m09_account_id_trip_date_idx ON toll.trip_y2025m09 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m09_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m09_last_modified_idx ON toll.trip_y2025m09 USING btree (last_modified);


--
-- Name: trip_y2025m09_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m09_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m09 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m10_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m10_account_id_trip_date_idx ON toll.trip_y2025m10 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m10_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m10_last_modified_idx ON toll.trip_y2025m10 USING btree (last_modified);


--
-- Name: trip_y2025m10_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m10_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m10 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m11_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m11_account_id_trip_date_idx ON toll.trip_y2025m11 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m11_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m11_last_modified_idx ON toll.trip_y2025m11 USING btree (last_modified);


--
-- Name: trip_y2025m11_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m11_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m11 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2025m12_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m12_account_id_trip_date_idx ON toll.trip_y2025m12 USING btree (account_id, trip_date);


--
-- Name: trip_y2025m12_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m12_last_modified_idx ON toll.trip_y2025m12 USING btree (last_modified);


--
-- Name: trip_y2025m12_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2025m12_plate_state_plate_no_trip_date_idx ON toll.trip_y2025m12 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m01_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m01_account_id_trip_date_idx ON toll.trip_y2026m01 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m01_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m01_last_modified_idx ON toll.trip_y2026m01 USING btree (last_modified);


--
-- Name: trip_y2026m01_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m01_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m01 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m02_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m02_account_id_trip_date_idx ON toll.trip_y2026m02 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m02_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m02_last_modified_idx ON toll.trip_y2026m02 USING btree (last_modified);


--
-- Name: trip_y2026m02_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m02_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m02 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m03_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m03_account_id_trip_date_idx ON toll.trip_y2026m03 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m03_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m03_last_modified_idx ON toll.trip_y2026m03 USING btree (last_modified);


--
-- Name: trip_y2026m03_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m03_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m03 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m04_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m04_account_id_trip_date_idx ON toll.trip_y2026m04 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m04_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m04_last_modified_idx ON toll.trip_y2026m04 USING btree (last_modified);


--
-- Name: trip_y2026m04_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m04_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m04 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m05_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m05_account_id_trip_date_idx ON toll.trip_y2026m05 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m05_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m05_last_modified_idx ON toll.trip_y2026m05 USING btree (last_modified);


--
-- Name: trip_y2026m05_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m05_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m05 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m06_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m06_account_id_trip_date_idx ON toll.trip_y2026m06 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m06_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m06_last_modified_idx ON toll.trip_y2026m06 USING btree (last_modified);


--
-- Name: trip_y2026m06_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m06_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m06 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m07_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m07_account_id_trip_date_idx ON toll.trip_y2026m07 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m07_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m07_last_modified_idx ON toll.trip_y2026m07 USING btree (last_modified);


--
-- Name: trip_y2026m07_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m07_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m07 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m08_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m08_account_id_trip_date_idx ON toll.trip_y2026m08 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m08_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m08_last_modified_idx ON toll.trip_y2026m08 USING btree (last_modified);


--
-- Name: trip_y2026m08_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m08_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m08 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m09_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m09_account_id_trip_date_idx ON toll.trip_y2026m09 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m09_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m09_last_modified_idx ON toll.trip_y2026m09 USING btree (last_modified);


--
-- Name: trip_y2026m09_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m09_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m09 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m10_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m10_account_id_trip_date_idx ON toll.trip_y2026m10 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m10_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m10_last_modified_idx ON toll.trip_y2026m10 USING btree (last_modified);


--
-- Name: trip_y2026m10_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m10_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m10 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m11_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m11_account_id_trip_date_idx ON toll.trip_y2026m11 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m11_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m11_last_modified_idx ON toll.trip_y2026m11 USING btree (last_modified);


--
-- Name: trip_y2026m11_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m11_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m11 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2026m12_account_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m12_account_id_trip_date_idx ON toll.trip_y2026m12 USING btree (account_id, trip_date);


--
-- Name: trip_y2026m12_last_modified_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m12_last_modified_idx ON toll.trip_y2026m12 USING btree (last_modified);


--
-- Name: trip_y2026m12_plate_state_plate_no_trip_date_idx; Type: INDEX; Schema: toll; Owner: tollprod_owner
--

CREATE INDEX trip_y2026m12_plate_state_plate_no_trip_date_idx ON toll.trip_y2026m12 USING btree (plate_state, plate_no, trip_date) WHERE (account_id IS NULL);


--
-- Name: trip_y2019m01_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m01_account_id_trip_date_idx;


--
-- Name: trip_y2019m01_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m01_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m01_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m01_last_modified_idx;


--
-- Name: trip_y2019m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m01_pkey;


--
-- Name: trip_y2019m01_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m01_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m02_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m02_account_id_trip_date_idx;


--
-- Name: trip_y2019m02_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m02_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m02_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m02_last_modified_idx;


--
-- Name: trip_y2019m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m02_pkey;


--
-- Name: trip_y2019m02_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m02_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m03_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m03_account_id_trip_date_idx;


--
-- Name: trip_y2019m03_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m03_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m03_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m03_last_modified_idx;


--
-- Name: trip_y2019m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m03_pkey;


--
-- Name: trip_y2019m03_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m03_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m04_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m04_account_id_trip_date_idx;


--
-- Name: trip_y2019m04_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m04_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m04_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m04_last_modified_idx;


--
-- Name: trip_y2019m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m04_pkey;


--
-- Name: trip_y2019m04_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m04_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m05_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m05_account_id_trip_date_idx;


--
-- Name: trip_y2019m05_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m05_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m05_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m05_last_modified_idx;


--
-- Name: trip_y2019m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m05_pkey;


--
-- Name: trip_y2019m05_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m05_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m06_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m06_account_id_trip_date_idx;


--
-- Name: trip_y2019m06_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m06_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m06_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m06_last_modified_idx;


--
-- Name: trip_y2019m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m06_pkey;


--
-- Name: trip_y2019m06_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m06_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m07_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m07_account_id_trip_date_idx;


--
-- Name: trip_y2019m07_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m07_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m07_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m07_last_modified_idx;


--
-- Name: trip_y2019m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m07_pkey;


--
-- Name: trip_y2019m07_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m07_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m08_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m08_account_id_trip_date_idx;


--
-- Name: trip_y2019m08_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m08_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m08_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m08_last_modified_idx;


--
-- Name: trip_y2019m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m08_pkey;


--
-- Name: trip_y2019m08_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m08_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m09_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m09_account_id_trip_date_idx;


--
-- Name: trip_y2019m09_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m09_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m09_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m09_last_modified_idx;


--
-- Name: trip_y2019m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m09_pkey;


--
-- Name: trip_y2019m09_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m09_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m10_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m10_account_id_trip_date_idx;


--
-- Name: trip_y2019m10_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m10_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m10_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m10_last_modified_idx;


--
-- Name: trip_y2019m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m10_pkey;


--
-- Name: trip_y2019m10_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m10_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m11_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m11_account_id_trip_date_idx;


--
-- Name: trip_y2019m11_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m11_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m11_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m11_last_modified_idx;


--
-- Name: trip_y2019m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m11_pkey;


--
-- Name: trip_y2019m11_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m11_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2019m12_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2019m12_account_id_trip_date_idx;


--
-- Name: trip_y2019m12_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2019m12_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2019m12_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2019m12_last_modified_idx;


--
-- Name: trip_y2019m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m12_pkey;


--
-- Name: trip_y2019m12_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2019m12_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m01_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m01_account_id_trip_date_idx;


--
-- Name: trip_y2020m01_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m01_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m01_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m01_last_modified_idx;


--
-- Name: trip_y2020m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m01_pkey;


--
-- Name: trip_y2020m01_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m01_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m02_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m02_account_id_trip_date_idx;


--
-- Name: trip_y2020m02_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m02_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m02_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m02_last_modified_idx;


--
-- Name: trip_y2020m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m02_pkey;


--
-- Name: trip_y2020m02_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m02_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m03_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m03_account_id_trip_date_idx;


--
-- Name: trip_y2020m03_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m03_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m03_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m03_last_modified_idx;


--
-- Name: trip_y2020m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m03_pkey;


--
-- Name: trip_y2020m03_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m03_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m04_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m04_account_id_trip_date_idx;


--
-- Name: trip_y2020m04_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m04_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m04_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m04_last_modified_idx;


--
-- Name: trip_y2020m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m04_pkey;


--
-- Name: trip_y2020m04_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m04_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m05_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m05_account_id_trip_date_idx;


--
-- Name: trip_y2020m05_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m05_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m05_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m05_last_modified_idx;


--
-- Name: trip_y2020m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m05_pkey;


--
-- Name: trip_y2020m05_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m05_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m06_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m06_account_id_trip_date_idx;


--
-- Name: trip_y2020m06_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m06_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m06_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m06_last_modified_idx;


--
-- Name: trip_y2020m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m06_pkey;


--
-- Name: trip_y2020m06_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m06_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m07_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m07_account_id_trip_date_idx;


--
-- Name: trip_y2020m07_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m07_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m07_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m07_last_modified_idx;


--
-- Name: trip_y2020m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m07_pkey;


--
-- Name: trip_y2020m07_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m07_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m08_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m08_account_id_trip_date_idx;


--
-- Name: trip_y2020m08_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m08_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m08_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m08_last_modified_idx;


--
-- Name: trip_y2020m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m08_pkey;


--
-- Name: trip_y2020m08_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m08_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m09_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m09_account_id_trip_date_idx;


--
-- Name: trip_y2020m09_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m09_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m09_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m09_last_modified_idx;


--
-- Name: trip_y2020m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m09_pkey;


--
-- Name: trip_y2020m09_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m09_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m10_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m10_account_id_trip_date_idx;


--
-- Name: trip_y2020m10_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m10_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m10_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m10_last_modified_idx;


--
-- Name: trip_y2020m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m10_pkey;


--
-- Name: trip_y2020m10_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m10_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m11_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m11_account_id_trip_date_idx;


--
-- Name: trip_y2020m11_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m11_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m11_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m11_last_modified_idx;


--
-- Name: trip_y2020m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m11_pkey;


--
-- Name: trip_y2020m11_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m11_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2020m12_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2020m12_account_id_trip_date_idx;


--
-- Name: trip_y2020m12_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2020m12_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2020m12_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2020m12_last_modified_idx;


--
-- Name: trip_y2020m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m12_pkey;


--
-- Name: trip_y2020m12_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2020m12_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m01_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m01_account_id_trip_date_idx;


--
-- Name: trip_y2021m01_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m01_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m01_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m01_last_modified_idx;


--
-- Name: trip_y2021m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m01_pkey;


--
-- Name: trip_y2021m01_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m01_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m02_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m02_account_id_trip_date_idx;


--
-- Name: trip_y2021m02_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m02_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m02_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m02_last_modified_idx;


--
-- Name: trip_y2021m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m02_pkey;


--
-- Name: trip_y2021m02_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m02_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m03_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m03_account_id_trip_date_idx;


--
-- Name: trip_y2021m03_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m03_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m03_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m03_last_modified_idx;


--
-- Name: trip_y2021m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m03_pkey;


--
-- Name: trip_y2021m03_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m03_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m04_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m04_account_id_trip_date_idx;


--
-- Name: trip_y2021m04_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m04_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m04_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m04_last_modified_idx;


--
-- Name: trip_y2021m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m04_pkey;


--
-- Name: trip_y2021m04_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m04_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m05_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m05_account_id_trip_date_idx;


--
-- Name: trip_y2021m05_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m05_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m05_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m05_last_modified_idx;


--
-- Name: trip_y2021m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m05_pkey;


--
-- Name: trip_y2021m05_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m05_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m06_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m06_account_id_trip_date_idx;


--
-- Name: trip_y2021m06_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m06_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m06_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m06_last_modified_idx;


--
-- Name: trip_y2021m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m06_pkey;


--
-- Name: trip_y2021m06_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m06_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m07_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m07_account_id_trip_date_idx;


--
-- Name: trip_y2021m07_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m07_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m07_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m07_last_modified_idx;


--
-- Name: trip_y2021m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m07_pkey;


--
-- Name: trip_y2021m07_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m07_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m08_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m08_account_id_trip_date_idx;


--
-- Name: trip_y2021m08_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m08_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m08_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m08_last_modified_idx;


--
-- Name: trip_y2021m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m08_pkey;


--
-- Name: trip_y2021m08_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m08_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m09_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m09_account_id_trip_date_idx;


--
-- Name: trip_y2021m09_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m09_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m09_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m09_last_modified_idx;


--
-- Name: trip_y2021m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m09_pkey;


--
-- Name: trip_y2021m09_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m09_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m10_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m10_account_id_trip_date_idx;


--
-- Name: trip_y2021m10_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m10_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m10_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m10_last_modified_idx;


--
-- Name: trip_y2021m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m10_pkey;


--
-- Name: trip_y2021m10_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m10_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m11_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m11_account_id_trip_date_idx;


--
-- Name: trip_y2021m11_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m11_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m11_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m11_last_modified_idx;


--
-- Name: trip_y2021m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m11_pkey;


--
-- Name: trip_y2021m11_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m11_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2021m12_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2021m12_account_id_trip_date_idx;


--
-- Name: trip_y2021m12_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2021m12_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2021m12_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2021m12_last_modified_idx;


--
-- Name: trip_y2021m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m12_pkey;


--
-- Name: trip_y2021m12_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2021m12_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m01_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m01_account_id_trip_date_idx;


--
-- Name: trip_y2022m01_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m01_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m01_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m01_last_modified_idx;


--
-- Name: trip_y2022m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m01_pkey;


--
-- Name: trip_y2022m01_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m01_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m02_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m02_account_id_trip_date_idx;


--
-- Name: trip_y2022m02_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m02_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m02_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m02_last_modified_idx;


--
-- Name: trip_y2022m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m02_pkey;


--
-- Name: trip_y2022m02_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m02_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m03_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m03_account_id_trip_date_idx;


--
-- Name: trip_y2022m03_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m03_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m03_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m03_last_modified_idx;


--
-- Name: trip_y2022m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m03_pkey;


--
-- Name: trip_y2022m03_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m03_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m04_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m04_account_id_trip_date_idx;


--
-- Name: trip_y2022m04_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m04_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m04_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m04_last_modified_idx;


--
-- Name: trip_y2022m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m04_pkey;


--
-- Name: trip_y2022m04_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m04_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m05_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m05_account_id_trip_date_idx;


--
-- Name: trip_y2022m05_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m05_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m05_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m05_last_modified_idx;


--
-- Name: trip_y2022m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m05_pkey;


--
-- Name: trip_y2022m05_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m05_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m06_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m06_account_id_trip_date_idx;


--
-- Name: trip_y2022m06_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m06_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m06_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m06_last_modified_idx;


--
-- Name: trip_y2022m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m06_pkey;


--
-- Name: trip_y2022m06_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m06_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m07_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m07_account_id_trip_date_idx;


--
-- Name: trip_y2022m07_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m07_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m07_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m07_last_modified_idx;


--
-- Name: trip_y2022m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m07_pkey;


--
-- Name: trip_y2022m07_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m07_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m08_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m08_account_id_trip_date_idx;


--
-- Name: trip_y2022m08_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m08_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m08_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m08_last_modified_idx;


--
-- Name: trip_y2022m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m08_pkey;


--
-- Name: trip_y2022m08_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m08_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m09_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m09_account_id_trip_date_idx;


--
-- Name: trip_y2022m09_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m09_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m09_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m09_last_modified_idx;


--
-- Name: trip_y2022m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m09_pkey;


--
-- Name: trip_y2022m09_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m09_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m10_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m10_account_id_trip_date_idx;


--
-- Name: trip_y2022m10_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m10_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m10_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m10_last_modified_idx;


--
-- Name: trip_y2022m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m10_pkey;


--
-- Name: trip_y2022m10_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m10_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m11_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m11_account_id_trip_date_idx;


--
-- Name: trip_y2022m11_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m11_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m11_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m11_last_modified_idx;


--
-- Name: trip_y2022m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m11_pkey;


--
-- Name: trip_y2022m11_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m11_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2022m12_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2022m12_account_id_trip_date_idx;


--
-- Name: trip_y2022m12_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2022m12_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2022m12_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2022m12_last_modified_idx;


--
-- Name: trip_y2022m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m12_pkey;


--
-- Name: trip_y2022m12_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2022m12_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m01_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m01_account_id_trip_date_idx;


--
-- Name: trip_y2023m01_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m01_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m01_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m01_last_modified_idx;


--
-- Name: trip_y2023m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m01_pkey;


--
-- Name: trip_y2023m01_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m01_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m02_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m02_account_id_trip_date_idx;


--
-- Name: trip_y2023m02_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m02_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m02_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m02_last_modified_idx;


--
-- Name: trip_y2023m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m02_pkey;


--
-- Name: trip_y2023m02_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m02_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m03_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m03_account_id_trip_date_idx;


--
-- Name: trip_y2023m03_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m03_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m03_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m03_last_modified_idx;


--
-- Name: trip_y2023m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m03_pkey;


--
-- Name: trip_y2023m03_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m03_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m04_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m04_account_id_trip_date_idx;


--
-- Name: trip_y2023m04_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m04_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m04_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m04_last_modified_idx;


--
-- Name: trip_y2023m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m04_pkey;


--
-- Name: trip_y2023m04_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m04_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m05_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m05_account_id_trip_date_idx;


--
-- Name: trip_y2023m05_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m05_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m05_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m05_last_modified_idx;


--
-- Name: trip_y2023m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m05_pkey;


--
-- Name: trip_y2023m05_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m05_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m06_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m06_account_id_trip_date_idx;


--
-- Name: trip_y2023m06_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m06_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m06_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m06_last_modified_idx;


--
-- Name: trip_y2023m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m06_pkey;


--
-- Name: trip_y2023m06_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m06_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m07_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m07_account_id_trip_date_idx;


--
-- Name: trip_y2023m07_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m07_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m07_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m07_last_modified_idx;


--
-- Name: trip_y2023m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m07_pkey;


--
-- Name: trip_y2023m07_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m07_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m08_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m08_account_id_trip_date_idx;


--
-- Name: trip_y2023m08_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m08_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m08_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m08_last_modified_idx;


--
-- Name: trip_y2023m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m08_pkey;


--
-- Name: trip_y2023m08_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m08_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m09_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m09_account_id_trip_date_idx;


--
-- Name: trip_y2023m09_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m09_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m09_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m09_last_modified_idx;


--
-- Name: trip_y2023m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m09_pkey;


--
-- Name: trip_y2023m09_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m09_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m10_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m10_account_id_trip_date_idx;


--
-- Name: trip_y2023m10_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m10_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m10_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m10_last_modified_idx;


--
-- Name: trip_y2023m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m10_pkey;


--
-- Name: trip_y2023m10_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m10_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m11_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m11_account_id_trip_date_idx;


--
-- Name: trip_y2023m11_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m11_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m11_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m11_last_modified_idx;


--
-- Name: trip_y2023m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m11_pkey;


--
-- Name: trip_y2023m11_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m11_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2023m12_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2023m12_account_id_trip_date_idx;


--
-- Name: trip_y2023m12_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2023m12_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2023m12_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2023m12_last_modified_idx;


--
-- Name: trip_y2023m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m12_pkey;


--
-- Name: trip_y2023m12_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2023m12_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m01_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m01_account_id_trip_date_idx;


--
-- Name: trip_y2024m01_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m01_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m01_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m01_last_modified_idx;


--
-- Name: trip_y2024m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m01_pkey;


--
-- Name: trip_y2024m01_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m01_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m02_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m02_account_id_trip_date_idx;


--
-- Name: trip_y2024m02_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m02_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m02_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m02_last_modified_idx;


--
-- Name: trip_y2024m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m02_pkey;


--
-- Name: trip_y2024m02_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m02_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m03_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m03_account_id_trip_date_idx;


--
-- Name: trip_y2024m03_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m03_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m03_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m03_last_modified_idx;


--
-- Name: trip_y2024m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m03_pkey;


--
-- Name: trip_y2024m03_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m03_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m04_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m04_account_id_trip_date_idx;


--
-- Name: trip_y2024m04_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m04_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m04_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m04_last_modified_idx;


--
-- Name: trip_y2024m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m04_pkey;


--
-- Name: trip_y2024m04_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m04_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m05_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m05_account_id_trip_date_idx;


--
-- Name: trip_y2024m05_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m05_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m05_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m05_last_modified_idx;


--
-- Name: trip_y2024m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m05_pkey;


--
-- Name: trip_y2024m05_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m05_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m06_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m06_account_id_trip_date_idx;


--
-- Name: trip_y2024m06_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m06_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m06_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m06_last_modified_idx;


--
-- Name: trip_y2024m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m06_pkey;


--
-- Name: trip_y2024m06_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m06_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m07_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m07_account_id_trip_date_idx;


--
-- Name: trip_y2024m07_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m07_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m07_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m07_last_modified_idx;


--
-- Name: trip_y2024m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m07_pkey;


--
-- Name: trip_y2024m07_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m07_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m08_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m08_account_id_trip_date_idx;


--
-- Name: trip_y2024m08_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m08_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m08_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m08_last_modified_idx;


--
-- Name: trip_y2024m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m08_pkey;


--
-- Name: trip_y2024m08_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m08_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m09_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m09_account_id_trip_date_idx;


--
-- Name: trip_y2024m09_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m09_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m09_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m09_last_modified_idx;


--
-- Name: trip_y2024m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m09_pkey;


--
-- Name: trip_y2024m09_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m09_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m10_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m10_account_id_trip_date_idx;


--
-- Name: trip_y2024m10_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m10_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m10_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m10_last_modified_idx;


--
-- Name: trip_y2024m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m10_pkey;


--
-- Name: trip_y2024m10_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m10_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m11_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m11_account_id_trip_date_idx;


--
-- Name: trip_y2024m11_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m11_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m11_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m11_last_modified_idx;


--
-- Name: trip_y2024m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m11_pkey;


--
-- Name: trip_y2024m11_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m11_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2024m12_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2024m12_account_id_trip_date_idx;


--
-- Name: trip_y2024m12_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2024m12_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2024m12_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2024m12_last_modified_idx;


--
-- Name: trip_y2024m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m12_pkey;


--
-- Name: trip_y2024m12_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2024m12_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m01_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m01_account_id_trip_date_idx;


--
-- Name: trip_y2025m01_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m01_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m01_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m01_last_modified_idx;


--
-- Name: trip_y2025m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m01_pkey;


--
-- Name: trip_y2025m01_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m01_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m02_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m02_account_id_trip_date_idx;


--
-- Name: trip_y2025m02_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m02_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m02_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m02_last_modified_idx;


--
-- Name: trip_y2025m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m02_pkey;


--
-- Name: trip_y2025m02_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m02_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m03_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m03_account_id_trip_date_idx;


--
-- Name: trip_y2025m03_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m03_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m03_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m03_last_modified_idx;


--
-- Name: trip_y2025m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m03_pkey;


--
-- Name: trip_y2025m03_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m03_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m04_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m04_account_id_trip_date_idx;


--
-- Name: trip_y2025m04_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m04_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m04_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m04_last_modified_idx;


--
-- Name: trip_y2025m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m04_pkey;


--
-- Name: trip_y2025m04_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m04_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m05_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m05_account_id_trip_date_idx;


--
-- Name: trip_y2025m05_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m05_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m05_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m05_last_modified_idx;


--
-- Name: trip_y2025m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m05_pkey;


--
-- Name: trip_y2025m05_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m05_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m06_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m06_account_id_trip_date_idx;


--
-- Name: trip_y2025m06_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m06_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m06_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m06_last_modified_idx;


--
-- Name: trip_y2025m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m06_pkey;


--
-- Name: trip_y2025m06_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m06_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m07_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m07_account_id_trip_date_idx;


--
-- Name: trip_y2025m07_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m07_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m07_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m07_last_modified_idx;


--
-- Name: trip_y2025m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m07_pkey;


--
-- Name: trip_y2025m07_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m07_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m08_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m08_account_id_trip_date_idx;


--
-- Name: trip_y2025m08_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m08_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m08_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m08_last_modified_idx;


--
-- Name: trip_y2025m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m08_pkey;


--
-- Name: trip_y2025m08_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m08_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m09_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m09_account_id_trip_date_idx;


--
-- Name: trip_y2025m09_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m09_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m09_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m09_last_modified_idx;


--
-- Name: trip_y2025m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m09_pkey;


--
-- Name: trip_y2025m09_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m09_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m10_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m10_account_id_trip_date_idx;


--
-- Name: trip_y2025m10_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m10_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m10_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m10_last_modified_idx;


--
-- Name: trip_y2025m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m10_pkey;


--
-- Name: trip_y2025m10_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m10_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m11_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m11_account_id_trip_date_idx;


--
-- Name: trip_y2025m11_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m11_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m11_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m11_last_modified_idx;


--
-- Name: trip_y2025m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m11_pkey;


--
-- Name: trip_y2025m11_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m11_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2025m12_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2025m12_account_id_trip_date_idx;


--
-- Name: trip_y2025m12_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2025m12_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2025m12_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2025m12_last_modified_idx;


--
-- Name: trip_y2025m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m12_pkey;


--
-- Name: trip_y2025m12_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2025m12_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m01_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m01_account_id_trip_date_idx;


--
-- Name: trip_y2026m01_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m01_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m01_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m01_last_modified_idx;


--
-- Name: trip_y2026m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m01_pkey;


--
-- Name: trip_y2026m01_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m01_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m02_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m02_account_id_trip_date_idx;


--
-- Name: trip_y2026m02_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m02_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m02_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m02_last_modified_idx;


--
-- Name: trip_y2026m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m02_pkey;


--
-- Name: trip_y2026m02_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m02_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m03_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m03_account_id_trip_date_idx;


--
-- Name: trip_y2026m03_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m03_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m03_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m03_last_modified_idx;


--
-- Name: trip_y2026m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m03_pkey;


--
-- Name: trip_y2026m03_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m03_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m04_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m04_account_id_trip_date_idx;


--
-- Name: trip_y2026m04_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m04_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m04_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m04_last_modified_idx;


--
-- Name: trip_y2026m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m04_pkey;


--
-- Name: trip_y2026m04_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m04_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m05_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m05_account_id_trip_date_idx;


--
-- Name: trip_y2026m05_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m05_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m05_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m05_last_modified_idx;


--
-- Name: trip_y2026m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m05_pkey;


--
-- Name: trip_y2026m05_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m05_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m06_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m06_account_id_trip_date_idx;


--
-- Name: trip_y2026m06_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m06_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m06_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m06_last_modified_idx;


--
-- Name: trip_y2026m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m06_pkey;


--
-- Name: trip_y2026m06_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m06_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m07_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m07_account_id_trip_date_idx;


--
-- Name: trip_y2026m07_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m07_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m07_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m07_last_modified_idx;


--
-- Name: trip_y2026m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m07_pkey;


--
-- Name: trip_y2026m07_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m07_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m08_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m08_account_id_trip_date_idx;


--
-- Name: trip_y2026m08_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m08_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m08_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m08_last_modified_idx;


--
-- Name: trip_y2026m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m08_pkey;


--
-- Name: trip_y2026m08_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m08_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m09_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m09_account_id_trip_date_idx;


--
-- Name: trip_y2026m09_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m09_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m09_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m09_last_modified_idx;


--
-- Name: trip_y2026m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m09_pkey;


--
-- Name: trip_y2026m09_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m09_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m10_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m10_account_id_trip_date_idx;


--
-- Name: trip_y2026m10_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m10_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m10_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m10_last_modified_idx;


--
-- Name: trip_y2026m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m10_pkey;


--
-- Name: trip_y2026m10_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m10_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m11_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m11_account_id_trip_date_idx;


--
-- Name: trip_y2026m11_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m11_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m11_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m11_last_modified_idx;


--
-- Name: trip_y2026m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m11_pkey;


--
-- Name: trip_y2026m11_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m11_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_y2026m12_account_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_account_idx ATTACH PARTITION toll.trip_y2026m12_account_id_trip_date_idx;


--
-- Name: trip_y2026m12_lane_id_passage_ts_trip_date_key; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_passage_uq ATTACH PARTITION toll.trip_y2026m12_lane_id_passage_ts_trip_date_key;


--
-- Name: trip_y2026m12_last_modified_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_modified_idx ATTACH PARTITION toll.trip_y2026m12_last_modified_idx;


--
-- Name: trip_y2026m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m12_pkey;


--
-- Name: trip_y2026m12_plate_state_plate_no_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: tollprod_owner
--

ALTER INDEX toll.trip_plate_idx ATTACH PARTITION toll.trip_y2026m12_plate_state_plate_no_trip_date_idx;


--
-- Name: trip_plaza_lane_st; Type: STATISTICS; Schema: toll; Owner: tollprod_owner
--

CREATE STATISTICS toll.trip_plaza_lane_st (dependencies) ON plaza_id, lane_id FROM toll.trip;


ALTER STATISTICS toll.trip_plaza_lane_st OWNER TO tollprod_owner;

--
-- Name: v_line_net _RETURN; Type: RULE; Schema: billing; Owner: tollprod_owner
--

CREATE OR REPLACE VIEW billing.v_line_net AS
 SELECT l.invoice_line_id,
    l.invoice_id,
    (l.amount_cents - COALESCE(sum(c.credit_cents), (0)::bigint)) AS net_cents
   FROM (billing.invoice_line l
     LEFT JOIN billing.line_credit c USING (invoice_line_id))
  GROUP BY l.invoice_line_id;


--
-- Name: v_lane_status _RETURN; Type: RULE; Schema: roadside; Owner: tollprod_owner
--

CREATE OR REPLACE VIEW roadside.v_lane_status AS
 SELECT l.lane_id,
    l.plaza_id,
    max(h.beat_ts) AS last_beat
   FROM (roadside.lane l
     LEFT JOIN roadside.lane_heartbeat h USING (lane_id))
  GROUP BY l.lane_id;


--
-- Name: account trg_account_touch; Type: TRIGGER; Schema: account; Owner: tollprod_owner
--

CREATE TRIGGER trg_account_touch BEFORE UPDATE ON account.account FOR EACH ROW EXECUTE FUNCTION toll.touch_last_modified();


--
-- Name: invoice_line trg_line_total; Type: TRIGGER; Schema: billing; Owner: tollprod_owner
--

CREATE TRIGGER trg_line_total AFTER INSERT OR DELETE OR UPDATE OF amount_cents ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION billing.roll_invoice_total();


--
-- Name: invoice_line trg_line_touch; Type: TRIGGER; Schema: billing; Owner: tollprod_owner
--

CREATE TRIGGER trg_line_touch BEFORE UPDATE ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION toll.touch_last_modified();


--
-- Name: trip trg_trip_audit; Type: TRIGGER; Schema: toll; Owner: tollprod_owner
--

CREATE TRIGGER trg_trip_audit AFTER UPDATE ON toll.trip FOR EACH ROW EXECUTE FUNCTION toll.log_trip_change();


--
-- Name: trip trg_trip_no_delete; Type: TRIGGER; Schema: toll; Owner: tollprod_owner
--

CREATE TRIGGER trg_trip_no_delete BEFORE DELETE ON toll.trip FOR EACH ROW EXECUTE FUNCTION toll.refuse_delete();


--
-- Name: trip trg_trip_touch; Type: TRIGGER; Schema: toll; Owner: tollprod_owner
--

CREATE TRIGGER trg_trip_touch BEFORE UPDATE ON toll.trip FOR EACH ROW EXECUTE FUNCTION toll.touch_last_modified();


--
-- Name: address address_account_id_fkey; Type: FK CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.address
    ADD CONSTRAINT address_account_id_fkey FOREIGN KEY (account_id) REFERENCES account.account(account_id);


--
-- Name: auto_replenish auto_replenish_account_id_fkey; Type: FK CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.auto_replenish
    ADD CONSTRAINT auto_replenish_account_id_fkey FOREIGN KEY (account_id) REFERENCES account.account(account_id);


--
-- Name: contact_log contact_log_account_id_fkey; Type: FK CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.contact_log
    ADD CONSTRAINT contact_log_account_id_fkey FOREIGN KEY (account_id) REFERENCES account.account(account_id);


--
-- Name: holder holder_account_id_fkey; Type: FK CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.holder
    ADD CONSTRAINT holder_account_id_fkey FOREIGN KEY (account_id) REFERENCES account.account(account_id);


--
-- Name: tag tag_account_id_fkey; Type: FK CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.tag
    ADD CONSTRAINT tag_account_id_fkey FOREIGN KEY (account_id) REFERENCES account.account(account_id);


--
-- Name: vehicle vehicle_account_id_fkey; Type: FK CONSTRAINT; Schema: account; Owner: tollprod_owner
--

ALTER TABLE ONLY account.vehicle
    ADD CONSTRAINT vehicle_account_id_fkey FOREIGN KEY (account_id) REFERENCES account.account(account_id);


--
-- Name: collection_placement collection_placement_invoice_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.collection_placement
    ADD CONSTRAINT collection_placement_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id);


--
-- Name: dispute dispute_invoice_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.dispute
    ADD CONSTRAINT dispute_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id);


--
-- Name: dispute_item dispute_item_dispute_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.dispute_item
    ADD CONSTRAINT dispute_item_dispute_id_fkey FOREIGN KEY (dispute_id) REFERENCES billing.dispute(dispute_id);


--
-- Name: invoice invoice_account_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.invoice
    ADD CONSTRAINT invoice_account_id_fkey FOREIGN KEY (account_id) REFERENCES account.account(account_id);


--
-- Name: invoice invoice_cycle_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.invoice
    ADD CONSTRAINT invoice_cycle_id_fkey FOREIGN KEY (cycle_id) REFERENCES billing.billing_cycle(cycle_id);


--
-- Name: invoice_line invoice_line_invoice_fk; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.invoice_line
    ADD CONSTRAINT invoice_line_invoice_fk FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id);


--
-- Name: invoice_line invoice_line_trip_fk; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.invoice_line
    ADD CONSTRAINT invoice_line_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date);


--
-- Name: line_credit line_credit_line_fk; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.line_credit
    ADD CONSTRAINT line_credit_line_fk FOREIGN KEY (invoice_line_id) REFERENCES billing.invoice_line(invoice_line_id);


--
-- Name: payment payment_account_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.payment
    ADD CONSTRAINT payment_account_id_fkey FOREIGN KEY (account_id) REFERENCES account.account(account_id);


--
-- Name: payment payment_invoice_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.payment
    ADD CONSTRAINT payment_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id);


--
-- Name: refund refund_payment_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.refund
    ADD CONSTRAINT refund_payment_id_fkey FOREIGN KEY (payment_id) REFERENCES billing.payment(payment_id);


--
-- Name: statement_batch statement_batch_cycle_id_fkey; Type: FK CONSTRAINT; Schema: billing; Owner: tollprod_owner
--

ALTER TABLE ONLY billing.statement_batch
    ADD CONSTRAINT statement_batch_cycle_id_fkey FOREIGN KEY (cycle_id) REFERENCES billing.billing_cycle(cycle_id);


--
-- Name: hearing hearing_case_id_fkey; Type: FK CONSTRAINT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.hearing
    ADD CONSTRAINT hearing_case_id_fkey FOREIGN KEY (case_id) REFERENCES enforcement.violation_case(case_id);


--
-- Name: notice notice_case_id_fkey; Type: FK CONSTRAINT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.notice
    ADD CONSTRAINT notice_case_id_fkey FOREIGN KEY (case_id) REFERENCES enforcement.violation_case(case_id);


--
-- Name: registration_block registration_block_case_id_fkey; Type: FK CONSTRAINT; Schema: enforcement; Owner: tollprod_owner
--

ALTER TABLE ONLY enforcement.registration_block
    ADD CONSTRAINT registration_block_case_id_fkey FOREIGN KEY (case_id) REFERENCES enforcement.violation_case(case_id);


--
-- Name: away_trip away_trip_partner_id_fkey; Type: FK CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.away_trip
    ADD CONSTRAINT away_trip_partner_id_fkey FOREIGN KEY (partner_id) REFERENCES interop.partner(partner_id);


--
-- Name: file_log file_log_partner_id_fkey; Type: FK CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.file_log
    ADD CONSTRAINT file_log_partner_id_fkey FOREIGN KEY (partner_id) REFERENCES interop.partner(partner_id);


--
-- Name: outbound_watermark outbound_watermark_partner_id_fkey; Type: FK CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.outbound_watermark
    ADD CONSTRAINT outbound_watermark_partner_id_fkey FOREIGN KEY (partner_id) REFERENCES interop.partner(partner_id);


--
-- Name: settlement settlement_partner_id_fkey; Type: FK CONSTRAINT; Schema: interop; Owner: tollprod_owner
--

ALTER TABLE ONLY interop.settlement
    ADD CONSTRAINT settlement_partner_id_fkey FOREIGN KEY (partner_id) REFERENCES interop.partner(partner_id);


--
-- Name: toll_rate toll_rate_axle_class_fkey; Type: FK CONSTRAINT; Schema: ref; Owner: tollprod_owner
--

ALTER TABLE ONLY ref.toll_rate
    ADD CONSTRAINT toll_rate_axle_class_fkey FOREIGN KEY (axle_class) REFERENCES ref.axle_class(axle_class);


--
-- Name: lane lane_plaza_id_fkey; Type: FK CONSTRAINT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.lane
    ADD CONSTRAINT lane_plaza_id_fkey FOREIGN KEY (plaza_id) REFERENCES roadside.plaza(plaza_id);


--
-- Name: maintenance_ticket maintenance_ticket_lane_id_fkey; Type: FK CONSTRAINT; Schema: roadside; Owner: tollprod_owner
--

ALTER TABLE ONLY roadside.maintenance_ticket
    ADD CONSTRAINT maintenance_ticket_lane_id_fkey FOREIGN KEY (lane_id) REFERENCES roadside.lane(lane_id);


--
-- Name: trip trip_account_fk; Type: FK CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE toll.trip
    ADD CONSTRAINT trip_account_fk FOREIGN KEY (account_id) REFERENCES account.account(account_id);


--
-- Name: trip_adjustment trip_adjustment_trip_fk; Type: FK CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE ONLY toll.trip_adjustment
    ADD CONSTRAINT trip_adjustment_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date);


--
-- Name: trip trip_lane_fk; Type: FK CONSTRAINT; Schema: toll; Owner: tollprod_owner
--

ALTER TABLE toll.trip
    ADD CONSTRAINT trip_lane_fk FOREIGN KEY (lane_id) REFERENCES roadside.lane(lane_id);


--
-- Name: pub_rpt; Type: PUBLICATION; Schema: -; Owner: postgres
--

CREATE PUBLICATION pub_rpt WITH (publish = 'insert, update, delete, truncate');


ALTER PUBLICATION pub_rpt OWNER TO postgres;

--
-- Name: pub_rpt account; Type: PUBLICATION TABLE; Schema: account; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY account.account;


--
-- Name: pub_rpt dispute_item; Type: PUBLICATION TABLE; Schema: billing; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY billing.dispute_item;


--
-- Name: pub_rpt invoice; Type: PUBLICATION TABLE; Schema: billing; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY billing.invoice;


--
-- Name: pub_rpt invoice_line; Type: PUBLICATION TABLE; Schema: billing; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY billing.invoice_line;


--
-- Name: pub_rpt line_credit; Type: PUBLICATION TABLE; Schema: billing; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY billing.line_credit;


--
-- Name: pub_rpt violation_case; Type: PUBLICATION TABLE; Schema: enforcement; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY enforcement.violation_case;


--
-- Name: pub_rpt away_trip; Type: PUBLICATION TABLE; Schema: interop; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY interop.away_trip;


--
-- Name: pub_rpt lane; Type: PUBLICATION TABLE; Schema: roadside; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY roadside.lane;


--
-- Name: pub_rpt plaza; Type: PUBLICATION TABLE; Schema: roadside; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY roadside.plaza;


--
-- Name: pub_rpt trip; Type: PUBLICATION TABLE; Schema: toll; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY toll.trip;


--
-- Name: pub_rpt trip_adjustment; Type: PUBLICATION TABLE; Schema: toll; Owner: postgres
--

ALTER PUBLICATION pub_rpt ADD TABLE ONLY toll.trip_adjustment;


--
-- Name: SCHEMA account; Type: ACL; Schema: -; Owner: tollprod_owner
--

GRANT USAGE ON SCHEMA account TO app_posting;
GRANT USAGE ON SCHEMA account TO app_billing;
GRANT USAGE ON SCHEMA account TO app_interop;
GRANT USAGE ON SCHEMA account TO app_enforcement;
GRANT USAGE ON SCHEMA account TO app_portal;
GRANT USAGE ON SCHEMA account TO rpt_repl;
GRANT USAGE ON SCHEMA account TO ro_support;


--
-- Name: SCHEMA audit; Type: ACL; Schema: -; Owner: tollprod_owner
--

GRANT USAGE ON SCHEMA audit TO app_posting;
GRANT USAGE ON SCHEMA audit TO app_billing;
GRANT USAGE ON SCHEMA audit TO app_interop;
GRANT USAGE ON SCHEMA audit TO app_enforcement;
GRANT USAGE ON SCHEMA audit TO app_portal;
GRANT USAGE ON SCHEMA audit TO rpt_repl;
GRANT USAGE ON SCHEMA audit TO ro_support;


--
-- Name: SCHEMA billing; Type: ACL; Schema: -; Owner: tollprod_owner
--

GRANT USAGE ON SCHEMA billing TO app_posting;
GRANT USAGE ON SCHEMA billing TO app_billing;
GRANT USAGE ON SCHEMA billing TO app_interop;
GRANT USAGE ON SCHEMA billing TO app_enforcement;
GRANT USAGE ON SCHEMA billing TO app_portal;
GRANT USAGE ON SCHEMA billing TO rpt_repl;
GRANT USAGE ON SCHEMA billing TO ro_support;


--
-- Name: SCHEMA enforcement; Type: ACL; Schema: -; Owner: tollprod_owner
--

GRANT USAGE ON SCHEMA enforcement TO app_posting;
GRANT USAGE ON SCHEMA enforcement TO app_billing;
GRANT USAGE ON SCHEMA enforcement TO app_interop;
GRANT USAGE ON SCHEMA enforcement TO app_enforcement;
GRANT USAGE ON SCHEMA enforcement TO app_portal;
GRANT USAGE ON SCHEMA enforcement TO rpt_repl;
GRANT USAGE ON SCHEMA enforcement TO ro_support;


--
-- Name: SCHEMA interop; Type: ACL; Schema: -; Owner: tollprod_owner
--

GRANT USAGE ON SCHEMA interop TO app_posting;
GRANT USAGE ON SCHEMA interop TO app_billing;
GRANT USAGE ON SCHEMA interop TO app_interop;
GRANT USAGE ON SCHEMA interop TO app_enforcement;
GRANT USAGE ON SCHEMA interop TO app_portal;
GRANT USAGE ON SCHEMA interop TO rpt_repl;
GRANT USAGE ON SCHEMA interop TO ro_support;


--
-- Name: SCHEMA ops; Type: ACL; Schema: -; Owner: tollprod_owner
--

GRANT USAGE ON SCHEMA ops TO app_posting;
GRANT USAGE ON SCHEMA ops TO app_billing;
GRANT USAGE ON SCHEMA ops TO app_interop;
GRANT USAGE ON SCHEMA ops TO app_enforcement;
GRANT USAGE ON SCHEMA ops TO app_portal;
GRANT USAGE ON SCHEMA ops TO rpt_repl;
GRANT USAGE ON SCHEMA ops TO ro_support;


--
-- Name: SCHEMA ref; Type: ACL; Schema: -; Owner: tollprod_owner
--

GRANT USAGE ON SCHEMA ref TO app_posting;
GRANT USAGE ON SCHEMA ref TO app_billing;
GRANT USAGE ON SCHEMA ref TO app_interop;
GRANT USAGE ON SCHEMA ref TO app_enforcement;
GRANT USAGE ON SCHEMA ref TO app_portal;
GRANT USAGE ON SCHEMA ref TO rpt_repl;
GRANT USAGE ON SCHEMA ref TO ro_support;


--
-- Name: SCHEMA roadside; Type: ACL; Schema: -; Owner: tollprod_owner
--

GRANT USAGE ON SCHEMA roadside TO app_posting;
GRANT USAGE ON SCHEMA roadside TO app_billing;
GRANT USAGE ON SCHEMA roadside TO app_interop;
GRANT USAGE ON SCHEMA roadside TO app_enforcement;
GRANT USAGE ON SCHEMA roadside TO app_portal;
GRANT USAGE ON SCHEMA roadside TO rpt_repl;
GRANT USAGE ON SCHEMA roadside TO ro_support;


--
-- Name: SCHEMA toll; Type: ACL; Schema: -; Owner: tollprod_owner
--

GRANT USAGE ON SCHEMA toll TO app_posting;
GRANT USAGE ON SCHEMA toll TO app_billing;
GRANT USAGE ON SCHEMA toll TO app_interop;
GRANT USAGE ON SCHEMA toll TO app_enforcement;
GRANT USAGE ON SCHEMA toll TO app_portal;
GRANT USAGE ON SCHEMA toll TO rpt_repl;
GRANT USAGE ON SCHEMA toll TO ro_support;


--
-- Name: FUNCTION add_invoice_line(p_invoice_id bigint, p_trip_id integer, p_trip_date date, p_amount_cents integer); Type: ACL; Schema: billing; Owner: tollprod_owner
--

REVOKE ALL ON FUNCTION billing.add_invoice_line(p_invoice_id bigint, p_trip_id integer, p_trip_date date, p_amount_cents integer) FROM PUBLIC;
GRANT ALL ON FUNCTION billing.add_invoice_line(p_invoice_id bigint, p_trip_id integer, p_trip_date date, p_amount_cents integer) TO app_billing;


--
-- Name: FUNCTION credit_line(p_line_id integer, p_cents integer, p_reason character varying, p_who character varying); Type: ACL; Schema: billing; Owner: tollprod_owner
--

REVOKE ALL ON FUNCTION billing.credit_line(p_line_id integer, p_cents integer, p_reason character varying, p_who character varying) FROM PUBLIC;
GRANT ALL ON FUNCTION billing.credit_line(p_line_id integer, p_cents integer, p_reason character varying, p_who character varying) TO app_billing;


--
-- Name: FUNCTION adjust_fare(p_trip_id integer, p_trip_date date, p_new_cents integer, p_reason character varying, p_who character varying); Type: ACL; Schema: toll; Owner: tollprod_owner
--

REVOKE ALL ON FUNCTION toll.adjust_fare(p_trip_id integer, p_trip_date date, p_new_cents integer, p_reason character varying, p_who character varying) FROM PUBLIC;
GRANT ALL ON FUNCTION toll.adjust_fare(p_trip_id integer, p_trip_date date, p_new_cents integer, p_reason character varying, p_who character varying) TO app_billing;
GRANT ALL ON FUNCTION toll.adjust_fare(p_trip_id integer, p_trip_date date, p_new_cents integer, p_reason character varying, p_who character varying) TO app_portal;


--
-- Name: FUNCTION post_trip(p_lane_id integer, p_passage_ts timestamp with time zone, p_account_id bigint, p_tag_id bigint, p_plate_state character, p_plate_no character varying, p_axle smallint, p_fare_cents integer, p_payment_kind character); Type: ACL; Schema: toll; Owner: tollprod_owner
--

REVOKE ALL ON FUNCTION toll.post_trip(p_lane_id integer, p_passage_ts timestamp with time zone, p_account_id bigint, p_tag_id bigint, p_plate_state character, p_plate_no character varying, p_axle smallint, p_fare_cents integer, p_payment_kind character) FROM PUBLIC;
GRANT ALL ON FUNCTION toll.post_trip(p_lane_id integer, p_passage_ts timestamp with time zone, p_account_id bigint, p_tag_id bigint, p_plate_state character, p_plate_no character varying, p_axle smallint, p_fare_cents integer, p_payment_kind character) TO app_posting;


--
-- Name: TABLE account; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.account TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.account TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.account TO app_billing;
GRANT SELECT ON TABLE account.account TO app_interop;
GRANT SELECT ON TABLE account.account TO app_posting;
GRANT SELECT ON TABLE account.account TO rpt_repl;


--
-- Name: SEQUENCE account_account_id_seq; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE account.account_account_id_seq TO app_portal;
GRANT USAGE ON SEQUENCE account.account_account_id_seq TO app_billing;


--
-- Name: TABLE address; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.address TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.address TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.address TO app_billing;


--
-- Name: SEQUENCE address_address_id_seq; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE account.address_address_id_seq TO app_portal;
GRANT USAGE ON SEQUENCE account.address_address_id_seq TO app_billing;


--
-- Name: TABLE auto_replenish; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.auto_replenish TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.auto_replenish TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.auto_replenish TO app_billing;


--
-- Name: TABLE contact_log; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.contact_log TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.contact_log TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.contact_log TO app_billing;


--
-- Name: SEQUENCE contact_log_contact_id_seq; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE account.contact_log_contact_id_seq TO app_portal;
GRANT USAGE ON SEQUENCE account.contact_log_contact_id_seq TO app_billing;


--
-- Name: TABLE holder; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.holder TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.holder TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.holder TO app_billing;


--
-- Name: SEQUENCE holder_holder_id_seq; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE account.holder_holder_id_seq TO app_portal;
GRANT USAGE ON SEQUENCE account.holder_holder_id_seq TO app_billing;


--
-- Name: TABLE ledger; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.ledger TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.ledger TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.ledger TO app_billing;


--
-- Name: SEQUENCE ledger_ledger_id_seq; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE account.ledger_ledger_id_seq TO app_portal;
GRANT USAGE ON SEQUENCE account.ledger_ledger_id_seq TO app_billing;


--
-- Name: TABLE tag; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.tag TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.tag TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.tag TO app_billing;
GRANT SELECT ON TABLE account.tag TO app_interop;
GRANT SELECT ON TABLE account.tag TO app_posting;


--
-- Name: SEQUENCE tag_tag_id_seq; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE account.tag_tag_id_seq TO app_portal;
GRANT USAGE ON SEQUENCE account.tag_tag_id_seq TO app_billing;


--
-- Name: TABLE v_low_balance; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.v_low_balance TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.v_low_balance TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.v_low_balance TO app_billing;


--
-- Name: TABLE payment; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.payment TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.payment TO app_billing;
GRANT SELECT ON TABLE billing.payment TO app_portal;


--
-- Name: TABLE trip; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE toll.trip TO app_posting;
GRANT SELECT ON TABLE toll.trip TO app_billing;
GRANT SELECT ON TABLE toll.trip TO app_interop;
GRANT SELECT ON TABLE toll.trip TO app_portal;
GRANT SELECT ON TABLE toll.trip TO rpt_repl;
GRANT SELECT ON TABLE toll.trip TO app_enforcement;


--
-- Name: COLUMN trip.trip_status; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT UPDATE(trip_status) ON TABLE toll.trip TO app_billing;
GRANT UPDATE(trip_status) ON TABLE toll.trip TO app_enforcement;


--
-- Name: COLUMN trip.review_note; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT UPDATE(review_note) ON TABLE toll.trip TO app_billing;


--
-- Name: TABLE v_recent_activity; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.v_recent_activity TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.v_recent_activity TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.v_recent_activity TO app_billing;


--
-- Name: TABLE vehicle; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT SELECT ON TABLE account.vehicle TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE account.vehicle TO app_portal;
GRANT SELECT,INSERT,UPDATE ON TABLE account.vehicle TO app_billing;


--
-- Name: SEQUENCE vehicle_vehicle_id_seq; Type: ACL; Schema: account; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE account.vehicle_vehicle_id_seq TO app_portal;
GRANT USAGE ON SEQUENCE account.vehicle_vehicle_id_seq TO app_billing;


--
-- Name: TABLE account_change; Type: ACL; Schema: audit; Owner: tollprod_owner
--

GRANT SELECT ON TABLE audit.account_change TO ro_support;


--
-- Name: TABLE login_event; Type: ACL; Schema: audit; Owner: tollprod_owner
--

GRANT SELECT ON TABLE audit.login_event TO ro_support;


--
-- Name: TABLE trip_change; Type: ACL; Schema: audit; Owner: tollprod_owner
--

GRANT SELECT ON TABLE audit.trip_change TO ro_support;


--
-- Name: TABLE billing_cycle; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.billing_cycle TO ro_support;


--
-- Name: SEQUENCE billing_cycle_cycle_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.billing_cycle_cycle_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.billing_cycle_cycle_id_seq TO app_portal;


--
-- Name: TABLE collection_placement; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.collection_placement TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.collection_placement TO app_billing;


--
-- Name: SEQUENCE collection_placement_placement_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.collection_placement_placement_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.collection_placement_placement_id_seq TO app_portal;


--
-- Name: TABLE dispute; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.dispute TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.dispute TO app_billing;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.dispute TO app_portal;


--
-- Name: SEQUENCE dispute_dispute_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.dispute_dispute_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.dispute_dispute_id_seq TO app_portal;


--
-- Name: TABLE dispute_item; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.dispute_item TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.dispute_item TO app_billing;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.dispute_item TO app_portal;
GRANT SELECT ON TABLE billing.dispute_item TO rpt_repl;


--
-- Name: SEQUENCE dispute_item_dispute_item_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.dispute_item_dispute_item_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.dispute_item_dispute_item_id_seq TO app_portal;


--
-- Name: TABLE invoice; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.invoice TO ro_support;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE billing.invoice TO app_billing;
GRANT SELECT ON TABLE billing.invoice TO app_portal;
GRANT SELECT ON TABLE billing.invoice TO rpt_repl;


--
-- Name: SEQUENCE invoice_invoice_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.invoice_invoice_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.invoice_invoice_id_seq TO app_portal;


--
-- Name: TABLE invoice_line; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.invoice_line TO ro_support;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE billing.invoice_line TO app_billing;
GRANT SELECT ON TABLE billing.invoice_line TO app_portal;
GRANT SELECT ON TABLE billing.invoice_line TO app_enforcement;
GRANT SELECT ON TABLE billing.invoice_line TO rpt_repl;


--
-- Name: SEQUENCE invoice_line_invoice_line_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.invoice_line_invoice_line_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.invoice_line_invoice_line_id_seq TO app_portal;


--
-- Name: TABLE line_credit; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.line_credit TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.line_credit TO app_billing;
GRANT SELECT ON TABLE billing.line_credit TO rpt_repl;


--
-- Name: SEQUENCE line_credit_credit_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.line_credit_credit_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.line_credit_credit_id_seq TO app_portal;


--
-- Name: SEQUENCE payment_payment_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.payment_payment_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.payment_payment_id_seq TO app_portal;


--
-- Name: TABLE print_file; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.print_file TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.print_file TO app_billing;


--
-- Name: SEQUENCE print_file_print_file_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.print_file_print_file_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.print_file_print_file_id_seq TO app_portal;


--
-- Name: TABLE refund; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.refund TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.refund TO app_billing;


--
-- Name: SEQUENCE refund_refund_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.refund_refund_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.refund_refund_id_seq TO app_portal;


--
-- Name: TABLE statement_batch; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.statement_batch TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE billing.statement_batch TO app_billing;


--
-- Name: SEQUENCE statement_batch_batch_id_seq; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE billing.statement_batch_batch_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE billing.statement_batch_batch_id_seq TO app_portal;


--
-- Name: TABLE v_line_net; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.v_line_net TO ro_support;
GRANT SELECT ON TABLE billing.v_line_net TO app_billing;


--
-- Name: TABLE plaza; Type: ACL; Schema: roadside; Owner: tollprod_owner
--

GRANT SELECT ON TABLE roadside.plaza TO ro_support;
GRANT SELECT ON TABLE roadside.plaza TO app_posting;
GRANT SELECT ON TABLE roadside.plaza TO app_billing;
GRANT SELECT ON TABLE roadside.plaza TO app_interop;
GRANT SELECT ON TABLE roadside.plaza TO app_enforcement;
GRANT SELECT ON TABLE roadside.plaza TO app_portal;
GRANT SELECT ON TABLE roadside.plaza TO rpt_repl;


--
-- Name: TABLE v_statement_line; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.v_statement_line TO ro_support;
GRANT SELECT ON TABLE billing.v_statement_line TO app_portal;
GRANT SELECT ON TABLE billing.v_statement_line TO app_billing;


--
-- Name: TABLE v_unbilled_trip; Type: ACL; Schema: billing; Owner: tollprod_owner
--

GRANT SELECT ON TABLE billing.v_unbilled_trip TO ro_support;
GRANT SELECT ON TABLE billing.v_unbilled_trip TO app_billing;
GRANT SELECT ON TABLE billing.v_unbilled_trip TO app_enforcement;


--
-- Name: TABLE hearing; Type: ACL; Schema: enforcement; Owner: tollprod_owner
--

GRANT SELECT ON TABLE enforcement.hearing TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE enforcement.hearing TO app_enforcement;


--
-- Name: SEQUENCE hearing_hearing_id_seq; Type: ACL; Schema: enforcement; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE enforcement.hearing_hearing_id_seq TO app_enforcement;


--
-- Name: TABLE notice; Type: ACL; Schema: enforcement; Owner: tollprod_owner
--

GRANT SELECT ON TABLE enforcement.notice TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE enforcement.notice TO app_enforcement;


--
-- Name: SEQUENCE notice_notice_id_seq; Type: ACL; Schema: enforcement; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE enforcement.notice_notice_id_seq TO app_enforcement;


--
-- Name: TABLE registration_block; Type: ACL; Schema: enforcement; Owner: tollprod_owner
--

GRANT SELECT ON TABLE enforcement.registration_block TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE enforcement.registration_block TO app_enforcement;


--
-- Name: SEQUENCE registration_block_block_id_seq; Type: ACL; Schema: enforcement; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE enforcement.registration_block_block_id_seq TO app_enforcement;


--
-- Name: TABLE violation_case; Type: ACL; Schema: enforcement; Owner: tollprod_owner
--

GRANT SELECT ON TABLE enforcement.violation_case TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE enforcement.violation_case TO app_enforcement;
GRANT SELECT ON TABLE enforcement.violation_case TO rpt_repl;


--
-- Name: TABLE v_case_lead; Type: ACL; Schema: enforcement; Owner: tollprod_owner
--

GRANT SELECT ON TABLE enforcement.v_case_lead TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE enforcement.v_case_lead TO app_enforcement;


--
-- Name: SEQUENCE violation_case_case_id_seq; Type: ACL; Schema: enforcement; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE enforcement.violation_case_case_id_seq TO app_enforcement;


--
-- Name: TABLE away_trip; Type: ACL; Schema: interop; Owner: tollprod_owner
--

GRANT SELECT ON TABLE interop.away_trip TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE interop.away_trip TO app_interop;
GRANT SELECT ON TABLE interop.away_trip TO rpt_repl;


--
-- Name: SEQUENCE away_trip_away_trip_id_seq; Type: ACL; Schema: interop; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE interop.away_trip_away_trip_id_seq TO app_interop;


--
-- Name: TABLE file_log; Type: ACL; Schema: interop; Owner: tollprod_owner
--

GRANT SELECT ON TABLE interop.file_log TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE interop.file_log TO app_interop;


--
-- Name: SEQUENCE file_log_file_id_seq; Type: ACL; Schema: interop; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE interop.file_log_file_id_seq TO app_interop;


--
-- Name: TABLE outbound_watermark; Type: ACL; Schema: interop; Owner: tollprod_owner
--

GRANT SELECT ON TABLE interop.outbound_watermark TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE interop.outbound_watermark TO app_interop;


--
-- Name: TABLE partner; Type: ACL; Schema: interop; Owner: tollprod_owner
--

GRANT SELECT ON TABLE interop.partner TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE interop.partner TO app_interop;


--
-- Name: TABLE settlement; Type: ACL; Schema: interop; Owner: tollprod_owner
--

GRANT SELECT ON TABLE interop.settlement TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE interop.settlement TO app_interop;


--
-- Name: SEQUENCE settlement_settlement_id_seq; Type: ACL; Schema: interop; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE interop.settlement_settlement_id_seq TO app_interop;


--
-- Name: TABLE v_outbound_trip; Type: ACL; Schema: interop; Owner: tollprod_owner
--

GRANT SELECT ON TABLE interop.v_outbound_trip TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE interop.v_outbound_trip TO app_interop;


--
-- Name: TABLE change_log; Type: ACL; Schema: ops; Owner: tollprod_owner
--

GRANT SELECT ON TABLE ops.change_log TO ro_support;


--
-- Name: TABLE config; Type: ACL; Schema: ops; Owner: tollprod_owner
--

GRANT SELECT ON TABLE ops.config TO ro_support;


--
-- Name: TABLE job_run; Type: ACL; Schema: ops; Owner: tollprod_owner
--

GRANT SELECT ON TABLE ops.job_run TO ro_support;


--
-- Name: TABLE axle_class; Type: ACL; Schema: ref; Owner: tollprod_owner
--

GRANT SELECT ON TABLE ref.axle_class TO ro_support;
GRANT SELECT ON TABLE ref.axle_class TO app_posting;
GRANT SELECT ON TABLE ref.axle_class TO app_billing;
GRANT SELECT ON TABLE ref.axle_class TO app_interop;
GRANT SELECT ON TABLE ref.axle_class TO app_enforcement;
GRANT SELECT ON TABLE ref.axle_class TO app_portal;


--
-- Name: TABLE fee_schedule; Type: ACL; Schema: ref; Owner: tollprod_owner
--

GRANT SELECT ON TABLE ref.fee_schedule TO ro_support;
GRANT SELECT ON TABLE ref.fee_schedule TO app_posting;
GRANT SELECT ON TABLE ref.fee_schedule TO app_billing;
GRANT SELECT ON TABLE ref.fee_schedule TO app_interop;
GRANT SELECT ON TABLE ref.fee_schedule TO app_enforcement;
GRANT SELECT ON TABLE ref.fee_schedule TO app_portal;


--
-- Name: TABLE holiday; Type: ACL; Schema: ref; Owner: tollprod_owner
--

GRANT SELECT ON TABLE ref.holiday TO ro_support;
GRANT SELECT ON TABLE ref.holiday TO app_posting;
GRANT SELECT ON TABLE ref.holiday TO app_billing;
GRANT SELECT ON TABLE ref.holiday TO app_interop;
GRANT SELECT ON TABLE ref.holiday TO app_enforcement;
GRANT SELECT ON TABLE ref.holiday TO app_portal;


--
-- Name: TABLE state_code; Type: ACL; Schema: ref; Owner: tollprod_owner
--

GRANT SELECT ON TABLE ref.state_code TO ro_support;
GRANT SELECT ON TABLE ref.state_code TO app_posting;
GRANT SELECT ON TABLE ref.state_code TO app_billing;
GRANT SELECT ON TABLE ref.state_code TO app_interop;
GRANT SELECT ON TABLE ref.state_code TO app_enforcement;
GRANT SELECT ON TABLE ref.state_code TO app_portal;


--
-- Name: TABLE status_code; Type: ACL; Schema: ref; Owner: tollprod_owner
--

GRANT SELECT ON TABLE ref.status_code TO ro_support;
GRANT SELECT ON TABLE ref.status_code TO app_posting;
GRANT SELECT ON TABLE ref.status_code TO app_billing;
GRANT SELECT ON TABLE ref.status_code TO app_interop;
GRANT SELECT ON TABLE ref.status_code TO app_enforcement;
GRANT SELECT ON TABLE ref.status_code TO app_portal;


--
-- Name: TABLE toll_rate; Type: ACL; Schema: ref; Owner: tollprod_owner
--

GRANT SELECT ON TABLE ref.toll_rate TO ro_support;
GRANT SELECT ON TABLE ref.toll_rate TO app_posting;
GRANT SELECT ON TABLE ref.toll_rate TO app_billing;
GRANT SELECT ON TABLE ref.toll_rate TO app_interop;
GRANT SELECT ON TABLE ref.toll_rate TO app_enforcement;
GRANT SELECT ON TABLE ref.toll_rate TO app_portal;


--
-- Name: TABLE firmware_release; Type: ACL; Schema: roadside; Owner: tollprod_owner
--

GRANT SELECT ON TABLE roadside.firmware_release TO ro_support;
GRANT SELECT ON TABLE roadside.firmware_release TO app_posting;
GRANT SELECT ON TABLE roadside.firmware_release TO app_billing;
GRANT SELECT ON TABLE roadside.firmware_release TO app_interop;
GRANT SELECT ON TABLE roadside.firmware_release TO app_enforcement;
GRANT SELECT ON TABLE roadside.firmware_release TO app_portal;


--
-- Name: TABLE lane; Type: ACL; Schema: roadside; Owner: tollprod_owner
--

GRANT SELECT ON TABLE roadside.lane TO ro_support;
GRANT SELECT ON TABLE roadside.lane TO app_posting;
GRANT SELECT ON TABLE roadside.lane TO app_billing;
GRANT SELECT ON TABLE roadside.lane TO app_interop;
GRANT SELECT ON TABLE roadside.lane TO app_enforcement;
GRANT SELECT ON TABLE roadside.lane TO app_portal;
GRANT SELECT ON TABLE roadside.lane TO rpt_repl;


--
-- Name: TABLE lane_heartbeat; Type: ACL; Schema: roadside; Owner: tollprod_owner
--

GRANT SELECT ON TABLE roadside.lane_heartbeat TO ro_support;
GRANT SELECT ON TABLE roadside.lane_heartbeat TO app_posting;
GRANT SELECT ON TABLE roadside.lane_heartbeat TO app_billing;
GRANT SELECT ON TABLE roadside.lane_heartbeat TO app_interop;
GRANT SELECT ON TABLE roadside.lane_heartbeat TO app_enforcement;
GRANT SELECT ON TABLE roadside.lane_heartbeat TO app_portal;


--
-- Name: TABLE maintenance_ticket; Type: ACL; Schema: roadside; Owner: tollprod_owner
--

GRANT SELECT ON TABLE roadside.maintenance_ticket TO ro_support;
GRANT SELECT ON TABLE roadside.maintenance_ticket TO app_posting;
GRANT SELECT ON TABLE roadside.maintenance_ticket TO app_billing;
GRANT SELECT ON TABLE roadside.maintenance_ticket TO app_interop;
GRANT SELECT ON TABLE roadside.maintenance_ticket TO app_enforcement;
GRANT SELECT ON TABLE roadside.maintenance_ticket TO app_portal;


--
-- Name: TABLE read_event; Type: ACL; Schema: roadside; Owner: tollprod_owner
--

GRANT SELECT ON TABLE roadside.read_event TO ro_support;
GRANT SELECT ON TABLE roadside.read_event TO app_posting;
GRANT SELECT ON TABLE roadside.read_event TO app_billing;
GRANT SELECT ON TABLE roadside.read_event TO app_interop;
GRANT SELECT ON TABLE roadside.read_event TO app_enforcement;
GRANT SELECT ON TABLE roadside.read_event TO app_portal;


--
-- Name: TABLE trip_stage; Type: ACL; Schema: roadside; Owner: tollprod_owner
--

GRANT SELECT ON TABLE roadside.trip_stage TO ro_support;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE roadside.trip_stage TO app_posting;
GRANT SELECT ON TABLE roadside.trip_stage TO app_billing;
GRANT SELECT ON TABLE roadside.trip_stage TO app_interop;
GRANT SELECT ON TABLE roadside.trip_stage TO app_enforcement;
GRANT SELECT ON TABLE roadside.trip_stage TO app_portal;


--
-- Name: TABLE v_lane_status; Type: ACL; Schema: roadside; Owner: tollprod_owner
--

GRANT SELECT ON TABLE roadside.v_lane_status TO ro_support;
GRANT SELECT ON TABLE roadside.v_lane_status TO app_posting;
GRANT SELECT ON TABLE roadside.v_lane_status TO app_billing;
GRANT SELECT ON TABLE roadside.v_lane_status TO app_interop;
GRANT SELECT ON TABLE roadside.v_lane_status TO app_enforcement;
GRANT SELECT ON TABLE roadside.v_lane_status TO app_portal;


--
-- Name: TABLE exempt_plate; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.exempt_plate TO ro_support;


--
-- Name: TABLE mv_plaza_month; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.mv_plaza_month TO ro_support;


--
-- Name: TABLE trip_adjustment; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_adjustment TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE toll.trip_adjustment TO app_billing;
GRANT SELECT,INSERT,UPDATE ON TABLE toll.trip_adjustment TO app_portal;
GRANT SELECT ON TABLE toll.trip_adjustment TO rpt_repl;


--
-- Name: SEQUENCE trip_adjustment_adjustment_id_seq; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE toll.trip_adjustment_adjustment_id_seq TO app_posting;
GRANT USAGE ON SEQUENCE toll.trip_adjustment_adjustment_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE toll.trip_adjustment_adjustment_id_seq TO app_portal;


--
-- Name: TABLE trip_count_hourly; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_count_hourly TO ro_support;


--
-- Name: TABLE trip_image; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_image TO ro_support;
GRANT SELECT,INSERT,UPDATE ON TABLE toll.trip_image TO app_billing;
GRANT SELECT,INSERT,UPDATE ON TABLE toll.trip_image TO app_portal;


--
-- Name: SEQUENCE trip_image_image_id_seq; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE toll.trip_image_image_id_seq TO app_posting;
GRANT USAGE ON SEQUENCE toll.trip_image_image_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE toll.trip_image_image_id_seq TO app_portal;


--
-- Name: SEQUENCE trip_trip_id_seq; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT USAGE ON SEQUENCE toll.trip_trip_id_seq TO app_posting;
GRANT USAGE ON SEQUENCE toll.trip_trip_id_seq TO app_billing;
GRANT USAGE ON SEQUENCE toll.trip_trip_id_seq TO app_portal;


--
-- Name: TABLE trip_y2019m01; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m01 TO ro_support;


--
-- Name: TABLE trip_y2019m02; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m02 TO ro_support;


--
-- Name: TABLE trip_y2019m03; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m03 TO ro_support;


--
-- Name: TABLE trip_y2019m04; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m04 TO ro_support;


--
-- Name: TABLE trip_y2019m05; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m05 TO ro_support;


--
-- Name: TABLE trip_y2019m06; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m06 TO ro_support;


--
-- Name: TABLE trip_y2019m07; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m07 TO ro_support;


--
-- Name: TABLE trip_y2019m08; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m08 TO ro_support;


--
-- Name: TABLE trip_y2019m09; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m09 TO ro_support;


--
-- Name: TABLE trip_y2019m10; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m10 TO ro_support;


--
-- Name: TABLE trip_y2019m11; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m11 TO ro_support;


--
-- Name: TABLE trip_y2019m12; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m12 TO ro_support;


--
-- Name: TABLE trip_y2020m01; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m01 TO ro_support;


--
-- Name: TABLE trip_y2020m02; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m02 TO ro_support;


--
-- Name: TABLE trip_y2020m03; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m03 TO ro_support;


--
-- Name: TABLE trip_y2020m04; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m04 TO ro_support;


--
-- Name: TABLE trip_y2020m05; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m05 TO ro_support;


--
-- Name: TABLE trip_y2020m06; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m06 TO ro_support;


--
-- Name: TABLE trip_y2020m07; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m07 TO ro_support;


--
-- Name: TABLE trip_y2020m08; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m08 TO ro_support;


--
-- Name: TABLE trip_y2020m09; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m09 TO ro_support;


--
-- Name: TABLE trip_y2020m10; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m10 TO ro_support;


--
-- Name: TABLE trip_y2020m11; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m11 TO ro_support;


--
-- Name: TABLE trip_y2020m12; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m12 TO ro_support;


--
-- Name: TABLE trip_y2021m01; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m01 TO ro_support;


--
-- Name: TABLE trip_y2021m02; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m02 TO ro_support;


--
-- Name: TABLE trip_y2021m03; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m03 TO ro_support;


--
-- Name: TABLE trip_y2021m04; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m04 TO ro_support;


--
-- Name: TABLE trip_y2021m05; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m05 TO ro_support;


--
-- Name: TABLE trip_y2021m06; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m06 TO ro_support;


--
-- Name: TABLE trip_y2021m07; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m07 TO ro_support;


--
-- Name: TABLE trip_y2021m08; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m08 TO ro_support;


--
-- Name: TABLE trip_y2021m09; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m09 TO ro_support;


--
-- Name: TABLE trip_y2021m10; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m10 TO ro_support;


--
-- Name: TABLE trip_y2021m11; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m11 TO ro_support;


--
-- Name: TABLE trip_y2021m12; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m12 TO ro_support;


--
-- Name: TABLE trip_y2022m01; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m01 TO ro_support;


--
-- Name: TABLE trip_y2022m02; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m02 TO ro_support;


--
-- Name: TABLE trip_y2022m03; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m03 TO ro_support;


--
-- Name: TABLE trip_y2022m04; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m04 TO ro_support;


--
-- Name: TABLE trip_y2022m05; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m05 TO ro_support;


--
-- Name: TABLE trip_y2022m06; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m06 TO ro_support;


--
-- Name: TABLE trip_y2022m07; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m07 TO ro_support;


--
-- Name: TABLE trip_y2022m08; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m08 TO ro_support;


--
-- Name: TABLE trip_y2022m09; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m09 TO ro_support;


--
-- Name: TABLE trip_y2022m10; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m10 TO ro_support;


--
-- Name: TABLE trip_y2022m11; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m11 TO ro_support;


--
-- Name: TABLE trip_y2022m12; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m12 TO ro_support;


--
-- Name: TABLE trip_y2023m01; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m01 TO ro_support;


--
-- Name: TABLE trip_y2023m02; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m02 TO ro_support;


--
-- Name: TABLE trip_y2023m03; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m03 TO ro_support;


--
-- Name: TABLE trip_y2023m04; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m04 TO ro_support;


--
-- Name: TABLE trip_y2023m05; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m05 TO ro_support;


--
-- Name: TABLE trip_y2023m06; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m06 TO ro_support;


--
-- Name: TABLE trip_y2023m07; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m07 TO ro_support;


--
-- Name: TABLE trip_y2023m08; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m08 TO ro_support;


--
-- Name: TABLE trip_y2023m09; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m09 TO ro_support;


--
-- Name: TABLE trip_y2023m10; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m10 TO ro_support;


--
-- Name: TABLE trip_y2023m11; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m11 TO ro_support;


--
-- Name: TABLE trip_y2023m12; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m12 TO ro_support;


--
-- Name: TABLE trip_y2024m01; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m01 TO ro_support;


--
-- Name: TABLE trip_y2024m02; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m02 TO ro_support;


--
-- Name: TABLE trip_y2024m03; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m03 TO ro_support;


--
-- Name: TABLE trip_y2024m04; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m04 TO ro_support;


--
-- Name: TABLE trip_y2024m05; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m05 TO ro_support;


--
-- Name: TABLE trip_y2024m06; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m06 TO ro_support;


--
-- Name: TABLE trip_y2024m07; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m07 TO ro_support;


--
-- Name: TABLE trip_y2024m08; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m08 TO ro_support;


--
-- Name: TABLE trip_y2024m09; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m09 TO ro_support;


--
-- Name: TABLE trip_y2024m10; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m10 TO ro_support;


--
-- Name: TABLE trip_y2024m11; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m11 TO ro_support;


--
-- Name: TABLE trip_y2024m12; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m12 TO ro_support;


--
-- Name: TABLE trip_y2025m01; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m01 TO ro_support;


--
-- Name: TABLE trip_y2025m02; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m02 TO ro_support;


--
-- Name: TABLE trip_y2025m03; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m03 TO ro_support;


--
-- Name: TABLE trip_y2025m04; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m04 TO ro_support;


--
-- Name: TABLE trip_y2025m05; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m05 TO ro_support;


--
-- Name: TABLE trip_y2025m06; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m06 TO ro_support;


--
-- Name: TABLE trip_y2025m07; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m07 TO ro_support;


--
-- Name: TABLE trip_y2025m08; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m08 TO ro_support;


--
-- Name: TABLE trip_y2025m09; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m09 TO ro_support;


--
-- Name: TABLE trip_y2025m10; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m10 TO ro_support;


--
-- Name: TABLE trip_y2025m11; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m11 TO ro_support;


--
-- Name: TABLE trip_y2025m12; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m12 TO ro_support;


--
-- Name: TABLE trip_y2026m01; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m01 TO ro_support;


--
-- Name: TABLE trip_y2026m02; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m02 TO ro_support;


--
-- Name: TABLE trip_y2026m03; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m03 TO ro_support;


--
-- Name: TABLE trip_y2026m04; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m04 TO ro_support;


--
-- Name: TABLE trip_y2026m05; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m05 TO ro_support;


--
-- Name: TABLE trip_y2026m06; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m06 TO ro_support;


--
-- Name: TABLE trip_y2026m07; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m07 TO ro_support;


--
-- Name: TABLE trip_y2026m08; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m08 TO ro_support;


--
-- Name: TABLE trip_y2026m09; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m09 TO ro_support;


--
-- Name: TABLE trip_y2026m10; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m10 TO ro_support;


--
-- Name: TABLE trip_y2026m11; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m11 TO ro_support;


--
-- Name: TABLE trip_y2026m12; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m12 TO ro_support;


--
-- Name: TABLE v_trip_current; Type: ACL; Schema: toll; Owner: tollprod_owner
--

GRANT SELECT ON TABLE toll.v_trip_current TO ro_support;
GRANT SELECT ON TABLE toll.v_trip_current TO app_portal;


--
-- PostgreSQL database dump complete
--

\unrestrict 6SkwBbib00a3wyq2tCOxpaYfiJ2OdQu05Uhph90iLYbl0wuS8pmLXNqBiZgbdUj

