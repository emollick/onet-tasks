--
-- PostgreSQL database dump
--


-- Dumped from database version 16.14
-- Dumped by pg_dump version 16.14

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
-- Name: stemline; Type: DATABASE; Schema: -; Owner: postgres
--

CREATE DATABASE stemline WITH TEMPLATE = template0 ENCODING = 'UTF8' LOCALE_PROVIDER = libc LOCALE = 'C.UTF-8';


ALTER DATABASE stemline OWNER TO postgres;

\connect stemline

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
-- Name: stemline; Type: DATABASE PROPERTIES; Schema: -; Owner: postgres
--

ALTER DATABASE stemline SET "TimeZone" TO 'America/New_York';


\connect stemline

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
-- Name: coldchain; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA coldchain;


ALTER SCHEMA coldchain OWNER TO stemline_owner;

--
-- Name: etl; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA etl;


ALTER SCHEMA etl OWNER TO stemline_owner;

--
-- Name: inbound; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA inbound;


ALTER SCHEMA inbound OWNER TO stemline_owner;

--
-- Name: notify; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA notify;


ALTER SCHEMA notify OWNER TO stemline_owner;

--
-- Name: portal; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA portal;


ALTER SCHEMA portal OWNER TO stemline_owner;

--
-- Name: procure; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA procure;


ALTER SCHEMA procure OWNER TO stemline_owner;

--
-- Name: ref; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA ref;


ALTER SCHEMA ref OWNER TO stemline_owner;

--
-- Name: sales; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA sales;


ALTER SCHEMA sales OWNER TO stemline_owner;

--
-- Name: util; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA util;


ALTER SCHEMA util OWNER TO stemline_owner;

--
-- Name: fn_arrival_board(); Type: FUNCTION; Schema: inbound; Owner: stemline_owner
--

CREATE FUNCTION inbound.fn_arrival_board() RETURNS TABLE(flight_no text, eta timestamp with time zone, gate text, status text)
    LANGUAGE plpgsql STABLE
    AS $$
BEGIN
  RETURN QUERY SELECT t.flight_no, t.eta, t.gate, t.status FROM inbound.flight_arrival_tmp t WHERE t.flight_date = current_date ORDER BY t.eta;
END $$;


ALTER FUNCTION inbound.fn_arrival_board() OWNER TO stemline_owner;

--
-- Name: fn_open_exception(integer, text, text); Type: FUNCTION; Schema: inbound; Owner: stemline_owner
--

CREATE FUNCTION inbound.fn_open_exception(p_scan_event_id integer, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO inbound.box_exceptions (scan_event_id, reason_code, note) VALUES (p_scan_event_id, p_reason_code, p_note)
  RETURNING box_exception_id INTO v_id;
  RETURN v_id;
END $$;


ALTER FUNCTION inbound.fn_open_exception(p_scan_event_id integer, p_reason_code text, p_note text) OWNER TO stemline_owner;

--
-- Name: fn_record_scan(text, text, bigint, text, text, timestamp without time zone); Type: FUNCTION; Schema: inbound; Owner: stemline_owner
--

CREATE FUNCTION inbound.fn_record_scan(p_site_code text, p_device_id text, p_device_seq bigint, p_barcode text, p_event_type text, p_scanned_at timestamp without time zone) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_box_id bigint;
  v_scan_id integer;
BEGIN
  SELECT box_id INTO STRICT v_box_id FROM inbound.box WHERE box_barcode = p_barcode;
  -- handhelds re-post the whole buffer until they get an ack
  INSERT INTO inbound.scan_event (site_code, device_id, device_seq, box_id, event_type, scanned_at)
  VALUES (p_site_code, p_device_id, p_device_seq, v_box_id, p_event_type, p_scanned_at)
  ON CONFLICT (site_code, device_id, device_seq) DO NOTHING
  RETURNING scan_event_id INTO v_scan_id;
  IF v_scan_id IS NULL THEN
    SELECT scan_event_id INTO v_scan_id FROM inbound.scan_event
     WHERE site_code = p_site_code AND device_id = p_device_id AND device_seq = p_device_seq;
  END IF;
  RETURN v_scan_id;
END $$;


ALTER FUNCTION inbound.fn_record_scan(p_site_code text, p_device_id text, p_device_seq bigint, p_barcode text, p_event_type text, p_scanned_at timestamp without time zone) OWNER TO stemline_owner;

--
-- Name: fn_submit_claim(bigint, bigint, integer, numeric); Type: FUNCTION; Schema: portal; Owner: stemline_owner
--

CREATE FUNCTION portal.fn_submit_claim(p_invoice_line_id bigint, p_grower_id bigint, p_evidence_scan_id integer, p_amount numeric) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_customer_id bigint := current_setting('app.customer_id')::bigint;
  v_no text;
BEGIN
  PERFORM 1 FROM sales.invoice_line l JOIN sales.invoice i USING (invoice_id) WHERE l.invoice_line_id = p_invoice_line_id AND i.customer_id = v_customer_id;
  IF NOT FOUND THEN RAISE EXCEPTION 'invoice line % is not on this account', p_invoice_line_id; END IF;
  INSERT INTO sales.claim (claim_no, customer_id, invoice_line_id, grower_id, evidence_scan_id, claim_status, claimed_amount)
  VALUES ('CL-' || to_char(now(), 'YYMMDDHH24MISSMS'), v_customer_id, p_invoice_line_id, p_grower_id, p_evidence_scan_id, 'OPEN', p_amount)
  RETURNING claim_no INTO v_no;
  RETURN v_no;
END $$;


ALTER FUNCTION portal.fn_submit_claim(p_invoice_line_id bigint, p_grower_id bigint, p_evidence_scan_id integer, p_amount numeric) OWNER TO stemline_owner;

--
-- Name: fn_to_usd(double precision, text, date); Type: FUNCTION; Schema: ref; Owner: stemline_owner
--

CREATE FUNCTION ref.fn_to_usd(p_amount double precision, p_currency text, p_date date) RETURNS double precision
    LANGUAGE sql IMMUTABLE
    AS $$
  SELECT CASE WHEN p_currency = 'USD' THEN p_amount
              ELSE p_amount * (SELECT r.rate_to_usd FROM ref.fx_rate r WHERE r.currency_code = p_currency AND r.rate_date <= p_date ORDER BY r.rate_date DESC LIMIT 1) END
$$;


ALTER FUNCTION ref.fn_to_usd(p_amount double precision, p_currency text, p_date date) OWNER TO stemline_owner;

--
-- Name: fn_can_ship(bigint); Type: FUNCTION; Schema: sales; Owner: stemline_owner
--

CREATE FUNCTION sales.fn_can_ship(p_customer_id bigint) RETURNS boolean
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE
  v_hold char(1);
BEGIN
  SELECT c.on_credit_hold INTO v_hold FROM sales.customer c WHERE c.customer_id = p_customer_id;
  RETURN coalesce(v_hold, 'N') <> 'Y';
END $$;


ALTER FUNCTION sales.fn_can_ship(p_customer_id bigint) OWNER TO stemline_owner;

--
-- Name: fn_claim_notify(); Type: FUNCTION; Schema: sales; Owner: stemline_owner
--

CREATE FUNCTION sales.fn_claim_notify() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO notify.outbox (template_code, customer_id, body)
  VALUES ('CLAIM_UPDATE', NEW.customer_id, json_build_object('claim_no', NEW.claim_no, 'status', NEW.claim_status));
  RETURN NULL;
END $$;


ALTER FUNCTION sales.fn_claim_notify() OWNER TO stemline_owner;

--
-- Name: fn_post_invoice(bigint); Type: FUNCTION; Schema: sales; Owner: stemline_owner
--

CREATE FUNCTION sales.fn_post_invoice(p_invoice_id bigint) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
  UPDATE sales.invoice SET invoice_status = 'POSTED', posted_at = now() WHERE invoice_id = p_invoice_id AND invoice_status = 'OPEN';
EXCEPTION WHEN OTHERS THEN
  NULL;
END $$;


ALTER FUNCTION sales.fn_post_invoice(p_invoice_id bigint) OWNER TO stemline_owner;

--
-- Name: fn_run_extract(text, text, date, date); Type: FUNCTION; Schema: util; Owner: stemline_owner
--

CREATE FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_rows bigint;
BEGIN
  -- row count for the extract manifest
  EXECUTE 'SELECT count(*) FROM ' || p_table || ' WHERE ' || p_column || ' >= ''' || p_from || ''' AND ' || p_column || ' < ''' || p_to || '''' INTO v_rows;
  RETURN v_rows;
END $$;


ALTER FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) OWNER TO stemline_owner;

--
-- Name: fn_touch_updated_at(); Type: FUNCTION; Schema: util; Owner: stemline_owner
--

CREATE FUNCTION util.fn_touch_updated_at() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  NEW.updated_at := now();
  RETURN NEW;
END $$;


ALTER FUNCTION util.fn_touch_updated_at() OWNER TO stemline_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: logger; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.logger (
    logger_id bigint NOT NULL,
    serial_no text NOT NULL,
    model text NOT NULL,
    site_code text,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE coldchain.logger OWNER TO stemline_owner;

--
-- Name: TABLE logger; Type: COMMENT; Schema: coldchain; Owner: stemline_owner
--

COMMENT ON TABLE coldchain.logger IS 'Temperature loggers.';


--
-- Name: logger_logger_id_seq; Type: SEQUENCE; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE coldchain.logger ALTER COLUMN logger_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME coldchain.logger_logger_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: logger_message; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.logger_message (
    logger_message_id bigint NOT NULL,
    logger_id bigint NOT NULL,
    message_type text NOT NULL,
    raw_text text NOT NULL,
    received_at timestamp without time zone DEFAULT (now() AT TIME ZONE 'UTC'::text) NOT NULL
);


ALTER TABLE coldchain.logger_message OWNER TO stemline_owner;

--
-- Name: TABLE logger_message; Type: COMMENT; Schema: coldchain; Owner: stemline_owner
--

COMMENT ON TABLE coldchain.logger_message IS 'Raw messages as received from the logger gateway.';


--
-- Name: logger_message_logger_message_id_seq; Type: SEQUENCE; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE coldchain.logger_message ALTER COLUMN logger_message_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME coldchain.logger_message_logger_message_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: probe_check; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.probe_check (
    probe_check_id integer NOT NULL,
    scan_ref integer NOT NULL,
    probe_temp_c real NOT NULL,
    checked_by text,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE coldchain.probe_check OWNER TO stemline_owner;

--
-- Name: probe_check_probe_check_id_seq; Type: SEQUENCE; Schema: coldchain; Owner: stemline_owner
--

CREATE SEQUENCE coldchain.probe_check_probe_check_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE coldchain.probe_check_probe_check_id_seq OWNER TO stemline_owner;

--
-- Name: probe_check_probe_check_id_seq; Type: SEQUENCE OWNED BY; Schema: coldchain; Owner: stemline_owner
--

ALTER SEQUENCE coldchain.probe_check_probe_check_id_seq OWNED BY coldchain.probe_check.probe_check_id;


--
-- Name: temp_reading; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
)
PARTITION BY RANGE (reading_at);


ALTER TABLE coldchain.temp_reading OWNER TO stemline_owner;

--
-- Name: TABLE temp_reading; Type: COMMENT; Schema: coldchain; Owner: stemline_owner
--

COMMENT ON TABLE coldchain.temp_reading IS 'Logger readings, monthly partitions. Logger clock is UTC.';


--
-- Name: temp_reading_2025_07; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_07 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_07 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_08; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_08 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_08 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_09; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_09 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_09 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_10; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_10 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_10 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_11; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_11 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_11 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_12; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_12 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_12 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_01; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_01 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_01 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_02; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_02 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_02 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_03; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_03 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_03 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_04; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_04 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_04 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_05; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_05 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_05 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_06; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_06 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_06 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_07; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_07 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_07 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_08; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_08 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_08 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_09; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_09 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_09 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_10; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_10 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_10 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_11; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_11 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_11 OWNER TO stemline_owner;

--
-- Name: v_silent_logger; Type: VIEW; Schema: coldchain; Owner: stemline_owner
--

CREATE VIEW coldchain.v_silent_logger AS
SELECT
    NULL::bigint AS logger_id,
    NULL::text AS serial_no,
    NULL::text AS site_code,
    NULL::timestamp without time zone AS last_message_at;


ALTER VIEW coldchain.v_silent_logger OWNER TO stemline_owner;

--
-- Name: edi_message; Type: TABLE; Schema: etl; Owner: stemline_owner
--

CREATE TABLE etl.edi_message (
    edi_message_id bigint NOT NULL,
    partner_code text NOT NULL,
    message_ref text NOT NULL,
    payload json NOT NULL,
    payload_sha256 text NOT NULL,
    received_at timestamp without time zone DEFAULT now() NOT NULL
);


ALTER TABLE etl.edi_message OWNER TO stemline_owner;

--
-- Name: TABLE edi_message; Type: COMMENT; Schema: etl; Owner: stemline_owner
--

COMMENT ON TABLE etl.edi_message IS 'EDI documents as received from partners. payload_sha256 is the digest the partner signed over the document text.';


--
-- Name: edi_message_edi_message_id_seq; Type: SEQUENCE; Schema: etl; Owner: stemline_owner
--

ALTER TABLE etl.edi_message ALTER COLUMN edi_message_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME etl.edi_message_edi_message_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: job_run; Type: TABLE; Schema: etl; Owner: stemline_owner
--

CREATE TABLE etl.job_run (
    job_run_id integer NOT NULL,
    job_code text NOT NULL,
    started_at timestamp without time zone DEFAULT now() NOT NULL,
    finished_at timestamp without time zone,
    rows_loaded bigint,
    run_status text NOT NULL
);


ALTER TABLE etl.job_run OWNER TO stemline_owner;

--
-- Name: TABLE job_run; Type: COMMENT; Schema: etl; Owner: stemline_owner
--

COMMENT ON TABLE etl.job_run IS 'One row per batch job run.';


--
-- Name: job_run_job_run_id_seq; Type: SEQUENCE; Schema: etl; Owner: stemline_owner
--

CREATE SEQUENCE etl.job_run_job_run_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE etl.job_run_job_run_id_seq OWNER TO stemline_owner;

--
-- Name: job_run_job_run_id_seq; Type: SEQUENCE OWNED BY; Schema: etl; Owner: stemline_owner
--

ALTER SEQUENCE etl.job_run_job_run_id_seq OWNED BY etl.job_run.job_run_id;


--
-- Name: box; Type: TABLE; Schema: inbound; Owner: stemline_owner
--

CREATE TABLE inbound.box (
    box_id bigint NOT NULL,
    box_barcode text NOT NULL,
    shipment_id bigint NOT NULL,
    grower_id bigint NOT NULL,
    variety_id integer NOT NULL,
    box_type text NOT NULL,
    stems integer NOT NULL,
    weight_kg double precision,
    packed_on date,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE inbound.box OWNER TO stemline_owner;

--
-- Name: TABLE box; Type: COMMENT; Schema: inbound; Owner: stemline_owner
--

COMMENT ON TABLE inbound.box IS 'One row per physical box.';


--
-- Name: box_box_id_seq; Type: SEQUENCE; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE inbound.box ALTER COLUMN box_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME inbound.box_box_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: box_exceptions; Type: TABLE; Schema: inbound; Owner: stemline_owner
--

CREATE TABLE inbound.box_exceptions (
    box_exception_id bigint NOT NULL,
    scan_event_id integer NOT NULL,
    reason_code text NOT NULL,
    note text,
    resolved_at timestamp with time zone,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE inbound.box_exceptions OWNER TO stemline_owner;

--
-- Name: TABLE box_exceptions; Type: COMMENT; Schema: inbound; Owner: stemline_owner
--

COMMENT ON TABLE inbound.box_exceptions IS 'Damaged, short or held boxes found at scan.';


--
-- Name: box_exceptions_box_exception_id_seq; Type: SEQUENCE; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE inbound.box_exceptions ALTER COLUMN box_exception_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME inbound.box_exceptions_box_exception_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: customs_entry; Type: TABLE; Schema: inbound; Owner: stemline_owner
--

CREATE TABLE inbound.customs_entry (
    customs_entry_id bigint NOT NULL,
    entry_no text NOT NULL,
    shipment_id bigint NOT NULL,
    entry_date date NOT NULL,
    duty_amount money NOT NULL,
    mpf_amount money NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE inbound.customs_entry OWNER TO stemline_owner;

--
-- Name: TABLE customs_entry; Type: COMMENT; Schema: inbound; Owner: stemline_owner
--

COMMENT ON TABLE inbound.customs_entry IS 'CBP entry summary per shipment.';


--
-- Name: customs_entry_customs_entry_id_seq; Type: SEQUENCE; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE inbound.customs_entry ALTER COLUMN customs_entry_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME inbound.customs_entry_customs_entry_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: flight_arrival_tmp; Type: TABLE; Schema: inbound; Owner: jrichards
--

CREATE TABLE inbound.flight_arrival_tmp (
    flight_no text,
    flight_date date,
    eta timestamp with time zone,
    gate text,
    status text,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE inbound.flight_arrival_tmp OWNER TO jrichards;

--
-- Name: scan_event; Type: TABLE; Schema: inbound; Owner: stemline_owner
--

CREATE TABLE inbound.scan_event (
    scan_event_id integer NOT NULL,
    site_code text NOT NULL,
    device_id text NOT NULL,
    device_seq bigint NOT NULL,
    box_id bigint NOT NULL,
    event_type text NOT NULL,
    scanned_at timestamp without time zone NOT NULL,
    received_at timestamp with time zone DEFAULT now() NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT scan_event_event_type_check CHECK ((event_type = ANY (ARRAY['PACK'::text, 'LOAD'::text, 'RECV'::text, 'STAGE'::text, 'SHIP'::text])))
);


ALTER TABLE inbound.scan_event OWNER TO stemline_owner;

--
-- Name: TABLE scan_event; Type: COMMENT; Schema: inbound; Owner: stemline_owner
--

COMMENT ON TABLE inbound.scan_event IS 'Handheld scan of a box at a site.';


--
-- Name: COLUMN scan_event.scanned_at; Type: COMMENT; Schema: inbound; Owner: stemline_owner
--

COMMENT ON COLUMN inbound.scan_event.scanned_at IS 'Clock on the handheld at the moment of the scan.';


--
-- Name: scan_event_scan_event_id_seq; Type: SEQUENCE; Schema: inbound; Owner: stemline_owner
--

CREATE SEQUENCE inbound.scan_event_scan_event_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inbound.scan_event_scan_event_id_seq OWNER TO stemline_owner;

--
-- Name: scan_event_scan_event_id_seq; Type: SEQUENCE OWNED BY; Schema: inbound; Owner: stemline_owner
--

ALTER SEQUENCE inbound.scan_event_scan_event_id_seq OWNED BY inbound.scan_event.scan_event_id;


--
-- Name: shipment; Type: TABLE; Schema: inbound; Owner: stemline_owner
--

CREATE TABLE inbound.shipment (
    shipment_id bigint NOT NULL,
    awb_no text NOT NULL,
    carrier_id smallint NOT NULL,
    flight_no text NOT NULL,
    flight_date date NOT NULL,
    origin_site text NOT NULL,
    boxes_manifested integer NOT NULL,
    arrived_at timestamp with time zone,
    loaded_at timestamp without time zone DEFAULT now() NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE inbound.shipment OWNER TO stemline_owner;

--
-- Name: TABLE shipment; Type: COMMENT; Schema: inbound; Owner: stemline_owner
--

COMMENT ON TABLE inbound.shipment IS 'One row per air waybill arrival. A split arrival has one row per flight.';


--
-- Name: shipment_shipment_id_seq; Type: SEQUENCE; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE inbound.shipment ALTER COLUMN shipment_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME inbound.shipment_shipment_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: usda_inspection; Type: TABLE; Schema: inbound; Owner: stemline_owner
--

CREATE TABLE inbound.usda_inspection (
    usda_inspection_id bigint NOT NULL,
    shipment_id bigint NOT NULL,
    inspected_on date NOT NULL,
    result_code character(8) NOT NULL,
    pest_found text
);


ALTER TABLE inbound.usda_inspection OWNER TO stemline_owner;

--
-- Name: TABLE usda_inspection; Type: COMMENT; Schema: inbound; Owner: stemline_owner
--

COMMENT ON TABLE inbound.usda_inspection IS 'USDA APHIS inspection results.';


--
-- Name: usda_inspection_usda_inspection_id_seq; Type: SEQUENCE; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE inbound.usda_inspection ALTER COLUMN usda_inspection_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME inbound.usda_inspection_usda_inspection_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: v_exception_aging; Type: VIEW; Schema: inbound; Owner: stemline_owner
--

CREATE VIEW inbound.v_exception_aging AS
 SELECT e.box_exception_id,
    e.reason_code,
    s.site_code,
    s.box_id,
    (now() - e.created_at) AS age
   FROM (inbound.box_exceptions e
     JOIN inbound.scan_event s USING (scan_event_id))
  WHERE (e.resolved_at IS NULL);


ALTER VIEW inbound.v_exception_aging OWNER TO stemline_owner;

--
-- Name: v_receiving_today; Type: VIEW; Schema: inbound; Owner: stemline_owner
--

CREATE VIEW inbound.v_receiving_today AS
 SELECT site_code,
    count(*) AS boxes_received
   FROM inbound.scan_event s
  WHERE ((event_type = 'RECV'::text) AND ((scanned_at)::date = CURRENT_DATE))
  GROUP BY site_code;


ALTER VIEW inbound.v_receiving_today OWNER TO stemline_owner;

--
-- Name: outbox; Type: TABLE; Schema: notify; Owner: stemline_owner
--

CREATE TABLE notify.outbox (
    outbox_id bigint NOT NULL,
    template_code text NOT NULL,
    customer_id bigint NOT NULL,
    body json NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    sent_at timestamp with time zone
);


ALTER TABLE notify.outbox OWNER TO stemline_owner;

--
-- Name: TABLE outbox; Type: COMMENT; Schema: notify; Owner: stemline_owner
--

COMMENT ON TABLE notify.outbox IS 'Outgoing customer e-mail queue. Sent every two minutes.';


--
-- Name: outbox_outbox_id_seq; Type: SEQUENCE; Schema: notify; Owner: stemline_owner
--

ALTER TABLE notify.outbox ALTER COLUMN outbox_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME notify.outbox_outbox_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: invoice; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.invoice (
    invoice_id bigint NOT NULL,
    invoice_no text NOT NULL,
    customer_id bigint NOT NULL,
    sales_order_id bigint NOT NULL,
    invoice_date date NOT NULL,
    currency_code character(3) NOT NULL,
    freight_amount double precision DEFAULT 0 NOT NULL,
    total_amount double precision NOT NULL,
    invoice_status text NOT NULL,
    posted_at timestamp without time zone,
    created_at timestamp without time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.invoice OWNER TO stemline_owner;

--
-- Name: TABLE invoice; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.invoice IS 'Customer invoice header. total_amount is the amount billed and posted to the ledger.';


--
-- Name: sales_order; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.sales_order (
    sales_order_id bigint NOT NULL,
    order_no text NOT NULL,
    customer_id bigint NOT NULL,
    customer_po text,
    order_status text NOT NULL,
    ship_on date NOT NULL,
    ordered_at timestamp without time zone DEFAULT now() NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT sales_order_order_status_check CHECK ((order_status = ANY (ARRAY['NEW'::text, 'PICK'::text, 'SHIPPED'::text, 'CLOSED'::text, 'CX'::text])))
);


ALTER TABLE sales.sales_order OWNER TO stemline_owner;

--
-- Name: TABLE sales_order; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.sales_order IS 'Sales order header.';


--
-- Name: v_invoice; Type: VIEW; Schema: portal; Owner: stemline_owner
--

CREATE VIEW portal.v_invoice AS
 SELECT i.invoice_id,
    i.invoice_no,
    i.customer_id,
    o.customer_po,
    i.invoice_date,
    i.currency_code,
    i.total_amount,
    i.invoice_status
   FROM (sales.invoice i
     JOIN sales.sales_order o USING (sales_order_id));


ALTER VIEW portal.v_invoice OWNER TO stemline_owner;

--
-- Name: v_order_status; Type: VIEW; Schema: portal; Owner: stemline_owner
--

CREATE VIEW portal.v_order_status AS
 SELECT sales_order_id,
    order_no,
    customer_id,
    customer_po,
    order_status,
    ship_on,
    ordered_at
   FROM sales.sales_order o;


ALTER VIEW portal.v_order_status OWNER TO stemline_owner;

--
-- Name: GrowerForecast; Type: TABLE; Schema: procure; Owner: stemline_owner
--

CREATE TABLE procure."GrowerForecast" (
    grower_code text NOT NULL,
    week_start date NOT NULL,
    variety_code text NOT NULL,
    stems_forecast integer NOT NULL,
    confidence_pct numeric(5,2)
);


ALTER TABLE procure."GrowerForecast" OWNER TO stemline_owner;

--
-- Name: TABLE "GrowerForecast"; Type: COMMENT; Schema: procure; Owner: stemline_owner
--

COMMENT ON TABLE procure."GrowerForecast" IS 'Weekly grower forecast, replaced in full by AgroVista each Monday.';


--
-- Name: purchase_order; Type: TABLE; Schema: procure; Owner: stemline_owner
--

CREATE TABLE procure.purchase_order (
    purchase_order_id bigint NOT NULL,
    po_no text NOT NULL,
    grower_id bigint NOT NULL,
    currency_code character(3) NOT NULL,
    incoterm character(10),
    ordered_on date NOT NULL,
    created_at timestamp without time zone DEFAULT now() NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE procure.purchase_order OWNER TO stemline_owner;

--
-- Name: TABLE purchase_order; Type: COMMENT; Schema: procure; Owner: stemline_owner
--

COMMENT ON TABLE procure.purchase_order IS 'Purchase order header to a grower.';


--
-- Name: purchase_order_line; Type: TABLE; Schema: procure; Owner: stemline_owner
--

CREATE TABLE procure.purchase_order_line (
    purchase_order_line_id bigint NOT NULL,
    purchase_order_id bigint NOT NULL,
    line_no integer NOT NULL,
    variety_id integer NOT NULL,
    stems integer NOT NULL,
    unit_cost double precision NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE procure.purchase_order_line OWNER TO stemline_owner;

--
-- Name: TABLE purchase_order_line; Type: COMMENT; Schema: procure; Owner: stemline_owner
--

COMMENT ON TABLE procure.purchase_order_line IS 'Purchase order line, cost per stem in order currency.';


--
-- Name: purchase_order_line_purchase_order_line_id_seq; Type: SEQUENCE; Schema: procure; Owner: stemline_owner
--

ALTER TABLE procure.purchase_order_line ALTER COLUMN purchase_order_line_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME procure.purchase_order_line_purchase_order_line_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: purchase_order_purchase_order_id_seq; Type: SEQUENCE; Schema: procure; Owner: stemline_owner
--

ALTER TABLE procure.purchase_order ALTER COLUMN purchase_order_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME procure.purchase_order_purchase_order_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: carrier; Type: TABLE; Schema: ref; Owner: stemline_owner
--

CREATE TABLE ref.carrier (
    carrier_id smallint NOT NULL,
    carrier_name text NOT NULL,
    iata_code text NOT NULL,
    awb_prefix text NOT NULL
);


ALTER TABLE ref.carrier OWNER TO stemline_owner;

--
-- Name: TABLE carrier; Type: COMMENT; Schema: ref; Owner: stemline_owner
--

COMMENT ON TABLE ref.carrier IS 'Air carriers and their air waybill prefixes.';


--
-- Name: country; Type: TABLE; Schema: ref; Owner: stemline_owner
--

CREATE TABLE ref.country (
    country_code character(2) NOT NULL,
    country_name text NOT NULL
);


ALTER TABLE ref.country OWNER TO stemline_owner;

--
-- Name: TABLE country; Type: COMMENT; Schema: ref; Owner: stemline_owner
--

COMMENT ON TABLE ref.country IS 'ISO 3166-1 alpha-2 countries in use.';


--
-- Name: currency; Type: TABLE; Schema: ref; Owner: stemline_owner
--

CREATE TABLE ref.currency (
    currency_code character(3) NOT NULL,
    currency_name text NOT NULL,
    minor_units smallint NOT NULL
);


ALTER TABLE ref.currency OWNER TO stemline_owner;

--
-- Name: TABLE currency; Type: COMMENT; Schema: ref; Owner: stemline_owner
--

COMMENT ON TABLE ref.currency IS 'ISO 4217 currencies in use.';


--
-- Name: fx_rate; Type: TABLE; Schema: ref; Owner: stemline_owner
--

CREATE TABLE ref.fx_rate (
    fx_rate_id bigint NOT NULL,
    currency_code character(3) NOT NULL,
    rate_date date NOT NULL,
    rate_to_usd double precision NOT NULL,
    source text NOT NULL
);


ALTER TABLE ref.fx_rate OWNER TO stemline_owner;

--
-- Name: TABLE fx_rate; Type: COMMENT; Schema: ref; Owner: stemline_owner
--

COMMENT ON TABLE ref.fx_rate IS 'Daily rate: US dollars per one unit of the currency. Loaded from the bank file.';


--
-- Name: fx_rate_fx_rate_id_seq; Type: SEQUENCE; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ref.fx_rate ALTER COLUMN fx_rate_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME ref.fx_rate_fx_rate_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: grower; Type: TABLE; Schema: ref; Owner: stemline_owner
--

CREATE TABLE ref.grower (
    grower_id bigint NOT NULL,
    grower_code text NOT NULL,
    grower_name text NOT NULL,
    country_code character(2) NOT NULL,
    tax_id text,
    contact_email text,
    is_active character(1) DEFAULT 'Y'::bpchar,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE ref.grower OWNER TO stemline_owner;

--
-- Name: TABLE grower; Type: COMMENT; Schema: ref; Owner: stemline_owner
--

COMMENT ON TABLE ref.grower IS 'Growers and farms we buy from.';


--
-- Name: grower_grower_id_seq; Type: SEQUENCE; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ref.grower ALTER COLUMN grower_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME ref.grower_grower_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: grower_merge; Type: TABLE; Schema: ref; Owner: stemline_owner
--

CREATE TABLE ref.grower_merge (
    old_grower_id bigint NOT NULL,
    new_grower_id bigint NOT NULL,
    merged_on date NOT NULL,
    note text
);


ALTER TABLE ref.grower_merge OWNER TO stemline_owner;

--
-- Name: TABLE grower_merge; Type: COMMENT; Schema: ref; Owner: stemline_owner
--

COMMENT ON TABLE ref.grower_merge IS 'Grower records folded into another record. The old row is removed from ref.grower.';


--
-- Name: site; Type: TABLE; Schema: ref; Owner: stemline_owner
--

CREATE TABLE ref.site (
    site_code text NOT NULL,
    site_name text NOT NULL,
    country_code character(2) NOT NULL,
    time_zone text NOT NULL,
    site_type text NOT NULL,
    CONSTRAINT site_site_type_check CHECK ((site_type = ANY (ARRAY['HUB'::text, 'PACK'::text, 'BRANCH'::text])))
);


ALTER TABLE ref.site OWNER TO stemline_owner;

--
-- Name: TABLE site; Type: COMMENT; Schema: ref; Owner: stemline_owner
--

COMMENT ON TABLE ref.site IS 'Company hubs, branches and farm pack stations.';


--
-- Name: variety; Type: TABLE; Schema: ref; Owner: stemline_owner
--

CREATE TABLE ref.variety (
    variety_id integer NOT NULL,
    variety_code text NOT NULL,
    variety_name text NOT NULL,
    flower_family text NOT NULL
);


ALTER TABLE ref.variety OWNER TO stemline_owner;

--
-- Name: TABLE variety; Type: COMMENT; Schema: ref; Owner: stemline_owner
--

COMMENT ON TABLE ref.variety IS 'Flower varieties.';


--
-- Name: claim; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.claim (
    claim_id bigint NOT NULL,
    claim_no text NOT NULL,
    customer_id bigint NOT NULL,
    invoice_line_id bigint NOT NULL,
    grower_id bigint,
    evidence_scan_id integer,
    claim_status text NOT NULL,
    claimed_amount numeric(14,2) NOT NULL,
    damage_pct double precision,
    opened_at timestamp without time zone DEFAULT now() NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.claim OWNER TO stemline_owner;

--
-- Name: TABLE claim; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.claim IS 'Customer quality claims.';


--
-- Name: claim_claim_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.claim ALTER COLUMN claim_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.claim_claim_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: claim_photo; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.claim_photo (
    claim_photo_id integer NOT NULL,
    claim_id bigint NOT NULL,
    file_uri text NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.claim_photo OWNER TO stemline_owner;

--
-- Name: claim_photo_claim_photo_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

CREATE SEQUENCE sales.claim_photo_claim_photo_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE sales.claim_photo_claim_photo_id_seq OWNER TO stemline_owner;

--
-- Name: claim_photo_claim_photo_id_seq; Type: SEQUENCE OWNED BY; Schema: sales; Owner: stemline_owner
--

ALTER SEQUENCE sales.claim_photo_claim_photo_id_seq OWNED BY sales.claim_photo.claim_photo_id;


--
-- Name: customer; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.customer (
    customer_id bigint NOT NULL,
    account_no text NOT NULL,
    customer_name text NOT NULL,
    state_code text,
    credit_limit numeric(14,2),
    on_credit_hold character(1),
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.customer OWNER TO stemline_owner;

--
-- Name: TABLE customer; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.customer IS 'Customer accounts.';


--
-- Name: customer_contact; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.customer_contact (
    customer_contact_id bigint NOT NULL,
    customer_id bigint NOT NULL,
    contact_name text NOT NULL,
    email text,
    phone text,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.customer_contact OWNER TO stemline_owner;

--
-- Name: TABLE customer_contact; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.customer_contact IS 'People at customer accounts. Contains personal data.';


--
-- Name: customer_contact_customer_contact_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.customer_contact ALTER COLUMN customer_contact_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.customer_contact_customer_contact_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: customer_customer_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.customer ALTER COLUMN customer_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.customer_customer_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: invoice_invoice_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.invoice ALTER COLUMN invoice_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.invoice_invoice_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: invoice_line; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.invoice_line (
    invoice_line_id bigint NOT NULL,
    invoice_id bigint NOT NULL,
    line_no integer NOT NULL,
    order_line_id bigint,
    line_text text NOT NULL,
    quantity integer NOT NULL,
    unit_price double precision NOT NULL,
    discount_amount double precision DEFAULT 0 NOT NULL,
    line_amount double precision NOT NULL,
    created_at timestamp without time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.invoice_line OWNER TO stemline_owner;

--
-- Name: TABLE invoice_line; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.invoice_line IS 'Customer invoice line.';


--
-- Name: invoice_line_invoice_line_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.invoice_line ALTER COLUMN invoice_line_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.invoice_line_invoice_line_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: mv_daily_sales; Type: MATERIALIZED VIEW; Schema: sales; Owner: jrichards
--

CREATE MATERIALIZED VIEW sales.mv_daily_sales AS
 SELECT i.invoice_date,
    i.customer_id,
    i.currency_code,
    count(DISTINCT i.invoice_id) AS invoices,
    sum(l.line_amount) AS net_amount
   FROM (sales.invoice i
     JOIN sales.invoice_line l USING (invoice_id))
  WHERE (i.invoice_status <> 'VOID'::text)
  GROUP BY i.invoice_date, i.customer_id, i.currency_code
  WITH NO DATA;


ALTER MATERIALIZED VIEW sales.mv_daily_sales OWNER TO jrichards;

--
-- Name: order_line; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.order_line (
    order_line_id bigint NOT NULL,
    sales_order_id bigint NOT NULL,
    line_no integer NOT NULL,
    variety_id integer NOT NULL,
    line_status text NOT NULL,
    quantity integer NOT NULL,
    unit_price double precision NOT NULL,
    extended_amount double precision GENERATED ALWAYS AS (((quantity)::double precision * unit_price)) STORED,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.order_line OWNER TO stemline_owner;

--
-- Name: TABLE order_line; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.order_line IS 'Sales order line. Cancelled lines are kept with status CX and quantity 0.';


--
-- Name: order_line_order_line_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.order_line ALTER COLUMN order_line_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.order_line_order_line_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: price_list; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.price_list (
    price_list_id bigint NOT NULL,
    price_list_code text NOT NULL,
    valid_from date NOT NULL,
    valid_to date,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.price_list OWNER TO stemline_owner;

--
-- Name: TABLE price_list; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.price_list IS 'Price list header.';


--
-- Name: price_list_item; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.price_list_item (
    price_list_item_id bigint NOT NULL,
    price_list_id bigint NOT NULL,
    variety_id integer NOT NULL,
    unit_price real NOT NULL
);


ALTER TABLE sales.price_list_item OWNER TO stemline_owner;

--
-- Name: price_list_item_price_list_item_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.price_list_item ALTER COLUMN price_list_item_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.price_list_item_price_list_item_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: price_list_price_list_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.price_list ALTER COLUMN price_list_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.price_list_price_list_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: sales_order_sales_order_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.sales_order ALTER COLUMN sales_order_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.sales_order_sales_order_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: standing_allocation; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.standing_allocation (
    standing_allocation_id integer NOT NULL,
    standing_order_id bigint NOT NULL,
    box_id bigint NOT NULL,
    stems_allocated integer NOT NULL,
    allocated_at timestamp without time zone DEFAULT now() NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.standing_allocation OWNER TO stemline_owner;

--
-- Name: TABLE standing_allocation; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.standing_allocation IS 'Boxes allocated to standing orders.';


--
-- Name: standing_allocation_standing_allocation_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

CREATE SEQUENCE sales.standing_allocation_standing_allocation_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE sales.standing_allocation_standing_allocation_id_seq OWNER TO stemline_owner;

--
-- Name: standing_allocation_standing_allocation_id_seq; Type: SEQUENCE OWNED BY; Schema: sales; Owner: stemline_owner
--

ALTER SEQUENCE sales.standing_allocation_standing_allocation_id_seq OWNED BY sales.standing_allocation.standing_allocation_id;


--
-- Name: standing_order; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales.standing_order (
    standing_order_id bigint NOT NULL,
    customer_id bigint NOT NULL,
    variety_id integer NOT NULL,
    weekday smallint NOT NULL,
    cutoff_time time without time zone NOT NULL,
    quantity integer NOT NULL,
    is_active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales.standing_order OWNER TO stemline_owner;

--
-- Name: TABLE standing_order; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales.standing_order IS 'Weekly standing orders.';


--
-- Name: standing_order_standing_order_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.standing_order ALTER COLUMN standing_order_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales.standing_order_standing_order_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: tblCreditMemo; Type: TABLE; Schema: sales; Owner: stemline_owner
--

CREATE TABLE sales."tblCreditMemo" (
    credit_memo_id bigint NOT NULL,
    memo_no text NOT NULL,
    invoice_id bigint NOT NULL,
    memo_amount double precision NOT NULL,
    reason text,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE sales."tblCreditMemo" OWNER TO stemline_owner;

--
-- Name: TABLE "tblCreditMemo"; Type: COMMENT; Schema: sales; Owner: stemline_owner
--

COMMENT ON TABLE sales."tblCreditMemo" IS 'Credit memos against invoices.';


--
-- Name: tblCreditMemo_credit_memo_id_seq; Type: SEQUENCE; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales."tblCreditMemo" ALTER COLUMN credit_memo_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME sales."tblCreditMemo_credit_memo_id_seq"
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: v_invoice_margin; Type: VIEW; Schema: sales; Owner: stemline_owner
--

CREATE VIEW sales.v_invoice_margin AS
SELECT
    NULL::bigint AS invoice_id,
    NULL::text AS invoice_no,
    NULL::bigint AS customer_id,
    NULL::date AS invoice_date,
    NULL::character(3) AS currency_code,
    NULL::double precision AS net_amount,
    NULL::double precision AS discount_amount,
    NULL::double precision AS freight_amount,
    NULL::double precision AS total_amount,
    NULL::double precision AS total_usd;


ALTER VIEW sales.v_invoice_margin OWNER TO stemline_owner;

--
-- Name: vwOpenOrders; Type: VIEW; Schema: sales; Owner: stemline_owner
--

CREATE VIEW sales."vwOpenOrders" AS
SELECT
    NULL::bigint AS sales_order_id,
    NULL::text AS order_no,
    NULL::bigint AS customer_id,
    NULL::date AS ship_on,
    NULL::bigint AS lines,
    NULL::double precision AS open_amount;


ALTER VIEW sales."vwOpenOrders" OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_07; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2025_07 FOR VALUES FROM ('2025-07-01 00:00:00') TO ('2025-08-01 00:00:00');


--
-- Name: temp_reading_2025_08; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2025_08 FOR VALUES FROM ('2025-08-01 00:00:00') TO ('2025-09-01 00:00:00');


--
-- Name: temp_reading_2025_09; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2025_09 FOR VALUES FROM ('2025-09-01 00:00:00') TO ('2025-10-01 00:00:00');


--
-- Name: temp_reading_2025_10; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2025_10 FOR VALUES FROM ('2025-10-01 00:00:00') TO ('2025-11-01 00:00:00');


--
-- Name: temp_reading_2025_11; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2025_11 FOR VALUES FROM ('2025-11-01 00:00:00') TO ('2025-12-01 00:00:00');


--
-- Name: temp_reading_2025_12; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2025_12 FOR VALUES FROM ('2025-12-01 00:00:00') TO ('2026-01-01 00:00:00');


--
-- Name: temp_reading_2026_01; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_01 FOR VALUES FROM ('2026-01-01 00:00:00') TO ('2026-02-01 00:00:00');


--
-- Name: temp_reading_2026_02; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_02 FOR VALUES FROM ('2026-02-01 00:00:00') TO ('2026-03-01 00:00:00');


--
-- Name: temp_reading_2026_03; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_03 FOR VALUES FROM ('2026-03-01 00:00:00') TO ('2026-04-01 00:00:00');


--
-- Name: temp_reading_2026_04; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_04 FOR VALUES FROM ('2026-04-01 00:00:00') TO ('2026-05-01 00:00:00');


--
-- Name: temp_reading_2026_05; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_05 FOR VALUES FROM ('2026-05-01 00:00:00') TO ('2026-06-01 00:00:00');


--
-- Name: temp_reading_2026_06; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_06 FOR VALUES FROM ('2026-06-01 00:00:00') TO ('2026-07-01 00:00:00');


--
-- Name: temp_reading_2026_07; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_07 FOR VALUES FROM ('2026-07-01 00:00:00') TO ('2026-08-01 00:00:00');


--
-- Name: temp_reading_2026_08; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_08 FOR VALUES FROM ('2026-08-01 00:00:00') TO ('2026-09-01 00:00:00');


--
-- Name: temp_reading_2026_09; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_09 FOR VALUES FROM ('2026-09-01 00:00:00') TO ('2026-10-01 00:00:00');


--
-- Name: temp_reading_2026_10; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_10 FOR VALUES FROM ('2026-10-01 00:00:00') TO ('2026-11-01 00:00:00');


--
-- Name: temp_reading_2026_11; Type: TABLE ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.temp_reading ATTACH PARTITION coldchain.temp_reading_2026_11 FOR VALUES FROM ('2026-11-01 00:00:00') TO ('2026-12-01 00:00:00');


--
-- Name: probe_check probe_check_id; Type: DEFAULT; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.probe_check ALTER COLUMN probe_check_id SET DEFAULT nextval('coldchain.probe_check_probe_check_id_seq'::regclass);


--
-- Name: job_run job_run_id; Type: DEFAULT; Schema: etl; Owner: stemline_owner
--

ALTER TABLE ONLY etl.job_run ALTER COLUMN job_run_id SET DEFAULT nextval('etl.job_run_job_run_id_seq'::regclass);


--
-- Name: scan_event scan_event_id; Type: DEFAULT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.scan_event ALTER COLUMN scan_event_id SET DEFAULT nextval('inbound.scan_event_scan_event_id_seq'::regclass);


--
-- Name: claim_photo claim_photo_id; Type: DEFAULT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.claim_photo ALTER COLUMN claim_photo_id SET DEFAULT nextval('sales.claim_photo_claim_photo_id_seq'::regclass);


--
-- Name: standing_allocation standing_allocation_id; Type: DEFAULT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.standing_allocation ALTER COLUMN standing_allocation_id SET DEFAULT nextval('sales.standing_allocation_standing_allocation_id_seq'::regclass);


--
-- Name: logger_message logger_message_pkey; Type: CONSTRAINT; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.logger_message
    ADD CONSTRAINT logger_message_pkey PRIMARY KEY (logger_message_id);


--
-- Name: logger logger_pkey; Type: CONSTRAINT; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.logger
    ADD CONSTRAINT logger_pkey PRIMARY KEY (logger_id);


--
-- Name: probe_check probe_check_pkey; Type: CONSTRAINT; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.probe_check
    ADD CONSTRAINT probe_check_pkey PRIMARY KEY (probe_check_id);


--
-- Name: logger uq_logger_serial; Type: CONSTRAINT; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.logger
    ADD CONSTRAINT uq_logger_serial UNIQUE (serial_no);


--
-- Name: edi_message edi_message_pkey; Type: CONSTRAINT; Schema: etl; Owner: stemline_owner
--

ALTER TABLE ONLY etl.edi_message
    ADD CONSTRAINT edi_message_pkey PRIMARY KEY (edi_message_id);


--
-- Name: job_run job_run_pkey; Type: CONSTRAINT; Schema: etl; Owner: stemline_owner
--

ALTER TABLE ONLY etl.job_run
    ADD CONSTRAINT job_run_pkey PRIMARY KEY (job_run_id);


--
-- Name: edi_message uq_edi_message; Type: CONSTRAINT; Schema: etl; Owner: stemline_owner
--

ALTER TABLE ONLY etl.edi_message
    ADD CONSTRAINT uq_edi_message UNIQUE (partner_code, message_ref);


--
-- Name: box_exceptions box_exceptions_pkey; Type: CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.box_exceptions
    ADD CONSTRAINT box_exceptions_pkey PRIMARY KEY (box_exception_id);


--
-- Name: box box_pkey; Type: CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.box
    ADD CONSTRAINT box_pkey PRIMARY KEY (box_id);


--
-- Name: customs_entry customs_entry_pkey; Type: CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.customs_entry
    ADD CONSTRAINT customs_entry_pkey PRIMARY KEY (customs_entry_id);


--
-- Name: scan_event scan_event_pkey; Type: CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.scan_event
    ADD CONSTRAINT scan_event_pkey PRIMARY KEY (scan_event_id);


--
-- Name: shipment shipment_pkey; Type: CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.shipment
    ADD CONSTRAINT shipment_pkey PRIMARY KEY (shipment_id);


--
-- Name: box uq_box_barcode; Type: CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.box
    ADD CONSTRAINT uq_box_barcode UNIQUE (box_barcode);


--
-- Name: customs_entry uq_customs_entry_no; Type: CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.customs_entry
    ADD CONSTRAINT uq_customs_entry_no UNIQUE (entry_no);


--
-- Name: scan_event uq_scan_event_device; Type: CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.scan_event
    ADD CONSTRAINT uq_scan_event_device UNIQUE (site_code, device_id, device_seq);


--
-- Name: usda_inspection usda_inspection_pkey; Type: CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.usda_inspection
    ADD CONSTRAINT usda_inspection_pkey PRIMARY KEY (usda_inspection_id);


--
-- Name: outbox outbox_pkey; Type: CONSTRAINT; Schema: notify; Owner: stemline_owner
--

ALTER TABLE ONLY notify.outbox
    ADD CONSTRAINT outbox_pkey PRIMARY KEY (outbox_id);


--
-- Name: purchase_order_line purchase_order_line_pkey; Type: CONSTRAINT; Schema: procure; Owner: stemline_owner
--

ALTER TABLE ONLY procure.purchase_order_line
    ADD CONSTRAINT purchase_order_line_pkey PRIMARY KEY (purchase_order_line_id);


--
-- Name: purchase_order purchase_order_pkey; Type: CONSTRAINT; Schema: procure; Owner: stemline_owner
--

ALTER TABLE ONLY procure.purchase_order
    ADD CONSTRAINT purchase_order_pkey PRIMARY KEY (purchase_order_id);


--
-- Name: purchase_order_line uq_po_line; Type: CONSTRAINT; Schema: procure; Owner: stemline_owner
--

ALTER TABLE ONLY procure.purchase_order_line
    ADD CONSTRAINT uq_po_line UNIQUE (purchase_order_id, line_no);


--
-- Name: purchase_order uq_purchase_order_no; Type: CONSTRAINT; Schema: procure; Owner: stemline_owner
--

ALTER TABLE ONLY procure.purchase_order
    ADD CONSTRAINT uq_purchase_order_no UNIQUE (po_no);


--
-- Name: carrier carrier_pkey; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.carrier
    ADD CONSTRAINT carrier_pkey PRIMARY KEY (carrier_id);


--
-- Name: country country_pkey; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.country
    ADD CONSTRAINT country_pkey PRIMARY KEY (country_code);


--
-- Name: currency currency_pkey; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.currency
    ADD CONSTRAINT currency_pkey PRIMARY KEY (currency_code);


--
-- Name: fx_rate fx_rate_pkey; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.fx_rate
    ADD CONSTRAINT fx_rate_pkey PRIMARY KEY (fx_rate_id);


--
-- Name: grower_merge grower_merge_pkey; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.grower_merge
    ADD CONSTRAINT grower_merge_pkey PRIMARY KEY (old_grower_id);


--
-- Name: grower grower_pkey; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.grower
    ADD CONSTRAINT grower_pkey PRIMARY KEY (grower_id);


--
-- Name: site site_pkey; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.site
    ADD CONSTRAINT site_pkey PRIMARY KEY (site_code);


--
-- Name: fx_rate uq_fx_rate_currency_date; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.fx_rate
    ADD CONSTRAINT uq_fx_rate_currency_date UNIQUE (currency_code, rate_date);


--
-- Name: grower uq_grower_code; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.grower
    ADD CONSTRAINT uq_grower_code UNIQUE (grower_code);


--
-- Name: variety uq_variety_code; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.variety
    ADD CONSTRAINT uq_variety_code UNIQUE (variety_code);


--
-- Name: variety variety_pkey; Type: CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.variety
    ADD CONSTRAINT variety_pkey PRIMARY KEY (variety_id);


--
-- Name: order_line ck_order_line_quantity; Type: CHECK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.order_line
    ADD CONSTRAINT ck_order_line_quantity CHECK ((quantity > 0)) NOT VALID;


--
-- Name: claim_photo claim_photo_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.claim_photo
    ADD CONSTRAINT claim_photo_pkey PRIMARY KEY (claim_photo_id);


--
-- Name: claim claim_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.claim
    ADD CONSTRAINT claim_pkey PRIMARY KEY (claim_id);


--
-- Name: customer_contact customer_contact_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.customer_contact
    ADD CONSTRAINT customer_contact_pkey PRIMARY KEY (customer_contact_id);


--
-- Name: customer customer_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.customer
    ADD CONSTRAINT customer_pkey PRIMARY KEY (customer_id);


--
-- Name: invoice_line invoice_line_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.invoice_line
    ADD CONSTRAINT invoice_line_pkey PRIMARY KEY (invoice_line_id);


--
-- Name: invoice invoice_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.invoice
    ADD CONSTRAINT invoice_pkey PRIMARY KEY (invoice_id);


--
-- Name: order_line order_line_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.order_line
    ADD CONSTRAINT order_line_pkey PRIMARY KEY (order_line_id);


--
-- Name: price_list_item price_list_item_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.price_list_item
    ADD CONSTRAINT price_list_item_pkey PRIMARY KEY (price_list_item_id);


--
-- Name: price_list price_list_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.price_list
    ADD CONSTRAINT price_list_pkey PRIMARY KEY (price_list_id);


--
-- Name: sales_order sales_order_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.sales_order
    ADD CONSTRAINT sales_order_pkey PRIMARY KEY (sales_order_id);


--
-- Name: standing_allocation standing_allocation_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.standing_allocation
    ADD CONSTRAINT standing_allocation_pkey PRIMARY KEY (standing_allocation_id);


--
-- Name: standing_order standing_order_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.standing_order
    ADD CONSTRAINT standing_order_pkey PRIMARY KEY (standing_order_id);


--
-- Name: tblCreditMemo tblCreditMemo_pkey; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales."tblCreditMemo"
    ADD CONSTRAINT "tblCreditMemo_pkey" PRIMARY KEY (credit_memo_id);


--
-- Name: claim uq_claim_no; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.claim
    ADD CONSTRAINT uq_claim_no UNIQUE (claim_no);


--
-- Name: tblCreditMemo uq_credit_memo_no; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales."tblCreditMemo"
    ADD CONSTRAINT uq_credit_memo_no UNIQUE (memo_no);


--
-- Name: customer uq_customer_account; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.customer
    ADD CONSTRAINT uq_customer_account UNIQUE (account_no);


--
-- Name: invoice_line uq_invoice_line; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.invoice_line
    ADD CONSTRAINT uq_invoice_line UNIQUE (invoice_id, line_no);


--
-- Name: order_line uq_order_line; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.order_line
    ADD CONSTRAINT uq_order_line UNIQUE (sales_order_id, line_no);


--
-- Name: price_list uq_price_list_code; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.price_list
    ADD CONSTRAINT uq_price_list_code UNIQUE (price_list_code);


--
-- Name: price_list_item uq_price_list_item; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.price_list_item
    ADD CONSTRAINT uq_price_list_item UNIQUE (price_list_id, variety_id);


--
-- Name: sales_order uq_sales_order_no; Type: CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.sales_order
    ADD CONSTRAINT uq_sales_order_no UNIQUE (order_no);


--
-- Name: ix_logger_message_logger; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX ix_logger_message_logger ON coldchain.logger_message USING btree (logger_id, logger_message_id);


--
-- Name: ix_logger_message_received; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX ix_logger_message_received ON coldchain.logger_message USING btree (received_at);


--
-- Name: ix_probe_check_scan; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX ix_probe_check_scan ON coldchain.probe_check USING btree (scan_ref);


--
-- Name: ix_temp_reading_at; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX ix_temp_reading_at ON ONLY coldchain.temp_reading USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2025_07_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2025_07_reading_at_logger_id_idx ON coldchain.temp_reading_2025_07 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2025_08_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2025_08_reading_at_logger_id_idx ON coldchain.temp_reading_2025_08 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2025_09_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2025_09_reading_at_logger_id_idx ON coldchain.temp_reading_2025_09 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2025_10_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2025_10_reading_at_logger_id_idx ON coldchain.temp_reading_2025_10 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2025_11_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2025_11_reading_at_logger_id_idx ON coldchain.temp_reading_2025_11 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2025_12_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2025_12_reading_at_logger_id_idx ON coldchain.temp_reading_2025_12 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_01_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_01_reading_at_logger_id_idx ON coldchain.temp_reading_2026_01 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_02_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_02_reading_at_logger_id_idx ON coldchain.temp_reading_2026_02 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_03_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_03_reading_at_logger_id_idx ON coldchain.temp_reading_2026_03 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_04_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_04_reading_at_logger_id_idx ON coldchain.temp_reading_2026_04 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_05_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_05_reading_at_logger_id_idx ON coldchain.temp_reading_2026_05 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_06_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_06_reading_at_logger_id_idx ON coldchain.temp_reading_2026_06 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_07_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_07_reading_at_logger_id_idx ON coldchain.temp_reading_2026_07 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_08_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_08_reading_at_logger_id_idx ON coldchain.temp_reading_2026_08 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_09_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_09_reading_at_logger_id_idx ON coldchain.temp_reading_2026_09 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_10_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_10_reading_at_logger_id_idx ON coldchain.temp_reading_2026_10 USING btree (reading_at, logger_id);


--
-- Name: temp_reading_2026_11_reading_at_logger_id_idx; Type: INDEX; Schema: coldchain; Owner: stemline_owner
--

CREATE INDEX temp_reading_2026_11_reading_at_logger_id_idx ON coldchain.temp_reading_2026_11 USING btree (reading_at, logger_id);


--
-- Name: ix_box_barcode; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_box_barcode ON inbound.box USING btree (box_barcode);


--
-- Name: ix_box_barcode_like; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_box_barcode_like ON inbound.box USING btree (box_barcode text_pattern_ops);


--
-- Name: ix_box_exceptions_open; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_box_exceptions_open ON inbound.box_exceptions USING btree (created_at) WHERE (resolved_at IS NULL);


--
-- Name: ix_box_exceptions_scan; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_box_exceptions_scan ON inbound.box_exceptions USING btree (scan_event_id);


--
-- Name: ix_box_shipment; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_box_shipment ON inbound.box USING btree (shipment_id);


--
-- Name: ix_customs_entry_shipment; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_customs_entry_shipment ON inbound.customs_entry USING btree (shipment_id);


--
-- Name: ix_scan_event_box; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_scan_event_box ON inbound.scan_event USING btree (box_id);


--
-- Name: ix_scan_event_day; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_scan_event_day ON inbound.scan_event USING btree (((scanned_at)::date), site_code);


--
-- Name: ix_shipment_awb; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_shipment_awb ON inbound.shipment USING btree (awb_no);


--
-- Name: ix_shipment_flight; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_shipment_flight ON inbound.shipment USING btree (flight_date, flight_no);


--
-- Name: ix_usda_inspection_shipment; Type: INDEX; Schema: inbound; Owner: stemline_owner
--

CREATE INDEX ix_usda_inspection_shipment ON inbound.usda_inspection USING btree (shipment_id);


--
-- Name: ix_outbox_customer; Type: INDEX; Schema: notify; Owner: stemline_owner
--

CREATE INDEX ix_outbox_customer ON notify.outbox USING btree (customer_id);


--
-- Name: ix_outbox_unsent; Type: INDEX; Schema: notify; Owner: stemline_owner
--

CREATE INDEX ix_outbox_unsent ON notify.outbox USING btree (created_at) WHERE (sent_at IS NULL);


--
-- Name: ix_purchase_order_grower; Type: INDEX; Schema: procure; Owner: stemline_owner
--

CREATE INDEX ix_purchase_order_grower ON procure.purchase_order USING btree (grower_id);


--
-- Name: ix_allocation_box; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_allocation_box ON sales.standing_allocation USING btree (box_id);


--
-- Name: ix_allocation_order; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_allocation_order ON sales.standing_allocation USING btree (standing_order_id);


--
-- Name: ix_claim_customer; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_claim_customer ON sales.claim USING btree (customer_id);


--
-- Name: ix_claim_invoice_line; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_claim_invoice_line ON sales.claim USING btree (invoice_line_id);


--
-- Name: ix_claim_photo_claim; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_claim_photo_claim ON sales.claim_photo USING btree (claim_id);


--
-- Name: ix_contact_customer; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_contact_customer ON sales.customer_contact USING btree (customer_id);


--
-- Name: ix_credit_memo_invoice; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_credit_memo_invoice ON sales."tblCreditMemo" USING btree (invoice_id);


--
-- Name: ix_invoice_customer; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_invoice_customer ON sales.invoice USING btree (customer_id, invoice_date);


--
-- Name: ix_invoice_line_invoice; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_invoice_line_invoice ON sales.invoice_line USING btree (invoice_id);


--
-- Name: ix_invoice_order; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_invoice_order ON sales.invoice USING btree (sales_order_id);


--
-- Name: ix_invoice_usd; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_invoice_usd ON sales.invoice USING btree (ref.fn_to_usd(total_amount, (currency_code)::text, invoice_date));


--
-- Name: ix_sales_order_customer; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_sales_order_customer ON sales.sales_order USING btree (customer_id, ship_on);


--
-- Name: ix_sales_order_open; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_sales_order_open ON sales.sales_order USING btree (customer_id) WHERE (order_status = ANY (ARRAY['NEW'::text, 'PICK'::text]));


--
-- Name: ix_standing_order_customer; Type: INDEX; Schema: sales; Owner: stemline_owner
--

CREATE INDEX ix_standing_order_customer ON sales.standing_order USING btree (customer_id);


--
-- Name: uq_mv_daily_sales; Type: INDEX; Schema: sales; Owner: jrichards
--

CREATE UNIQUE INDEX uq_mv_daily_sales ON sales.mv_daily_sales USING btree (invoice_date, customer_id, currency_code);


--
-- Name: temp_reading_2025_07_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2025_07_reading_at_logger_id_idx;


--
-- Name: temp_reading_2025_08_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2025_08_reading_at_logger_id_idx;


--
-- Name: temp_reading_2025_09_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2025_09_reading_at_logger_id_idx;


--
-- Name: temp_reading_2025_10_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2025_10_reading_at_logger_id_idx;


--
-- Name: temp_reading_2025_11_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2025_11_reading_at_logger_id_idx;


--
-- Name: temp_reading_2025_12_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2025_12_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_01_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_01_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_02_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_02_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_03_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_03_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_04_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_04_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_05_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_05_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_06_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_06_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_07_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_07_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_08_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_08_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_09_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_09_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_10_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_10_reading_at_logger_id_idx;


--
-- Name: temp_reading_2026_11_reading_at_logger_id_idx; Type: INDEX ATTACH; Schema: coldchain; Owner: stemline_owner
--

ALTER INDEX coldchain.ix_temp_reading_at ATTACH PARTITION coldchain.temp_reading_2026_11_reading_at_logger_id_idx;


--
-- Name: v_silent_logger _RETURN; Type: RULE; Schema: coldchain; Owner: stemline_owner
--

CREATE OR REPLACE VIEW coldchain.v_silent_logger AS
 SELECT g.logger_id,
    g.serial_no,
    g.site_code,
    max(m.received_at) AS last_message_at
   FROM (coldchain.logger g
     LEFT JOIN coldchain.logger_message m USING (logger_id))
  GROUP BY g.logger_id
 HAVING ((max(m.received_at) IS NULL) OR (max(m.received_at) < ((now() AT TIME ZONE 'UTC'::text) - '02:00:00'::interval)));


--
-- Name: v_invoice_margin _RETURN; Type: RULE; Schema: sales; Owner: stemline_owner
--

CREATE OR REPLACE VIEW sales.v_invoice_margin AS
 SELECT i.invoice_id,
    i.invoice_no,
    i.customer_id,
    i.invoice_date,
    i.currency_code,
    sum(l.line_amount) AS net_amount,
    sum(l.discount_amount) AS discount_amount,
    i.freight_amount,
    i.total_amount,
    ref.fn_to_usd(i.total_amount, (i.currency_code)::text, i.invoice_date) AS total_usd
   FROM (sales.invoice i
     JOIN sales.invoice_line l USING (invoice_id))
  GROUP BY i.invoice_id;


--
-- Name: vwOpenOrders _RETURN; Type: RULE; Schema: sales; Owner: stemline_owner
--

CREATE OR REPLACE VIEW sales."vwOpenOrders" AS
 SELECT o.sales_order_id,
    o.order_no,
    o.customer_id,
    o.ship_on,
    count(*) AS lines,
    sum(ol.extended_amount) AS open_amount
   FROM (sales.sales_order o
     JOIN sales.order_line ol USING (sales_order_id))
  WHERE ((o.order_status = ANY (ARRAY['NEW'::text, 'PICK'::text])) AND (ol.line_status <> 'CX'::text))
  GROUP BY o.sales_order_id;


--
-- Name: purchase_order trg_purchase_order_touch; Type: TRIGGER; Schema: procure; Owner: stemline_owner
--

CREATE TRIGGER trg_purchase_order_touch BEFORE UPDATE ON procure.purchase_order FOR EACH ROW EXECUTE FUNCTION util.fn_touch_updated_at();


--
-- Name: claim trg_claim_notify; Type: TRIGGER; Schema: sales; Owner: stemline_owner
--

CREATE TRIGGER trg_claim_notify AFTER UPDATE ON sales.claim FOR EACH ROW EXECUTE FUNCTION sales.fn_claim_notify();


--
-- Name: claim trg_claim_touch; Type: TRIGGER; Schema: sales; Owner: stemline_owner
--

CREATE TRIGGER trg_claim_touch BEFORE UPDATE ON sales.claim FOR EACH ROW EXECUTE FUNCTION util.fn_touch_updated_at();


--
-- Name: logger_message fk_logger_message_logger; Type: FK CONSTRAINT; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.logger_message
    ADD CONSTRAINT fk_logger_message_logger FOREIGN KEY (logger_id) REFERENCES coldchain.logger(logger_id);


--
-- Name: logger fk_logger_site; Type: FK CONSTRAINT; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE ONLY coldchain.logger
    ADD CONSTRAINT fk_logger_site FOREIGN KEY (site_code) REFERENCES ref.site(site_code);


--
-- Name: temp_reading fk_temp_reading_logger; Type: FK CONSTRAINT; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE coldchain.temp_reading
    ADD CONSTRAINT fk_temp_reading_logger FOREIGN KEY (logger_id) REFERENCES coldchain.logger(logger_id);


--
-- Name: box_exceptions fk_box_exceptions_scan; Type: FK CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.box_exceptions
    ADD CONSTRAINT fk_box_exceptions_scan FOREIGN KEY (scan_event_id) REFERENCES inbound.scan_event(scan_event_id);


--
-- Name: box fk_box_grower; Type: FK CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.box
    ADD CONSTRAINT fk_box_grower FOREIGN KEY (grower_id) REFERENCES ref.grower(grower_id) NOT VALID;


--
-- Name: box fk_box_shipment; Type: FK CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.box
    ADD CONSTRAINT fk_box_shipment FOREIGN KEY (shipment_id) REFERENCES inbound.shipment(shipment_id);


--
-- Name: box fk_box_variety; Type: FK CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.box
    ADD CONSTRAINT fk_box_variety FOREIGN KEY (variety_id) REFERENCES ref.variety(variety_id);


--
-- Name: scan_event fk_scan_event_box; Type: FK CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.scan_event
    ADD CONSTRAINT fk_scan_event_box FOREIGN KEY (box_id) REFERENCES inbound.box(box_id);


--
-- Name: scan_event fk_scan_event_site; Type: FK CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.scan_event
    ADD CONSTRAINT fk_scan_event_site FOREIGN KEY (site_code) REFERENCES ref.site(site_code);


--
-- Name: shipment fk_shipment_carrier; Type: FK CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.shipment
    ADD CONSTRAINT fk_shipment_carrier FOREIGN KEY (carrier_id) REFERENCES ref.carrier(carrier_id);


--
-- Name: shipment fk_shipment_origin; Type: FK CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.shipment
    ADD CONSTRAINT fk_shipment_origin FOREIGN KEY (origin_site) REFERENCES ref.site(site_code);


--
-- Name: usda_inspection fk_usda_inspection_shipment; Type: FK CONSTRAINT; Schema: inbound; Owner: stemline_owner
--

ALTER TABLE ONLY inbound.usda_inspection
    ADD CONSTRAINT fk_usda_inspection_shipment FOREIGN KEY (shipment_id) REFERENCES inbound.shipment(shipment_id);


--
-- Name: outbox fk_outbox_customer; Type: FK CONSTRAINT; Schema: notify; Owner: stemline_owner
--

ALTER TABLE ONLY notify.outbox
    ADD CONSTRAINT fk_outbox_customer FOREIGN KEY (customer_id) REFERENCES sales.customer(customer_id);


--
-- Name: purchase_order_line fk_po_line_po; Type: FK CONSTRAINT; Schema: procure; Owner: stemline_owner
--

ALTER TABLE ONLY procure.purchase_order_line
    ADD CONSTRAINT fk_po_line_po FOREIGN KEY (purchase_order_id) REFERENCES procure.purchase_order(purchase_order_id);


--
-- Name: purchase_order_line fk_po_line_variety; Type: FK CONSTRAINT; Schema: procure; Owner: stemline_owner
--

ALTER TABLE ONLY procure.purchase_order_line
    ADD CONSTRAINT fk_po_line_variety FOREIGN KEY (variety_id) REFERENCES ref.variety(variety_id);


--
-- Name: purchase_order fk_purchase_order_grower; Type: FK CONSTRAINT; Schema: procure; Owner: stemline_owner
--

ALTER TABLE ONLY procure.purchase_order
    ADD CONSTRAINT fk_purchase_order_grower FOREIGN KEY (grower_id) REFERENCES ref.grower(grower_id);


--
-- Name: purchase_order purchase_order_currency_code_fkey; Type: FK CONSTRAINT; Schema: procure; Owner: stemline_owner
--

ALTER TABLE ONLY procure.purchase_order
    ADD CONSTRAINT purchase_order_currency_code_fkey FOREIGN KEY (currency_code) REFERENCES ref.currency(currency_code);


--
-- Name: fx_rate fx_rate_currency_code_fkey; Type: FK CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.fx_rate
    ADD CONSTRAINT fx_rate_currency_code_fkey FOREIGN KEY (currency_code) REFERENCES ref.currency(currency_code);


--
-- Name: grower grower_country_code_fkey; Type: FK CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.grower
    ADD CONSTRAINT grower_country_code_fkey FOREIGN KEY (country_code) REFERENCES ref.country(country_code);


--
-- Name: site site_country_code_fkey; Type: FK CONSTRAINT; Schema: ref; Owner: stemline_owner
--

ALTER TABLE ONLY ref.site
    ADD CONSTRAINT site_country_code_fkey FOREIGN KEY (country_code) REFERENCES ref.country(country_code);


--
-- Name: standing_allocation fk_allocation_box; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.standing_allocation
    ADD CONSTRAINT fk_allocation_box FOREIGN KEY (box_id) REFERENCES inbound.box(box_id);


--
-- Name: standing_allocation fk_allocation_standing_order; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.standing_allocation
    ADD CONSTRAINT fk_allocation_standing_order FOREIGN KEY (standing_order_id) REFERENCES sales.standing_order(standing_order_id);


--
-- Name: claim fk_claim_customer; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.claim
    ADD CONSTRAINT fk_claim_customer FOREIGN KEY (customer_id) REFERENCES sales.customer(customer_id);


--
-- Name: claim fk_claim_invoice_line; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.claim
    ADD CONSTRAINT fk_claim_invoice_line FOREIGN KEY (invoice_line_id) REFERENCES sales.invoice_line(invoice_line_id);


--
-- Name: claim_photo fk_claim_photo_claim; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.claim_photo
    ADD CONSTRAINT fk_claim_photo_claim FOREIGN KEY (claim_id) REFERENCES sales.claim(claim_id) ON DELETE CASCADE;


--
-- Name: claim fk_claim_scan; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.claim
    ADD CONSTRAINT fk_claim_scan FOREIGN KEY (evidence_scan_id) REFERENCES inbound.scan_event(scan_event_id);


--
-- Name: customer_contact fk_contact_customer; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.customer_contact
    ADD CONSTRAINT fk_contact_customer FOREIGN KEY (customer_id) REFERENCES sales.customer(customer_id);


--
-- Name: tblCreditMemo fk_credit_memo_invoice; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales."tblCreditMemo"
    ADD CONSTRAINT fk_credit_memo_invoice FOREIGN KEY (invoice_id) REFERENCES sales.invoice(invoice_id);


--
-- Name: invoice fk_invoice_customer; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.invoice
    ADD CONSTRAINT fk_invoice_customer FOREIGN KEY (customer_id) REFERENCES sales.customer(customer_id);


--
-- Name: invoice_line fk_invoice_line_invoice; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.invoice_line
    ADD CONSTRAINT fk_invoice_line_invoice FOREIGN KEY (invoice_id) REFERENCES sales.invoice(invoice_id) ON DELETE CASCADE;


--
-- Name: invoice_line fk_invoice_line_order_line; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.invoice_line
    ADD CONSTRAINT fk_invoice_line_order_line FOREIGN KEY (order_line_id) REFERENCES sales.order_line(order_line_id);


--
-- Name: invoice fk_invoice_order; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.invoice
    ADD CONSTRAINT fk_invoice_order FOREIGN KEY (sales_order_id) REFERENCES sales.sales_order(sales_order_id);


--
-- Name: order_line fk_order_line_order; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.order_line
    ADD CONSTRAINT fk_order_line_order FOREIGN KEY (sales_order_id) REFERENCES sales.sales_order(sales_order_id);


--
-- Name: order_line fk_order_line_variety; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.order_line
    ADD CONSTRAINT fk_order_line_variety FOREIGN KEY (variety_id) REFERENCES ref.variety(variety_id);


--
-- Name: price_list_item fk_price_item_list; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.price_list_item
    ADD CONSTRAINT fk_price_item_list FOREIGN KEY (price_list_id) REFERENCES sales.price_list(price_list_id);


--
-- Name: price_list_item fk_price_item_variety; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.price_list_item
    ADD CONSTRAINT fk_price_item_variety FOREIGN KEY (variety_id) REFERENCES ref.variety(variety_id);


--
-- Name: sales_order fk_sales_order_customer; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.sales_order
    ADD CONSTRAINT fk_sales_order_customer FOREIGN KEY (customer_id) REFERENCES sales.customer(customer_id);


--
-- Name: standing_order fk_standing_order_customer; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.standing_order
    ADD CONSTRAINT fk_standing_order_customer FOREIGN KEY (customer_id) REFERENCES sales.customer(customer_id);


--
-- Name: standing_order fk_standing_order_variety; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.standing_order
    ADD CONSTRAINT fk_standing_order_variety FOREIGN KEY (variety_id) REFERENCES ref.variety(variety_id);


--
-- Name: invoice invoice_currency_code_fkey; Type: FK CONSTRAINT; Schema: sales; Owner: stemline_owner
--

ALTER TABLE ONLY sales.invoice
    ADD CONSTRAINT invoice_currency_code_fkey FOREIGN KEY (currency_code) REFERENCES ref.currency(currency_code);


--
-- Name: invoice pol_invoice_portal; Type: POLICY; Schema: sales; Owner: stemline_owner
--

CREATE POLICY pol_invoice_portal ON sales.invoice FOR SELECT TO portal_ro USING ((customer_id = (current_setting('app.customer_id'::text))::bigint));


--
-- Name: sales_order pol_sales_order_internal; Type: POLICY; Schema: sales; Owner: stemline_owner
--

CREATE POLICY pol_sales_order_internal ON sales.sales_order TO app_rw, bi_ro, etl_rw USING (true) WITH CHECK (true);


--
-- Name: sales_order pol_sales_order_portal; Type: POLICY; Schema: sales; Owner: stemline_owner
--

CREATE POLICY pol_sales_order_portal ON sales.sales_order FOR SELECT TO portal_ro USING ((customer_id = (current_setting('app.customer_id'::text))::bigint));


--
-- Name: sales_order; Type: ROW SECURITY; Schema: sales; Owner: stemline_owner
--

ALTER TABLE sales.sales_order ENABLE ROW LEVEL SECURITY;

--
-- Name: SCHEMA coldchain; Type: ACL; Schema: -; Owner: stemline_owner
--

GRANT USAGE ON SCHEMA coldchain TO app_rw;
GRANT USAGE ON SCHEMA coldchain TO etl_rw;
GRANT USAGE ON SCHEMA coldchain TO bi_ro;
GRANT USAGE ON SCHEMA coldchain TO coldchain_rw;


--
-- Name: SCHEMA etl; Type: ACL; Schema: -; Owner: stemline_owner
--

GRANT USAGE ON SCHEMA etl TO app_rw;
GRANT USAGE ON SCHEMA etl TO etl_rw;


--
-- Name: SCHEMA inbound; Type: ACL; Schema: -; Owner: stemline_owner
--

GRANT USAGE ON SCHEMA inbound TO app_rw;
GRANT USAGE ON SCHEMA inbound TO etl_rw;
GRANT USAGE ON SCHEMA inbound TO bi_ro;


--
-- Name: SCHEMA notify; Type: ACL; Schema: -; Owner: stemline_owner
--

GRANT USAGE ON SCHEMA notify TO app_rw;
GRANT USAGE ON SCHEMA notify TO etl_rw;


--
-- Name: SCHEMA portal; Type: ACL; Schema: -; Owner: stemline_owner
--

GRANT USAGE ON SCHEMA portal TO portal_ro;


--
-- Name: SCHEMA procure; Type: ACL; Schema: -; Owner: stemline_owner
--

GRANT USAGE ON SCHEMA procure TO app_rw;
GRANT USAGE ON SCHEMA procure TO etl_rw;
GRANT USAGE ON SCHEMA procure TO bi_ro;


--
-- Name: SCHEMA ref; Type: ACL; Schema: -; Owner: stemline_owner
--

GRANT USAGE ON SCHEMA ref TO app_rw;
GRANT USAGE ON SCHEMA ref TO etl_rw;
GRANT USAGE ON SCHEMA ref TO bi_ro;


--
-- Name: SCHEMA sales; Type: ACL; Schema: -; Owner: stemline_owner
--

GRANT USAGE ON SCHEMA sales TO app_rw;
GRANT USAGE ON SCHEMA sales TO etl_rw;
GRANT USAGE ON SCHEMA sales TO bi_ro;


--
-- Name: SCHEMA util; Type: ACL; Schema: -; Owner: stemline_owner
--

GRANT USAGE ON SCHEMA util TO app_rw;
GRANT USAGE ON SCHEMA util TO etl_rw;


--
-- Name: FUNCTION fn_run_extract(p_table text, p_column text, p_from date, p_to date); Type: ACL; Schema: util; Owner: stemline_owner
--

REVOKE ALL ON FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) FROM PUBLIC;
GRANT ALL ON FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) TO etl_rw;


--
-- Name: TABLE logger; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.logger TO bi_ro;
GRANT SELECT ON TABLE coldchain.logger TO coldchain_rw;
GRANT SELECT ON TABLE coldchain.logger TO app_rw;


--
-- Name: TABLE logger_message; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.logger_message TO bi_ro;
GRANT SELECT,INSERT ON TABLE coldchain.logger_message TO coldchain_rw;
GRANT SELECT ON TABLE coldchain.logger_message TO app_rw;


--
-- Name: TABLE probe_check; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.probe_check TO bi_ro;
GRANT SELECT,INSERT ON TABLE coldchain.probe_check TO app_rw;


--
-- Name: SEQUENCE probe_check_probe_check_id_seq; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE coldchain.probe_check_probe_check_id_seq TO app_rw;


--
-- Name: TABLE temp_reading; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading TO bi_ro;
GRANT SELECT,INSERT ON TABLE coldchain.temp_reading TO coldchain_rw;
GRANT SELECT ON TABLE coldchain.temp_reading TO app_rw;


--
-- Name: TABLE temp_reading_2025_07; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2025_07 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2025_07 TO app_rw;


--
-- Name: TABLE temp_reading_2025_08; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2025_08 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2025_08 TO app_rw;


--
-- Name: TABLE temp_reading_2025_09; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2025_09 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2025_09 TO app_rw;


--
-- Name: TABLE temp_reading_2025_10; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2025_10 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2025_10 TO app_rw;


--
-- Name: TABLE temp_reading_2025_11; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2025_11 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2025_11 TO app_rw;


--
-- Name: TABLE temp_reading_2025_12; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2025_12 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2025_12 TO app_rw;


--
-- Name: TABLE temp_reading_2026_01; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_01 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_01 TO app_rw;


--
-- Name: TABLE temp_reading_2026_02; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_02 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_02 TO app_rw;


--
-- Name: TABLE temp_reading_2026_03; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_03 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_03 TO app_rw;


--
-- Name: TABLE temp_reading_2026_04; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_04 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_04 TO app_rw;


--
-- Name: TABLE temp_reading_2026_05; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_05 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_05 TO app_rw;


--
-- Name: TABLE temp_reading_2026_06; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_06 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_06 TO app_rw;


--
-- Name: TABLE temp_reading_2026_07; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_07 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_07 TO app_rw;


--
-- Name: TABLE temp_reading_2026_08; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_08 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_08 TO app_rw;


--
-- Name: TABLE temp_reading_2026_09; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_09 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_09 TO app_rw;


--
-- Name: TABLE temp_reading_2026_10; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_10 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_10 TO app_rw;


--
-- Name: TABLE temp_reading_2026_11; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.temp_reading_2026_11 TO bi_ro;
GRANT SELECT ON TABLE coldchain.temp_reading_2026_11 TO app_rw;


--
-- Name: TABLE v_silent_logger; Type: ACL; Schema: coldchain; Owner: stemline_owner
--

GRANT SELECT ON TABLE coldchain.v_silent_logger TO bi_ro;
GRANT SELECT ON TABLE coldchain.v_silent_logger TO app_rw;
GRANT SELECT ON TABLE coldchain.v_silent_logger TO coldchain_rw;


--
-- Name: TABLE edi_message; Type: ACL; Schema: etl; Owner: stemline_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE etl.edi_message TO etl_rw;


--
-- Name: SEQUENCE edi_message_edi_message_id_seq; Type: ACL; Schema: etl; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE etl.edi_message_edi_message_id_seq TO etl_rw;


--
-- Name: TABLE job_run; Type: ACL; Schema: etl; Owner: stemline_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE etl.job_run TO etl_rw;


--
-- Name: SEQUENCE job_run_job_run_id_seq; Type: ACL; Schema: etl; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE etl.job_run_job_run_id_seq TO etl_rw;


--
-- Name: TABLE box; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE inbound.box TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE inbound.box TO etl_rw;
GRANT SELECT ON TABLE inbound.box TO bi_ro;


--
-- Name: SEQUENCE box_box_id_seq; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE inbound.box_box_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE inbound.box_box_id_seq TO etl_rw;


--
-- Name: TABLE box_exceptions; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE inbound.box_exceptions TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE inbound.box_exceptions TO etl_rw;
GRANT SELECT ON TABLE inbound.box_exceptions TO bi_ro;


--
-- Name: SEQUENCE box_exceptions_box_exception_id_seq; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE inbound.box_exceptions_box_exception_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE inbound.box_exceptions_box_exception_id_seq TO etl_rw;


--
-- Name: TABLE customs_entry; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE inbound.customs_entry TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE inbound.customs_entry TO etl_rw;
GRANT SELECT ON TABLE inbound.customs_entry TO bi_ro;


--
-- Name: SEQUENCE customs_entry_customs_entry_id_seq; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE inbound.customs_entry_customs_entry_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE inbound.customs_entry_customs_entry_id_seq TO etl_rw;


--
-- Name: TABLE flight_arrival_tmp; Type: ACL; Schema: inbound; Owner: jrichards
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE inbound.flight_arrival_tmp TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE inbound.flight_arrival_tmp TO etl_rw;
GRANT SELECT ON TABLE inbound.flight_arrival_tmp TO bi_ro;
GRANT ALL ON TABLE inbound.flight_arrival_tmp TO PUBLIC;


--
-- Name: TABLE scan_event; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE inbound.scan_event TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE inbound.scan_event TO etl_rw;
GRANT SELECT ON TABLE inbound.scan_event TO bi_ro;


--
-- Name: SEQUENCE scan_event_scan_event_id_seq; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE inbound.scan_event_scan_event_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE inbound.scan_event_scan_event_id_seq TO etl_rw;


--
-- Name: TABLE shipment; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE inbound.shipment TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE inbound.shipment TO etl_rw;
GRANT SELECT ON TABLE inbound.shipment TO bi_ro;


--
-- Name: SEQUENCE shipment_shipment_id_seq; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE inbound.shipment_shipment_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE inbound.shipment_shipment_id_seq TO etl_rw;


--
-- Name: TABLE usda_inspection; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE inbound.usda_inspection TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE inbound.usda_inspection TO etl_rw;
GRANT SELECT ON TABLE inbound.usda_inspection TO bi_ro;


--
-- Name: SEQUENCE usda_inspection_usda_inspection_id_seq; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE inbound.usda_inspection_usda_inspection_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE inbound.usda_inspection_usda_inspection_id_seq TO etl_rw;


--
-- Name: TABLE v_exception_aging; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE inbound.v_exception_aging TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE inbound.v_exception_aging TO etl_rw;
GRANT SELECT ON TABLE inbound.v_exception_aging TO bi_ro;


--
-- Name: TABLE v_receiving_today; Type: ACL; Schema: inbound; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE inbound.v_receiving_today TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE inbound.v_receiving_today TO etl_rw;
GRANT SELECT ON TABLE inbound.v_receiving_today TO bi_ro;


--
-- Name: TABLE outbox; Type: ACL; Schema: notify; Owner: stemline_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE notify.outbox TO etl_rw;
GRANT SELECT,INSERT ON TABLE notify.outbox TO app_rw;


--
-- Name: SEQUENCE outbox_outbox_id_seq; Type: ACL; Schema: notify; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE notify.outbox_outbox_id_seq TO etl_rw;


--
-- Name: TABLE invoice; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.invoice TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.invoice TO etl_rw;
GRANT SELECT ON TABLE sales.invoice TO bi_ro;
GRANT UPDATE ON TABLE sales.invoice TO jrichards;


--
-- Name: TABLE sales_order; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.sales_order TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.sales_order TO etl_rw;
GRANT SELECT ON TABLE sales.sales_order TO bi_ro;


--
-- Name: TABLE v_invoice; Type: ACL; Schema: portal; Owner: stemline_owner
--

GRANT SELECT ON TABLE portal.v_invoice TO portal_ro;


--
-- Name: TABLE v_order_status; Type: ACL; Schema: portal; Owner: stemline_owner
--

GRANT SELECT ON TABLE portal.v_order_status TO portal_ro;


--
-- Name: TABLE "GrowerForecast"; Type: ACL; Schema: procure; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE procure."GrowerForecast" TO app_rw;
GRANT SELECT,INSERT,TRUNCATE,UPDATE ON TABLE procure."GrowerForecast" TO etl_rw;
GRANT SELECT ON TABLE procure."GrowerForecast" TO bi_ro;


--
-- Name: TABLE purchase_order; Type: ACL; Schema: procure; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE procure.purchase_order TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE procure.purchase_order TO etl_rw;
GRANT SELECT ON TABLE procure.purchase_order TO bi_ro;


--
-- Name: TABLE purchase_order_line; Type: ACL; Schema: procure; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE procure.purchase_order_line TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE procure.purchase_order_line TO etl_rw;
GRANT SELECT ON TABLE procure.purchase_order_line TO bi_ro;


--
-- Name: SEQUENCE purchase_order_line_purchase_order_line_id_seq; Type: ACL; Schema: procure; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE procure.purchase_order_line_purchase_order_line_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE procure.purchase_order_line_purchase_order_line_id_seq TO etl_rw;


--
-- Name: SEQUENCE purchase_order_purchase_order_id_seq; Type: ACL; Schema: procure; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE procure.purchase_order_purchase_order_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE procure.purchase_order_purchase_order_id_seq TO etl_rw;


--
-- Name: TABLE carrier; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.carrier TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE ref.carrier TO etl_rw;
GRANT SELECT ON TABLE ref.carrier TO bi_ro;


--
-- Name: TABLE country; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.country TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE ref.country TO etl_rw;
GRANT SELECT ON TABLE ref.country TO bi_ro;


--
-- Name: TABLE currency; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.currency TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE ref.currency TO etl_rw;
GRANT SELECT ON TABLE ref.currency TO bi_ro;


--
-- Name: TABLE fx_rate; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.fx_rate TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE ref.fx_rate TO etl_rw;
GRANT SELECT ON TABLE ref.fx_rate TO bi_ro;
GRANT ALL ON TABLE ref.fx_rate TO PUBLIC;


--
-- Name: SEQUENCE fx_rate_fx_rate_id_seq; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE ref.fx_rate_fx_rate_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE ref.fx_rate_fx_rate_id_seq TO etl_rw;


--
-- Name: TABLE grower; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.grower TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE ref.grower TO etl_rw;
GRANT SELECT ON TABLE ref.grower TO bi_ro;


--
-- Name: SEQUENCE grower_grower_id_seq; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE ref.grower_grower_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE ref.grower_grower_id_seq TO etl_rw;


--
-- Name: TABLE grower_merge; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.grower_merge TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE ref.grower_merge TO etl_rw;
GRANT SELECT ON TABLE ref.grower_merge TO bi_ro;


--
-- Name: TABLE site; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.site TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE ref.site TO etl_rw;
GRANT SELECT ON TABLE ref.site TO bi_ro;


--
-- Name: TABLE variety; Type: ACL; Schema: ref; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE ref.variety TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE ref.variety TO etl_rw;
GRANT SELECT ON TABLE ref.variety TO bi_ro;


--
-- Name: TABLE claim; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.claim TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.claim TO etl_rw;
GRANT SELECT ON TABLE sales.claim TO bi_ro;


--
-- Name: SEQUENCE claim_claim_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.claim_claim_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.claim_claim_id_seq TO etl_rw;


--
-- Name: TABLE claim_photo; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.claim_photo TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.claim_photo TO etl_rw;


--
-- Name: SEQUENCE claim_photo_claim_photo_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.claim_photo_claim_photo_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.claim_photo_claim_photo_id_seq TO etl_rw;


--
-- Name: TABLE customer; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.customer TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.customer TO etl_rw;
GRANT SELECT ON TABLE sales.customer TO bi_ro;


--
-- Name: TABLE customer_contact; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.customer_contact TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.customer_contact TO etl_rw;
GRANT SELECT ON TABLE sales.customer_contact TO cgordon;


--
-- Name: SEQUENCE customer_contact_customer_contact_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.customer_contact_customer_contact_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.customer_contact_customer_contact_id_seq TO etl_rw;


--
-- Name: SEQUENCE customer_customer_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.customer_customer_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.customer_customer_id_seq TO etl_rw;


--
-- Name: SEQUENCE invoice_invoice_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.invoice_invoice_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.invoice_invoice_id_seq TO etl_rw;


--
-- Name: TABLE invoice_line; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.invoice_line TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.invoice_line TO etl_rw;
GRANT SELECT ON TABLE sales.invoice_line TO bi_ro;


--
-- Name: SEQUENCE invoice_line_invoice_line_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.invoice_line_invoice_line_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.invoice_line_invoice_line_id_seq TO etl_rw;


--
-- Name: TABLE mv_daily_sales; Type: ACL; Schema: sales; Owner: jrichards
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.mv_daily_sales TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.mv_daily_sales TO etl_rw;
GRANT SELECT ON TABLE sales.mv_daily_sales TO bi_ro;


--
-- Name: TABLE order_line; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.order_line TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.order_line TO etl_rw;
GRANT SELECT ON TABLE sales.order_line TO bi_ro;


--
-- Name: SEQUENCE order_line_order_line_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.order_line_order_line_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.order_line_order_line_id_seq TO etl_rw;


--
-- Name: TABLE price_list; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.price_list TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.price_list TO etl_rw;


--
-- Name: TABLE price_list_item; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.price_list_item TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.price_list_item TO etl_rw;


--
-- Name: SEQUENCE price_list_item_price_list_item_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.price_list_item_price_list_item_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.price_list_item_price_list_item_id_seq TO etl_rw;


--
-- Name: SEQUENCE price_list_price_list_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.price_list_price_list_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.price_list_price_list_id_seq TO etl_rw;


--
-- Name: SEQUENCE sales_order_sales_order_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.sales_order_sales_order_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.sales_order_sales_order_id_seq TO etl_rw;


--
-- Name: TABLE standing_allocation; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.standing_allocation TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.standing_allocation TO etl_rw;


--
-- Name: SEQUENCE standing_allocation_standing_allocation_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.standing_allocation_standing_allocation_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.standing_allocation_standing_allocation_id_seq TO etl_rw;


--
-- Name: TABLE standing_order; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.standing_order TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.standing_order TO etl_rw;


--
-- Name: SEQUENCE standing_order_standing_order_id_seq; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales.standing_order_standing_order_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.standing_order_standing_order_id_seq TO etl_rw;


--
-- Name: TABLE "tblCreditMemo"; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales."tblCreditMemo" TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales."tblCreditMemo" TO etl_rw;
GRANT SELECT ON TABLE sales."tblCreditMemo" TO bi_ro;


--
-- Name: SEQUENCE "tblCreditMemo_credit_memo_id_seq"; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT USAGE ON SEQUENCE sales."tblCreditMemo_credit_memo_id_seq" TO app_rw;
GRANT USAGE ON SEQUENCE sales."tblCreditMemo_credit_memo_id_seq" TO etl_rw;


--
-- Name: TABLE v_invoice_margin; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales.v_invoice_margin TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales.v_invoice_margin TO etl_rw;
GRANT SELECT ON TABLE sales.v_invoice_margin TO bi_ro;


--
-- Name: TABLE "vwOpenOrders"; Type: ACL; Schema: sales; Owner: stemline_owner
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE sales."vwOpenOrders" TO app_rw;
GRANT SELECT,INSERT,UPDATE ON TABLE sales."vwOpenOrders" TO etl_rw;
GRANT SELECT ON TABLE sales."vwOpenOrders" TO bi_ro;


--
-- PostgreSQL database dump complete
--


