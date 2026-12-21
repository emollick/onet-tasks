--
-- PostgreSQL database dump
--

\restrict TZbqsjA3YsB9UbuXuwcOy8sc2PTWcQStmjAS3yQXU5aT4V5Xdwo6OOpX8PaYqgf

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
-- Name: account; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA account;


ALTER SCHEMA account OWNER TO rpt_owner;

--
-- Name: billing; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA billing;


ALTER SCHEMA billing OWNER TO rpt_owner;

--
-- Name: enforcement; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA enforcement;


ALTER SCHEMA enforcement OWNER TO rpt_owner;

--
-- Name: interop; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA interop;


ALTER SCHEMA interop OWNER TO rpt_owner;

--
-- Name: roadside; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA roadside;


ALTER SCHEMA roadside OWNER TO rpt_owner;

--
-- Name: rpt; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA rpt;


ALTER SCHEMA rpt OWNER TO rpt_owner;

--
-- Name: toll; Type: SCHEMA; Schema: -; Owner: rpt_owner
--

CREATE SCHEMA toll;


ALTER SCHEMA toll OWNER TO rpt_owner;

--
-- Name: trip_key; Type: DOMAIN; Schema: toll; Owner: rpt_owner
--

CREATE DOMAIN toll.trip_key AS integer;


ALTER DOMAIN toll.trip_key OWNER TO rpt_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: account; Type: TABLE; Schema: account; Owner: rpt_owner
--

CREATE TABLE account.account (
    account_id bigint NOT NULL,
    account_no character varying(14) NOT NULL,
    account_kind character(1) NOT NULL,
    status character(1) NOT NULL,
    balance_cents bigint NOT NULL,
    low_balance_cents integer NOT NULL,
    opened_on date NOT NULL,
    closed_on date,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE account.account OWNER TO rpt_owner;

--
-- Name: dispute_item; Type: TABLE; Schema: billing; Owner: rpt_owner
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


ALTER TABLE billing.dispute_item OWNER TO rpt_owner;

--
-- Name: invoice; Type: TABLE; Schema: billing; Owner: rpt_owner
--

CREATE TABLE billing.invoice (
    invoice_id bigint NOT NULL,
    account_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    cycle_id integer,
    issued_on date,
    due_on date,
    total_cents bigint NOT NULL,
    status character(1) NOT NULL
);


ALTER TABLE billing.invoice OWNER TO rpt_owner;

--
-- Name: invoice_line; Type: TABLE; Schema: billing; Owner: rpt_owner
--

CREATE TABLE billing.invoice_line (
    invoice_line_id integer NOT NULL,
    invoice_id bigint NOT NULL,
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    line_kind character(1) NOT NULL,
    amount_cents integer NOT NULL,
    fee_code character varying(12),
    line_status character(1) NOT NULL,
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE billing.invoice_line OWNER TO rpt_owner;

--
-- Name: line_credit; Type: TABLE; Schema: billing; Owner: rpt_owner
--

CREATE TABLE billing.line_credit (
    credit_id integer NOT NULL,
    invoice_line_id integer NOT NULL,
    credit_cents integer NOT NULL,
    reason_code character varying(8),
    issued_by character varying(40),
    issued_at timestamp with time zone NOT NULL
);


ALTER TABLE billing.line_credit OWNER TO rpt_owner;

--
-- Name: violation_case; Type: TABLE; Schema: enforcement; Owner: rpt_owner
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


ALTER TABLE enforcement.violation_case OWNER TO rpt_owner;

--
-- Name: away_trip; Type: TABLE; Schema: interop; Owner: rpt_owner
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


ALTER TABLE interop.away_trip OWNER TO rpt_owner;

--
-- Name: lane; Type: TABLE; Schema: roadside; Owner: rpt_owner
--

CREATE TABLE roadside.lane (
    lane_id integer NOT NULL,
    plaza_id smallint NOT NULL,
    lane_no smallint NOT NULL,
    lane_kind character varying(10) NOT NULL,
    firmware character varying(20),
    in_service boolean NOT NULL
);


ALTER TABLE roadside.lane OWNER TO rpt_owner;

--
-- Name: plaza; Type: TABLE; Schema: roadside; Owner: rpt_owner
--

CREATE TABLE roadside.plaza (
    plaza_id smallint NOT NULL,
    name character varying(60) NOT NULL,
    roadway character varying(20) NOT NULL,
    direction character(2),
    opened_on date
);


ALTER TABLE roadside.plaza OWNER TO rpt_owner;

--
-- Name: board_snapshot; Type: TABLE; Schema: rpt; Owner: rpt_owner
--

CREATE TABLE rpt.board_snapshot (
    snapshot_month date NOT NULL,
    metric character varying(40) NOT NULL,
    value numeric
);


ALTER TABLE rpt.board_snapshot OWNER TO rpt_owner;

--
-- Name: trip; Type: TABLE; Schema: toll; Owner: rpt_owner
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
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
)
PARTITION BY RANGE (trip_date);


ALTER TABLE toll.trip OWNER TO rpt_owner;

--
-- Name: mv_daily_revenue; Type: MATERIALIZED VIEW; Schema: rpt; Owner: rpt_owner
--

CREATE MATERIALIZED VIEW rpt.mv_daily_revenue AS
 SELECT trip_date,
    plaza_id,
    payment_kind,
    count(*) AS trips,
    sum(fare_cents) AS fares_cents,
    max(trip_id) AS high_trip
   FROM toll.trip
  GROUP BY trip_date, plaza_id, payment_kind
  WITH NO DATA;


ALTER MATERIALIZED VIEW rpt.mv_daily_revenue OWNER TO rpt_owner;

--
-- Name: target; Type: TABLE; Schema: rpt; Owner: rpt_owner
--

CREATE TABLE rpt.target (
    metric character varying(40) NOT NULL,
    fiscal_year smallint NOT NULL,
    value numeric
);


ALTER TABLE rpt.target OWNER TO rpt_owner;

--
-- Name: trip_flag; Type: TABLE; Schema: rpt; Owner: rpt_owner
--

CREATE TABLE rpt.trip_flag (
    flag_id bigint NOT NULL,
    trip_id integer NOT NULL,
    flag character varying(20) NOT NULL,
    flagged_by character varying(40),
    flagged_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE rpt.trip_flag OWNER TO rpt_owner;

--
-- Name: TABLE trip_flag; Type: COMMENT; Schema: rpt; Owner: rpt_owner
--

COMMENT ON TABLE rpt.trip_flag IS 'Analyst mark-ups. Local to reporting, not replicated.';


--
-- Name: trip_flag_flag_id_seq; Type: SEQUENCE; Schema: rpt; Owner: rpt_owner
--

CREATE SEQUENCE rpt.trip_flag_flag_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE rpt.trip_flag_flag_id_seq OWNER TO rpt_owner;

--
-- Name: trip_flag_flag_id_seq; Type: SEQUENCE OWNED BY; Schema: rpt; Owner: rpt_owner
--

ALTER SEQUENCE rpt.trip_flag_flag_id_seq OWNED BY rpt.trip_flag.flag_id;


--
-- Name: v_dispute_rate; Type: VIEW; Schema: rpt; Owner: rpt_owner
--

CREATE VIEW rpt.v_dispute_rate AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS disputed
   FROM (billing.dispute_item d
     JOIN toll.trip t ON ((t.trip_id = d.source_txn)))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);


ALTER VIEW rpt.v_dispute_rate OWNER TO rpt_owner;

--
-- Name: v_leakage; Type: VIEW; Schema: rpt; Owner: rpt_owner
--

CREATE VIEW rpt.v_leakage AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS trips,
    count(l.invoice_line_id) AS billed
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date))))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);


ALTER VIEW rpt.v_leakage OWNER TO rpt_owner;

--
-- Name: v_trip_detail; Type: VIEW; Schema: rpt; Owner: rpt_owner
--

CREATE VIEW rpt.v_trip_detail AS
 SELECT t.trip_id,
    t.trip_date,
    p.name AS plaza,
    t.fare_cents,
    t.trip_status,
    f.flag
   FROM ((toll.trip t
     JOIN roadside.plaza p USING (plaza_id))
     LEFT JOIN rpt.trip_flag f USING (trip_id));


ALTER VIEW rpt.v_trip_detail OWNER TO rpt_owner;

--
-- Name: trip_adjustment; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_adjustment (
    adjustment_id integer NOT NULL,
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    reason_code character varying(8) NOT NULL,
    old_fare_cents integer NOT NULL,
    new_fare_cents integer NOT NULL,
    adjusted_by character varying(40) NOT NULL,
    adjusted_at timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_adjustment OWNER TO rpt_owner;

--
-- Name: trip_y2019m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m01 OWNER TO rpt_owner;

--
-- Name: trip_y2019m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m02 OWNER TO rpt_owner;

--
-- Name: trip_y2019m03; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m03 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m03 OWNER TO rpt_owner;

--
-- Name: trip_y2019m04; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m04 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m04 OWNER TO rpt_owner;

--
-- Name: trip_y2019m05; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m05 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m05 OWNER TO rpt_owner;

--
-- Name: trip_y2019m06; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m06 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m06 OWNER TO rpt_owner;

--
-- Name: trip_y2019m07; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m07 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m07 OWNER TO rpt_owner;

--
-- Name: trip_y2019m08; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m08 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m08 OWNER TO rpt_owner;

--
-- Name: trip_y2019m09; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m09 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m09 OWNER TO rpt_owner;

--
-- Name: trip_y2019m10; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m10 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m10 OWNER TO rpt_owner;

--
-- Name: trip_y2019m11; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m11 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m11 OWNER TO rpt_owner;

--
-- Name: trip_y2019m12; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2019m12 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2019m12 OWNER TO rpt_owner;

--
-- Name: trip_y2020m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m01 OWNER TO rpt_owner;

--
-- Name: trip_y2020m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m02 OWNER TO rpt_owner;

--
-- Name: trip_y2020m03; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m03 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m03 OWNER TO rpt_owner;

--
-- Name: trip_y2020m04; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m04 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m04 OWNER TO rpt_owner;

--
-- Name: trip_y2020m05; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m05 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m05 OWNER TO rpt_owner;

--
-- Name: trip_y2020m06; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m06 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m06 OWNER TO rpt_owner;

--
-- Name: trip_y2020m07; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m07 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m07 OWNER TO rpt_owner;

--
-- Name: trip_y2020m08; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m08 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m08 OWNER TO rpt_owner;

--
-- Name: trip_y2020m09; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m09 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m09 OWNER TO rpt_owner;

--
-- Name: trip_y2020m10; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m10 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m10 OWNER TO rpt_owner;

--
-- Name: trip_y2020m11; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m11 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m11 OWNER TO rpt_owner;

--
-- Name: trip_y2020m12; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2020m12 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2020m12 OWNER TO rpt_owner;

--
-- Name: trip_y2021m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m01 OWNER TO rpt_owner;

--
-- Name: trip_y2021m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m02 OWNER TO rpt_owner;

--
-- Name: trip_y2021m03; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m03 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m03 OWNER TO rpt_owner;

--
-- Name: trip_y2021m04; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m04 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m04 OWNER TO rpt_owner;

--
-- Name: trip_y2021m05; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m05 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m05 OWNER TO rpt_owner;

--
-- Name: trip_y2021m06; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m06 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m06 OWNER TO rpt_owner;

--
-- Name: trip_y2021m07; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m07 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m07 OWNER TO rpt_owner;

--
-- Name: trip_y2021m08; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m08 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m08 OWNER TO rpt_owner;

--
-- Name: trip_y2021m09; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m09 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m09 OWNER TO rpt_owner;

--
-- Name: trip_y2021m10; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m10 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m10 OWNER TO rpt_owner;

--
-- Name: trip_y2021m11; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m11 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m11 OWNER TO rpt_owner;

--
-- Name: trip_y2021m12; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2021m12 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2021m12 OWNER TO rpt_owner;

--
-- Name: trip_y2022m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m01 OWNER TO rpt_owner;

--
-- Name: trip_y2022m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m02 OWNER TO rpt_owner;

--
-- Name: trip_y2022m03; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m03 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m03 OWNER TO rpt_owner;

--
-- Name: trip_y2022m04; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m04 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m04 OWNER TO rpt_owner;

--
-- Name: trip_y2022m05; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m05 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m05 OWNER TO rpt_owner;

--
-- Name: trip_y2022m06; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m06 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m06 OWNER TO rpt_owner;

--
-- Name: trip_y2022m07; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m07 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m07 OWNER TO rpt_owner;

--
-- Name: trip_y2022m08; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m08 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m08 OWNER TO rpt_owner;

--
-- Name: trip_y2022m09; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m09 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m09 OWNER TO rpt_owner;

--
-- Name: trip_y2022m10; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m10 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m10 OWNER TO rpt_owner;

--
-- Name: trip_y2022m11; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m11 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m11 OWNER TO rpt_owner;

--
-- Name: trip_y2022m12; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2022m12 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2022m12 OWNER TO rpt_owner;

--
-- Name: trip_y2023m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m01 OWNER TO rpt_owner;

--
-- Name: trip_y2023m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m02 OWNER TO rpt_owner;

--
-- Name: trip_y2023m03; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m03 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m03 OWNER TO rpt_owner;

--
-- Name: trip_y2023m04; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m04 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m04 OWNER TO rpt_owner;

--
-- Name: trip_y2023m05; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m05 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m05 OWNER TO rpt_owner;

--
-- Name: trip_y2023m06; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m06 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m06 OWNER TO rpt_owner;

--
-- Name: trip_y2023m07; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m07 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m07 OWNER TO rpt_owner;

--
-- Name: trip_y2023m08; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m08 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m08 OWNER TO rpt_owner;

--
-- Name: trip_y2023m09; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m09 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m09 OWNER TO rpt_owner;

--
-- Name: trip_y2023m10; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m10 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m10 OWNER TO rpt_owner;

--
-- Name: trip_y2023m11; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m11 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m11 OWNER TO rpt_owner;

--
-- Name: trip_y2023m12; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2023m12 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2023m12 OWNER TO rpt_owner;

--
-- Name: trip_y2024m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m01 OWNER TO rpt_owner;

--
-- Name: trip_y2024m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m02 OWNER TO rpt_owner;

--
-- Name: trip_y2024m03; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m03 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m03 OWNER TO rpt_owner;

--
-- Name: trip_y2024m04; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m04 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m04 OWNER TO rpt_owner;

--
-- Name: trip_y2024m05; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m05 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m05 OWNER TO rpt_owner;

--
-- Name: trip_y2024m06; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m06 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m06 OWNER TO rpt_owner;

--
-- Name: trip_y2024m07; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m07 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m07 OWNER TO rpt_owner;

--
-- Name: trip_y2024m08; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m08 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m08 OWNER TO rpt_owner;

--
-- Name: trip_y2024m09; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m09 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m09 OWNER TO rpt_owner;

--
-- Name: trip_y2024m10; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m10 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m10 OWNER TO rpt_owner;

--
-- Name: trip_y2024m11; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m11 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m11 OWNER TO rpt_owner;

--
-- Name: trip_y2024m12; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2024m12 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2024m12 OWNER TO rpt_owner;

--
-- Name: trip_y2025m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m01 OWNER TO rpt_owner;

--
-- Name: trip_y2025m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m02 OWNER TO rpt_owner;

--
-- Name: trip_y2025m03; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m03 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m03 OWNER TO rpt_owner;

--
-- Name: trip_y2025m04; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m04 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m04 OWNER TO rpt_owner;

--
-- Name: trip_y2025m05; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m05 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m05 OWNER TO rpt_owner;

--
-- Name: trip_y2025m06; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m06 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m06 OWNER TO rpt_owner;

--
-- Name: trip_y2025m07; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m07 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m07 OWNER TO rpt_owner;

--
-- Name: trip_y2025m08; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m08 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m08 OWNER TO rpt_owner;

--
-- Name: trip_y2025m09; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m09 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m09 OWNER TO rpt_owner;

--
-- Name: trip_y2025m10; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m10 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m10 OWNER TO rpt_owner;

--
-- Name: trip_y2025m11; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m11 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m11 OWNER TO rpt_owner;

--
-- Name: trip_y2025m12; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2025m12 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2025m12 OWNER TO rpt_owner;

--
-- Name: trip_y2026m01; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m01 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m01 OWNER TO rpt_owner;

--
-- Name: trip_y2026m02; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m02 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m02 OWNER TO rpt_owner;

--
-- Name: trip_y2026m03; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m03 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m03 OWNER TO rpt_owner;

--
-- Name: trip_y2026m04; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m04 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m04 OWNER TO rpt_owner;

--
-- Name: trip_y2026m05; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m05 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m05 OWNER TO rpt_owner;

--
-- Name: trip_y2026m06; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m06 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m06 OWNER TO rpt_owner;

--
-- Name: trip_y2026m07; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m07 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m07 OWNER TO rpt_owner;

--
-- Name: trip_y2026m08; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m08 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m08 OWNER TO rpt_owner;

--
-- Name: trip_y2026m09; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m09 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m09 OWNER TO rpt_owner;

--
-- Name: trip_y2026m10; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m10 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m10 OWNER TO rpt_owner;

--
-- Name: trip_y2026m11; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m11 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m11 OWNER TO rpt_owner;

--
-- Name: trip_y2026m12; Type: TABLE; Schema: toll; Owner: rpt_owner
--

CREATE TABLE toll.trip_y2026m12 (
    trip_id integer NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone NOT NULL,
    last_modified timestamp with time zone NOT NULL
);


ALTER TABLE toll.trip_y2026m12 OWNER TO rpt_owner;

--
-- Name: trip_y2019m01; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m01 FOR VALUES FROM ('2019-01-01') TO ('2019-02-01');


--
-- Name: trip_y2019m02; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m02 FOR VALUES FROM ('2019-02-01') TO ('2019-03-01');


--
-- Name: trip_y2019m03; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m03 FOR VALUES FROM ('2019-03-01') TO ('2019-04-01');


--
-- Name: trip_y2019m04; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m04 FOR VALUES FROM ('2019-04-01') TO ('2019-05-01');


--
-- Name: trip_y2019m05; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m05 FOR VALUES FROM ('2019-05-01') TO ('2019-06-01');


--
-- Name: trip_y2019m06; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m06 FOR VALUES FROM ('2019-06-01') TO ('2019-07-01');


--
-- Name: trip_y2019m07; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m07 FOR VALUES FROM ('2019-07-01') TO ('2019-08-01');


--
-- Name: trip_y2019m08; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m08 FOR VALUES FROM ('2019-08-01') TO ('2019-09-01');


--
-- Name: trip_y2019m09; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m09 FOR VALUES FROM ('2019-09-01') TO ('2019-10-01');


--
-- Name: trip_y2019m10; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m10 FOR VALUES FROM ('2019-10-01') TO ('2019-11-01');


--
-- Name: trip_y2019m11; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m11 FOR VALUES FROM ('2019-11-01') TO ('2019-12-01');


--
-- Name: trip_y2019m12; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2019m12 FOR VALUES FROM ('2019-12-01') TO ('2020-01-01');


--
-- Name: trip_y2020m01; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m01 FOR VALUES FROM ('2020-01-01') TO ('2020-02-01');


--
-- Name: trip_y2020m02; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m02 FOR VALUES FROM ('2020-02-01') TO ('2020-03-01');


--
-- Name: trip_y2020m03; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m03 FOR VALUES FROM ('2020-03-01') TO ('2020-04-01');


--
-- Name: trip_y2020m04; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m04 FOR VALUES FROM ('2020-04-01') TO ('2020-05-01');


--
-- Name: trip_y2020m05; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m05 FOR VALUES FROM ('2020-05-01') TO ('2020-06-01');


--
-- Name: trip_y2020m06; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m06 FOR VALUES FROM ('2020-06-01') TO ('2020-07-01');


--
-- Name: trip_y2020m07; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m07 FOR VALUES FROM ('2020-07-01') TO ('2020-08-01');


--
-- Name: trip_y2020m08; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m08 FOR VALUES FROM ('2020-08-01') TO ('2020-09-01');


--
-- Name: trip_y2020m09; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m09 FOR VALUES FROM ('2020-09-01') TO ('2020-10-01');


--
-- Name: trip_y2020m10; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m10 FOR VALUES FROM ('2020-10-01') TO ('2020-11-01');


--
-- Name: trip_y2020m11; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m11 FOR VALUES FROM ('2020-11-01') TO ('2020-12-01');


--
-- Name: trip_y2020m12; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2020m12 FOR VALUES FROM ('2020-12-01') TO ('2021-01-01');


--
-- Name: trip_y2021m01; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m01 FOR VALUES FROM ('2021-01-01') TO ('2021-02-01');


--
-- Name: trip_y2021m02; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m02 FOR VALUES FROM ('2021-02-01') TO ('2021-03-01');


--
-- Name: trip_y2021m03; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m03 FOR VALUES FROM ('2021-03-01') TO ('2021-04-01');


--
-- Name: trip_y2021m04; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m04 FOR VALUES FROM ('2021-04-01') TO ('2021-05-01');


--
-- Name: trip_y2021m05; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m05 FOR VALUES FROM ('2021-05-01') TO ('2021-06-01');


--
-- Name: trip_y2021m06; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m06 FOR VALUES FROM ('2021-06-01') TO ('2021-07-01');


--
-- Name: trip_y2021m07; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m07 FOR VALUES FROM ('2021-07-01') TO ('2021-08-01');


--
-- Name: trip_y2021m08; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m08 FOR VALUES FROM ('2021-08-01') TO ('2021-09-01');


--
-- Name: trip_y2021m09; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m09 FOR VALUES FROM ('2021-09-01') TO ('2021-10-01');


--
-- Name: trip_y2021m10; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m10 FOR VALUES FROM ('2021-10-01') TO ('2021-11-01');


--
-- Name: trip_y2021m11; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m11 FOR VALUES FROM ('2021-11-01') TO ('2021-12-01');


--
-- Name: trip_y2021m12; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2021m12 FOR VALUES FROM ('2021-12-01') TO ('2022-01-01');


--
-- Name: trip_y2022m01; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m01 FOR VALUES FROM ('2022-01-01') TO ('2022-02-01');


--
-- Name: trip_y2022m02; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m02 FOR VALUES FROM ('2022-02-01') TO ('2022-03-01');


--
-- Name: trip_y2022m03; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m03 FOR VALUES FROM ('2022-03-01') TO ('2022-04-01');


--
-- Name: trip_y2022m04; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m04 FOR VALUES FROM ('2022-04-01') TO ('2022-05-01');


--
-- Name: trip_y2022m05; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m05 FOR VALUES FROM ('2022-05-01') TO ('2022-06-01');


--
-- Name: trip_y2022m06; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m06 FOR VALUES FROM ('2022-06-01') TO ('2022-07-01');


--
-- Name: trip_y2022m07; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m07 FOR VALUES FROM ('2022-07-01') TO ('2022-08-01');


--
-- Name: trip_y2022m08; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m08 FOR VALUES FROM ('2022-08-01') TO ('2022-09-01');


--
-- Name: trip_y2022m09; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m09 FOR VALUES FROM ('2022-09-01') TO ('2022-10-01');


--
-- Name: trip_y2022m10; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m10 FOR VALUES FROM ('2022-10-01') TO ('2022-11-01');


--
-- Name: trip_y2022m11; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m11 FOR VALUES FROM ('2022-11-01') TO ('2022-12-01');


--
-- Name: trip_y2022m12; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2022m12 FOR VALUES FROM ('2022-12-01') TO ('2023-01-01');


--
-- Name: trip_y2023m01; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m01 FOR VALUES FROM ('2023-01-01') TO ('2023-02-01');


--
-- Name: trip_y2023m02; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m02 FOR VALUES FROM ('2023-02-01') TO ('2023-03-01');


--
-- Name: trip_y2023m03; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m03 FOR VALUES FROM ('2023-03-01') TO ('2023-04-01');


--
-- Name: trip_y2023m04; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m04 FOR VALUES FROM ('2023-04-01') TO ('2023-05-01');


--
-- Name: trip_y2023m05; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m05 FOR VALUES FROM ('2023-05-01') TO ('2023-06-01');


--
-- Name: trip_y2023m06; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m06 FOR VALUES FROM ('2023-06-01') TO ('2023-07-01');


--
-- Name: trip_y2023m07; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m07 FOR VALUES FROM ('2023-07-01') TO ('2023-08-01');


--
-- Name: trip_y2023m08; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m08 FOR VALUES FROM ('2023-08-01') TO ('2023-09-01');


--
-- Name: trip_y2023m09; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m09 FOR VALUES FROM ('2023-09-01') TO ('2023-10-01');


--
-- Name: trip_y2023m10; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m10 FOR VALUES FROM ('2023-10-01') TO ('2023-11-01');


--
-- Name: trip_y2023m11; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m11 FOR VALUES FROM ('2023-11-01') TO ('2023-12-01');


--
-- Name: trip_y2023m12; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2023m12 FOR VALUES FROM ('2023-12-01') TO ('2024-01-01');


--
-- Name: trip_y2024m01; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m01 FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');


--
-- Name: trip_y2024m02; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m02 FOR VALUES FROM ('2024-02-01') TO ('2024-03-01');


--
-- Name: trip_y2024m03; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m03 FOR VALUES FROM ('2024-03-01') TO ('2024-04-01');


--
-- Name: trip_y2024m04; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m04 FOR VALUES FROM ('2024-04-01') TO ('2024-05-01');


--
-- Name: trip_y2024m05; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m05 FOR VALUES FROM ('2024-05-01') TO ('2024-06-01');


--
-- Name: trip_y2024m06; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m06 FOR VALUES FROM ('2024-06-01') TO ('2024-07-01');


--
-- Name: trip_y2024m07; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m07 FOR VALUES FROM ('2024-07-01') TO ('2024-08-01');


--
-- Name: trip_y2024m08; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m08 FOR VALUES FROM ('2024-08-01') TO ('2024-09-01');


--
-- Name: trip_y2024m09; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m09 FOR VALUES FROM ('2024-09-01') TO ('2024-10-01');


--
-- Name: trip_y2024m10; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m10 FOR VALUES FROM ('2024-10-01') TO ('2024-11-01');


--
-- Name: trip_y2024m11; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m11 FOR VALUES FROM ('2024-11-01') TO ('2024-12-01');


--
-- Name: trip_y2024m12; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2024m12 FOR VALUES FROM ('2024-12-01') TO ('2025-01-01');


--
-- Name: trip_y2025m01; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m01 FOR VALUES FROM ('2025-01-01') TO ('2025-02-01');


--
-- Name: trip_y2025m02; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m02 FOR VALUES FROM ('2025-02-01') TO ('2025-03-01');


--
-- Name: trip_y2025m03; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m03 FOR VALUES FROM ('2025-03-01') TO ('2025-04-01');


--
-- Name: trip_y2025m04; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m04 FOR VALUES FROM ('2025-04-01') TO ('2025-05-01');


--
-- Name: trip_y2025m05; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m05 FOR VALUES FROM ('2025-05-01') TO ('2025-06-01');


--
-- Name: trip_y2025m06; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m06 FOR VALUES FROM ('2025-06-01') TO ('2025-07-01');


--
-- Name: trip_y2025m07; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m07 FOR VALUES FROM ('2025-07-01') TO ('2025-08-01');


--
-- Name: trip_y2025m08; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m08 FOR VALUES FROM ('2025-08-01') TO ('2025-09-01');


--
-- Name: trip_y2025m09; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m09 FOR VALUES FROM ('2025-09-01') TO ('2025-10-01');


--
-- Name: trip_y2025m10; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m10 FOR VALUES FROM ('2025-10-01') TO ('2025-11-01');


--
-- Name: trip_y2025m11; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m11 FOR VALUES FROM ('2025-11-01') TO ('2025-12-01');


--
-- Name: trip_y2025m12; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2025m12 FOR VALUES FROM ('2025-12-01') TO ('2026-01-01');


--
-- Name: trip_y2026m01; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m01 FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');


--
-- Name: trip_y2026m02; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m02 FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');


--
-- Name: trip_y2026m03; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m03 FOR VALUES FROM ('2026-03-01') TO ('2026-04-01');


--
-- Name: trip_y2026m04; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m04 FOR VALUES FROM ('2026-04-01') TO ('2026-05-01');


--
-- Name: trip_y2026m05; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m05 FOR VALUES FROM ('2026-05-01') TO ('2026-06-01');


--
-- Name: trip_y2026m06; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m06 FOR VALUES FROM ('2026-06-01') TO ('2026-07-01');


--
-- Name: trip_y2026m07; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m07 FOR VALUES FROM ('2026-07-01') TO ('2026-08-01');


--
-- Name: trip_y2026m08; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m08 FOR VALUES FROM ('2026-08-01') TO ('2026-09-01');


--
-- Name: trip_y2026m09; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m09 FOR VALUES FROM ('2026-09-01') TO ('2026-10-01');


--
-- Name: trip_y2026m10; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m10 FOR VALUES FROM ('2026-10-01') TO ('2026-11-01');


--
-- Name: trip_y2026m11; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m11 FOR VALUES FROM ('2026-11-01') TO ('2026-12-01');


--
-- Name: trip_y2026m12; Type: TABLE ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip ATTACH PARTITION toll.trip_y2026m12 FOR VALUES FROM ('2026-12-01') TO ('2027-01-01');


--
-- Name: trip_flag flag_id; Type: DEFAULT; Schema: rpt; Owner: rpt_owner
--

ALTER TABLE ONLY rpt.trip_flag ALTER COLUMN flag_id SET DEFAULT nextval('rpt.trip_flag_flag_id_seq'::regclass);


--
-- Name: account account_pkey; Type: CONSTRAINT; Schema: account; Owner: rpt_owner
--

ALTER TABLE ONLY account.account
    ADD CONSTRAINT account_pkey PRIMARY KEY (account_id);


--
-- Name: dispute_item dispute_item_pkey; Type: CONSTRAINT; Schema: billing; Owner: rpt_owner
--

ALTER TABLE ONLY billing.dispute_item
    ADD CONSTRAINT dispute_item_pkey PRIMARY KEY (dispute_item_id);


--
-- Name: invoice_line invoice_line_pkey; Type: CONSTRAINT; Schema: billing; Owner: rpt_owner
--

ALTER TABLE ONLY billing.invoice_line
    ADD CONSTRAINT invoice_line_pkey PRIMARY KEY (invoice_line_id);


--
-- Name: invoice invoice_pkey; Type: CONSTRAINT; Schema: billing; Owner: rpt_owner
--

ALTER TABLE ONLY billing.invoice
    ADD CONSTRAINT invoice_pkey PRIMARY KEY (invoice_id);


--
-- Name: line_credit line_credit_pkey; Type: CONSTRAINT; Schema: billing; Owner: rpt_owner
--

ALTER TABLE ONLY billing.line_credit
    ADD CONSTRAINT line_credit_pkey PRIMARY KEY (credit_id);


--
-- Name: violation_case violation_case_pkey; Type: CONSTRAINT; Schema: enforcement; Owner: rpt_owner
--

ALTER TABLE ONLY enforcement.violation_case
    ADD CONSTRAINT violation_case_pkey PRIMARY KEY (case_id);


--
-- Name: away_trip away_trip_pkey; Type: CONSTRAINT; Schema: interop; Owner: rpt_owner
--

ALTER TABLE ONLY interop.away_trip
    ADD CONSTRAINT away_trip_pkey PRIMARY KEY (away_trip_id);


--
-- Name: lane lane_pkey; Type: CONSTRAINT; Schema: roadside; Owner: rpt_owner
--

ALTER TABLE ONLY roadside.lane
    ADD CONSTRAINT lane_pkey PRIMARY KEY (lane_id);


--
-- Name: plaza plaza_pkey; Type: CONSTRAINT; Schema: roadside; Owner: rpt_owner
--

ALTER TABLE ONLY roadside.plaza
    ADD CONSTRAINT plaza_pkey PRIMARY KEY (plaza_id);


--
-- Name: board_snapshot board_snapshot_pkey; Type: CONSTRAINT; Schema: rpt; Owner: rpt_owner
--

ALTER TABLE ONLY rpt.board_snapshot
    ADD CONSTRAINT board_snapshot_pkey PRIMARY KEY (snapshot_month, metric);


--
-- Name: target target_pkey; Type: CONSTRAINT; Schema: rpt; Owner: rpt_owner
--

ALTER TABLE ONLY rpt.target
    ADD CONSTRAINT target_pkey PRIMARY KEY (metric, fiscal_year);


--
-- Name: trip_flag trip_flag_pkey; Type: CONSTRAINT; Schema: rpt; Owner: rpt_owner
--

ALTER TABLE ONLY rpt.trip_flag
    ADD CONSTRAINT trip_flag_pkey PRIMARY KEY (flag_id);


--
-- Name: trip_adjustment trip_adjustment_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_adjustment
    ADD CONSTRAINT trip_adjustment_pkey PRIMARY KEY (adjustment_id);


--
-- Name: trip trip_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip
    ADD CONSTRAINT trip_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m01 trip_y2019m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m01
    ADD CONSTRAINT trip_y2019m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m02 trip_y2019m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m02
    ADD CONSTRAINT trip_y2019m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m03 trip_y2019m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m03
    ADD CONSTRAINT trip_y2019m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m04 trip_y2019m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m04
    ADD CONSTRAINT trip_y2019m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m05 trip_y2019m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m05
    ADD CONSTRAINT trip_y2019m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m06 trip_y2019m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m06
    ADD CONSTRAINT trip_y2019m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m07 trip_y2019m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m07
    ADD CONSTRAINT trip_y2019m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m08 trip_y2019m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m08
    ADD CONSTRAINT trip_y2019m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m09 trip_y2019m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m09
    ADD CONSTRAINT trip_y2019m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m10 trip_y2019m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m10
    ADD CONSTRAINT trip_y2019m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m11 trip_y2019m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m11
    ADD CONSTRAINT trip_y2019m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2019m12 trip_y2019m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2019m12
    ADD CONSTRAINT trip_y2019m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m01 trip_y2020m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m01
    ADD CONSTRAINT trip_y2020m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m02 trip_y2020m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m02
    ADD CONSTRAINT trip_y2020m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m03 trip_y2020m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m03
    ADD CONSTRAINT trip_y2020m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m04 trip_y2020m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m04
    ADD CONSTRAINT trip_y2020m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m05 trip_y2020m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m05
    ADD CONSTRAINT trip_y2020m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m06 trip_y2020m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m06
    ADD CONSTRAINT trip_y2020m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m07 trip_y2020m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m07
    ADD CONSTRAINT trip_y2020m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m08 trip_y2020m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m08
    ADD CONSTRAINT trip_y2020m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m09 trip_y2020m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m09
    ADD CONSTRAINT trip_y2020m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m10 trip_y2020m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m10
    ADD CONSTRAINT trip_y2020m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m11 trip_y2020m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m11
    ADD CONSTRAINT trip_y2020m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2020m12 trip_y2020m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2020m12
    ADD CONSTRAINT trip_y2020m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m01 trip_y2021m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m01
    ADD CONSTRAINT trip_y2021m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m02 trip_y2021m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m02
    ADD CONSTRAINT trip_y2021m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m03 trip_y2021m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m03
    ADD CONSTRAINT trip_y2021m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m04 trip_y2021m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m04
    ADD CONSTRAINT trip_y2021m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m05 trip_y2021m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m05
    ADD CONSTRAINT trip_y2021m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m06 trip_y2021m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m06
    ADD CONSTRAINT trip_y2021m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m07 trip_y2021m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m07
    ADD CONSTRAINT trip_y2021m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m08 trip_y2021m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m08
    ADD CONSTRAINT trip_y2021m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m09 trip_y2021m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m09
    ADD CONSTRAINT trip_y2021m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m10 trip_y2021m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m10
    ADD CONSTRAINT trip_y2021m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m11 trip_y2021m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m11
    ADD CONSTRAINT trip_y2021m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2021m12 trip_y2021m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2021m12
    ADD CONSTRAINT trip_y2021m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m01 trip_y2022m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m01
    ADD CONSTRAINT trip_y2022m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m02 trip_y2022m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m02
    ADD CONSTRAINT trip_y2022m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m03 trip_y2022m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m03
    ADD CONSTRAINT trip_y2022m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m04 trip_y2022m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m04
    ADD CONSTRAINT trip_y2022m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m05 trip_y2022m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m05
    ADD CONSTRAINT trip_y2022m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m06 trip_y2022m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m06
    ADD CONSTRAINT trip_y2022m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m07 trip_y2022m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m07
    ADD CONSTRAINT trip_y2022m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m08 trip_y2022m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m08
    ADD CONSTRAINT trip_y2022m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m09 trip_y2022m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m09
    ADD CONSTRAINT trip_y2022m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m10 trip_y2022m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m10
    ADD CONSTRAINT trip_y2022m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m11 trip_y2022m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m11
    ADD CONSTRAINT trip_y2022m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2022m12 trip_y2022m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2022m12
    ADD CONSTRAINT trip_y2022m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m01 trip_y2023m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m01
    ADD CONSTRAINT trip_y2023m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m02 trip_y2023m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m02
    ADD CONSTRAINT trip_y2023m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m03 trip_y2023m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m03
    ADD CONSTRAINT trip_y2023m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m04 trip_y2023m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m04
    ADD CONSTRAINT trip_y2023m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m05 trip_y2023m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m05
    ADD CONSTRAINT trip_y2023m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m06 trip_y2023m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m06
    ADD CONSTRAINT trip_y2023m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m07 trip_y2023m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m07
    ADD CONSTRAINT trip_y2023m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m08 trip_y2023m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m08
    ADD CONSTRAINT trip_y2023m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m09 trip_y2023m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m09
    ADD CONSTRAINT trip_y2023m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m10 trip_y2023m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m10
    ADD CONSTRAINT trip_y2023m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m11 trip_y2023m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m11
    ADD CONSTRAINT trip_y2023m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2023m12 trip_y2023m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2023m12
    ADD CONSTRAINT trip_y2023m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m01 trip_y2024m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m01
    ADD CONSTRAINT trip_y2024m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m02 trip_y2024m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m02
    ADD CONSTRAINT trip_y2024m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m03 trip_y2024m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m03
    ADD CONSTRAINT trip_y2024m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m04 trip_y2024m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m04
    ADD CONSTRAINT trip_y2024m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m05 trip_y2024m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m05
    ADD CONSTRAINT trip_y2024m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m06 trip_y2024m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m06
    ADD CONSTRAINT trip_y2024m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m07 trip_y2024m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m07
    ADD CONSTRAINT trip_y2024m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m08 trip_y2024m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m08
    ADD CONSTRAINT trip_y2024m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m09 trip_y2024m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m09
    ADD CONSTRAINT trip_y2024m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m10 trip_y2024m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m10
    ADD CONSTRAINT trip_y2024m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m11 trip_y2024m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m11
    ADD CONSTRAINT trip_y2024m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2024m12 trip_y2024m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2024m12
    ADD CONSTRAINT trip_y2024m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m01 trip_y2025m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m01
    ADD CONSTRAINT trip_y2025m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m02 trip_y2025m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m02
    ADD CONSTRAINT trip_y2025m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m03 trip_y2025m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m03
    ADD CONSTRAINT trip_y2025m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m04 trip_y2025m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m04
    ADD CONSTRAINT trip_y2025m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m05 trip_y2025m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m05
    ADD CONSTRAINT trip_y2025m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m06 trip_y2025m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m06
    ADD CONSTRAINT trip_y2025m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m07 trip_y2025m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m07
    ADD CONSTRAINT trip_y2025m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m08 trip_y2025m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m08
    ADD CONSTRAINT trip_y2025m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m09 trip_y2025m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m09
    ADD CONSTRAINT trip_y2025m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m10 trip_y2025m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m10
    ADD CONSTRAINT trip_y2025m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m11 trip_y2025m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m11
    ADD CONSTRAINT trip_y2025m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2025m12 trip_y2025m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2025m12
    ADD CONSTRAINT trip_y2025m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m01 trip_y2026m01_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m01
    ADD CONSTRAINT trip_y2026m01_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m02 trip_y2026m02_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m02
    ADD CONSTRAINT trip_y2026m02_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m03 trip_y2026m03_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m03
    ADD CONSTRAINT trip_y2026m03_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m04 trip_y2026m04_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m04
    ADD CONSTRAINT trip_y2026m04_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m05 trip_y2026m05_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m05
    ADD CONSTRAINT trip_y2026m05_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m06 trip_y2026m06_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m06
    ADD CONSTRAINT trip_y2026m06_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m07 trip_y2026m07_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m07
    ADD CONSTRAINT trip_y2026m07_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m08 trip_y2026m08_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m08
    ADD CONSTRAINT trip_y2026m08_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m09 trip_y2026m09_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m09
    ADD CONSTRAINT trip_y2026m09_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m10 trip_y2026m10_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m10
    ADD CONSTRAINT trip_y2026m10_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m11 trip_y2026m11_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m11
    ADD CONSTRAINT trip_y2026m11_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: trip_y2026m12 trip_y2026m12_pkey; Type: CONSTRAINT; Schema: toll; Owner: rpt_owner
--

ALTER TABLE ONLY toll.trip_y2026m12
    ADD CONSTRAINT trip_y2026m12_pkey PRIMARY KEY (trip_id, trip_date);


--
-- Name: invoice_line_invoice_idx; Type: INDEX; Schema: billing; Owner: rpt_owner
--

CREATE INDEX invoice_line_invoice_idx ON billing.invoice_line USING btree (invoice_id);


--
-- Name: invoice_line_trip_idx; Type: INDEX; Schema: billing; Owner: rpt_owner
--

CREATE INDEX invoice_line_trip_idx ON billing.invoice_line USING btree (trip_id, trip_date);


--
-- Name: mv_daily_revenue_uq; Type: INDEX; Schema: rpt; Owner: rpt_owner
--

CREATE UNIQUE INDEX mv_daily_revenue_uq ON rpt.mv_daily_revenue USING btree (trip_date, plaza_id, payment_kind);


--
-- Name: trip_plaza_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_plaza_date_idx ON ONLY toll.trip USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m01_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m01_plaza_id_trip_date_idx ON toll.trip_y2019m01 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m02_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m02_plaza_id_trip_date_idx ON toll.trip_y2019m02 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m03_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m03_plaza_id_trip_date_idx ON toll.trip_y2019m03 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m04_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m04_plaza_id_trip_date_idx ON toll.trip_y2019m04 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m05_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m05_plaza_id_trip_date_idx ON toll.trip_y2019m05 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m06_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m06_plaza_id_trip_date_idx ON toll.trip_y2019m06 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m07_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m07_plaza_id_trip_date_idx ON toll.trip_y2019m07 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m08_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m08_plaza_id_trip_date_idx ON toll.trip_y2019m08 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m09_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m09_plaza_id_trip_date_idx ON toll.trip_y2019m09 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m10_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m10_plaza_id_trip_date_idx ON toll.trip_y2019m10 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m11_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m11_plaza_id_trip_date_idx ON toll.trip_y2019m11 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m12_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2019m12_plaza_id_trip_date_idx ON toll.trip_y2019m12 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m01_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m01_plaza_id_trip_date_idx ON toll.trip_y2020m01 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m02_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m02_plaza_id_trip_date_idx ON toll.trip_y2020m02 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m03_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m03_plaza_id_trip_date_idx ON toll.trip_y2020m03 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m04_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m04_plaza_id_trip_date_idx ON toll.trip_y2020m04 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m05_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m05_plaza_id_trip_date_idx ON toll.trip_y2020m05 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m06_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m06_plaza_id_trip_date_idx ON toll.trip_y2020m06 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m07_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m07_plaza_id_trip_date_idx ON toll.trip_y2020m07 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m08_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m08_plaza_id_trip_date_idx ON toll.trip_y2020m08 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m09_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m09_plaza_id_trip_date_idx ON toll.trip_y2020m09 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m10_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m10_plaza_id_trip_date_idx ON toll.trip_y2020m10 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m11_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m11_plaza_id_trip_date_idx ON toll.trip_y2020m11 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2020m12_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2020m12_plaza_id_trip_date_idx ON toll.trip_y2020m12 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m01_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m01_plaza_id_trip_date_idx ON toll.trip_y2021m01 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m02_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m02_plaza_id_trip_date_idx ON toll.trip_y2021m02 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m03_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m03_plaza_id_trip_date_idx ON toll.trip_y2021m03 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m04_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m04_plaza_id_trip_date_idx ON toll.trip_y2021m04 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m05_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m05_plaza_id_trip_date_idx ON toll.trip_y2021m05 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m06_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m06_plaza_id_trip_date_idx ON toll.trip_y2021m06 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m07_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m07_plaza_id_trip_date_idx ON toll.trip_y2021m07 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m08_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m08_plaza_id_trip_date_idx ON toll.trip_y2021m08 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m09_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m09_plaza_id_trip_date_idx ON toll.trip_y2021m09 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m10_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m10_plaza_id_trip_date_idx ON toll.trip_y2021m10 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m11_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m11_plaza_id_trip_date_idx ON toll.trip_y2021m11 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2021m12_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2021m12_plaza_id_trip_date_idx ON toll.trip_y2021m12 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m01_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m01_plaza_id_trip_date_idx ON toll.trip_y2022m01 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m02_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m02_plaza_id_trip_date_idx ON toll.trip_y2022m02 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m03_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m03_plaza_id_trip_date_idx ON toll.trip_y2022m03 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m04_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m04_plaza_id_trip_date_idx ON toll.trip_y2022m04 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m05_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m05_plaza_id_trip_date_idx ON toll.trip_y2022m05 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m06_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m06_plaza_id_trip_date_idx ON toll.trip_y2022m06 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m07_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m07_plaza_id_trip_date_idx ON toll.trip_y2022m07 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m08_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m08_plaza_id_trip_date_idx ON toll.trip_y2022m08 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m09_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m09_plaza_id_trip_date_idx ON toll.trip_y2022m09 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m10_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m10_plaza_id_trip_date_idx ON toll.trip_y2022m10 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m11_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m11_plaza_id_trip_date_idx ON toll.trip_y2022m11 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2022m12_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2022m12_plaza_id_trip_date_idx ON toll.trip_y2022m12 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m01_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m01_plaza_id_trip_date_idx ON toll.trip_y2023m01 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m02_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m02_plaza_id_trip_date_idx ON toll.trip_y2023m02 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m03_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m03_plaza_id_trip_date_idx ON toll.trip_y2023m03 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m04_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m04_plaza_id_trip_date_idx ON toll.trip_y2023m04 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m05_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m05_plaza_id_trip_date_idx ON toll.trip_y2023m05 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m06_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m06_plaza_id_trip_date_idx ON toll.trip_y2023m06 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m07_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m07_plaza_id_trip_date_idx ON toll.trip_y2023m07 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m08_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m08_plaza_id_trip_date_idx ON toll.trip_y2023m08 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m09_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m09_plaza_id_trip_date_idx ON toll.trip_y2023m09 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m10_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m10_plaza_id_trip_date_idx ON toll.trip_y2023m10 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m11_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m11_plaza_id_trip_date_idx ON toll.trip_y2023m11 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2023m12_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2023m12_plaza_id_trip_date_idx ON toll.trip_y2023m12 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m01_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m01_plaza_id_trip_date_idx ON toll.trip_y2024m01 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m02_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m02_plaza_id_trip_date_idx ON toll.trip_y2024m02 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m03_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m03_plaza_id_trip_date_idx ON toll.trip_y2024m03 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m04_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m04_plaza_id_trip_date_idx ON toll.trip_y2024m04 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m05_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m05_plaza_id_trip_date_idx ON toll.trip_y2024m05 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m06_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m06_plaza_id_trip_date_idx ON toll.trip_y2024m06 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m07_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m07_plaza_id_trip_date_idx ON toll.trip_y2024m07 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m08_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m08_plaza_id_trip_date_idx ON toll.trip_y2024m08 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m09_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m09_plaza_id_trip_date_idx ON toll.trip_y2024m09 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m10_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m10_plaza_id_trip_date_idx ON toll.trip_y2024m10 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m11_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m11_plaza_id_trip_date_idx ON toll.trip_y2024m11 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2024m12_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2024m12_plaza_id_trip_date_idx ON toll.trip_y2024m12 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m01_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m01_plaza_id_trip_date_idx ON toll.trip_y2025m01 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m02_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m02_plaza_id_trip_date_idx ON toll.trip_y2025m02 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m03_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m03_plaza_id_trip_date_idx ON toll.trip_y2025m03 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m04_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m04_plaza_id_trip_date_idx ON toll.trip_y2025m04 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m05_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m05_plaza_id_trip_date_idx ON toll.trip_y2025m05 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m06_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m06_plaza_id_trip_date_idx ON toll.trip_y2025m06 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m07_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m07_plaza_id_trip_date_idx ON toll.trip_y2025m07 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m08_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m08_plaza_id_trip_date_idx ON toll.trip_y2025m08 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m09_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m09_plaza_id_trip_date_idx ON toll.trip_y2025m09 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m10_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m10_plaza_id_trip_date_idx ON toll.trip_y2025m10 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m11_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m11_plaza_id_trip_date_idx ON toll.trip_y2025m11 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2025m12_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2025m12_plaza_id_trip_date_idx ON toll.trip_y2025m12 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m01_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m01_plaza_id_trip_date_idx ON toll.trip_y2026m01 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m02_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m02_plaza_id_trip_date_idx ON toll.trip_y2026m02 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m03_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m03_plaza_id_trip_date_idx ON toll.trip_y2026m03 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m04_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m04_plaza_id_trip_date_idx ON toll.trip_y2026m04 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m05_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m05_plaza_id_trip_date_idx ON toll.trip_y2026m05 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m06_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m06_plaza_id_trip_date_idx ON toll.trip_y2026m06 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m07_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m07_plaza_id_trip_date_idx ON toll.trip_y2026m07 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m08_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m08_plaza_id_trip_date_idx ON toll.trip_y2026m08 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m09_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m09_plaza_id_trip_date_idx ON toll.trip_y2026m09 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m10_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m10_plaza_id_trip_date_idx ON toll.trip_y2026m10 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m11_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m11_plaza_id_trip_date_idx ON toll.trip_y2026m11 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2026m12_plaza_id_trip_date_idx; Type: INDEX; Schema: toll; Owner: rpt_owner
--

CREATE INDEX trip_y2026m12_plaza_id_trip_date_idx ON toll.trip_y2026m12 USING btree (plaza_id, trip_date);


--
-- Name: trip_y2019m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m01_pkey;


--
-- Name: trip_y2019m01_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m01_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m02_pkey;


--
-- Name: trip_y2019m02_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m02_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m03_pkey;


--
-- Name: trip_y2019m03_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m03_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m04_pkey;


--
-- Name: trip_y2019m04_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m04_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m05_pkey;


--
-- Name: trip_y2019m05_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m05_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m06_pkey;


--
-- Name: trip_y2019m06_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m06_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m07_pkey;


--
-- Name: trip_y2019m07_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m07_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m08_pkey;


--
-- Name: trip_y2019m08_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m08_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m09_pkey;


--
-- Name: trip_y2019m09_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m09_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m10_pkey;


--
-- Name: trip_y2019m10_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m10_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m11_pkey;


--
-- Name: trip_y2019m11_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m11_plaza_id_trip_date_idx;


--
-- Name: trip_y2019m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2019m12_pkey;


--
-- Name: trip_y2019m12_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2019m12_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m01_pkey;


--
-- Name: trip_y2020m01_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m01_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m02_pkey;


--
-- Name: trip_y2020m02_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m02_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m03_pkey;


--
-- Name: trip_y2020m03_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m03_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m04_pkey;


--
-- Name: trip_y2020m04_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m04_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m05_pkey;


--
-- Name: trip_y2020m05_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m05_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m06_pkey;


--
-- Name: trip_y2020m06_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m06_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m07_pkey;


--
-- Name: trip_y2020m07_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m07_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m08_pkey;


--
-- Name: trip_y2020m08_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m08_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m09_pkey;


--
-- Name: trip_y2020m09_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m09_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m10_pkey;


--
-- Name: trip_y2020m10_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m10_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m11_pkey;


--
-- Name: trip_y2020m11_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m11_plaza_id_trip_date_idx;


--
-- Name: trip_y2020m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2020m12_pkey;


--
-- Name: trip_y2020m12_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2020m12_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m01_pkey;


--
-- Name: trip_y2021m01_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m01_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m02_pkey;


--
-- Name: trip_y2021m02_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m02_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m03_pkey;


--
-- Name: trip_y2021m03_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m03_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m04_pkey;


--
-- Name: trip_y2021m04_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m04_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m05_pkey;


--
-- Name: trip_y2021m05_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m05_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m06_pkey;


--
-- Name: trip_y2021m06_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m06_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m07_pkey;


--
-- Name: trip_y2021m07_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m07_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m08_pkey;


--
-- Name: trip_y2021m08_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m08_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m09_pkey;


--
-- Name: trip_y2021m09_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m09_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m10_pkey;


--
-- Name: trip_y2021m10_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m10_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m11_pkey;


--
-- Name: trip_y2021m11_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m11_plaza_id_trip_date_idx;


--
-- Name: trip_y2021m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2021m12_pkey;


--
-- Name: trip_y2021m12_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2021m12_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m01_pkey;


--
-- Name: trip_y2022m01_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m01_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m02_pkey;


--
-- Name: trip_y2022m02_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m02_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m03_pkey;


--
-- Name: trip_y2022m03_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m03_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m04_pkey;


--
-- Name: trip_y2022m04_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m04_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m05_pkey;


--
-- Name: trip_y2022m05_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m05_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m06_pkey;


--
-- Name: trip_y2022m06_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m06_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m07_pkey;


--
-- Name: trip_y2022m07_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m07_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m08_pkey;


--
-- Name: trip_y2022m08_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m08_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m09_pkey;


--
-- Name: trip_y2022m09_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m09_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m10_pkey;


--
-- Name: trip_y2022m10_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m10_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m11_pkey;


--
-- Name: trip_y2022m11_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m11_plaza_id_trip_date_idx;


--
-- Name: trip_y2022m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2022m12_pkey;


--
-- Name: trip_y2022m12_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2022m12_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m01_pkey;


--
-- Name: trip_y2023m01_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m01_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m02_pkey;


--
-- Name: trip_y2023m02_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m02_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m03_pkey;


--
-- Name: trip_y2023m03_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m03_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m04_pkey;


--
-- Name: trip_y2023m04_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m04_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m05_pkey;


--
-- Name: trip_y2023m05_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m05_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m06_pkey;


--
-- Name: trip_y2023m06_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m06_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m07_pkey;


--
-- Name: trip_y2023m07_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m07_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m08_pkey;


--
-- Name: trip_y2023m08_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m08_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m09_pkey;


--
-- Name: trip_y2023m09_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m09_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m10_pkey;


--
-- Name: trip_y2023m10_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m10_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m11_pkey;


--
-- Name: trip_y2023m11_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m11_plaza_id_trip_date_idx;


--
-- Name: trip_y2023m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2023m12_pkey;


--
-- Name: trip_y2023m12_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2023m12_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m01_pkey;


--
-- Name: trip_y2024m01_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m01_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m02_pkey;


--
-- Name: trip_y2024m02_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m02_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m03_pkey;


--
-- Name: trip_y2024m03_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m03_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m04_pkey;


--
-- Name: trip_y2024m04_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m04_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m05_pkey;


--
-- Name: trip_y2024m05_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m05_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m06_pkey;


--
-- Name: trip_y2024m06_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m06_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m07_pkey;


--
-- Name: trip_y2024m07_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m07_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m08_pkey;


--
-- Name: trip_y2024m08_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m08_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m09_pkey;


--
-- Name: trip_y2024m09_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m09_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m10_pkey;


--
-- Name: trip_y2024m10_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m10_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m11_pkey;


--
-- Name: trip_y2024m11_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m11_plaza_id_trip_date_idx;


--
-- Name: trip_y2024m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2024m12_pkey;


--
-- Name: trip_y2024m12_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2024m12_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m01_pkey;


--
-- Name: trip_y2025m01_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m01_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m02_pkey;


--
-- Name: trip_y2025m02_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m02_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m03_pkey;


--
-- Name: trip_y2025m03_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m03_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m04_pkey;


--
-- Name: trip_y2025m04_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m04_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m05_pkey;


--
-- Name: trip_y2025m05_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m05_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m06_pkey;


--
-- Name: trip_y2025m06_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m06_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m07_pkey;


--
-- Name: trip_y2025m07_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m07_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m08_pkey;


--
-- Name: trip_y2025m08_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m08_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m09_pkey;


--
-- Name: trip_y2025m09_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m09_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m10_pkey;


--
-- Name: trip_y2025m10_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m10_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m11_pkey;


--
-- Name: trip_y2025m11_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m11_plaza_id_trip_date_idx;


--
-- Name: trip_y2025m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2025m12_pkey;


--
-- Name: trip_y2025m12_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2025m12_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m01_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m01_pkey;


--
-- Name: trip_y2026m01_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m01_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m02_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m02_pkey;


--
-- Name: trip_y2026m02_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m02_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m03_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m03_pkey;


--
-- Name: trip_y2026m03_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m03_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m04_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m04_pkey;


--
-- Name: trip_y2026m04_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m04_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m05_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m05_pkey;


--
-- Name: trip_y2026m05_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m05_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m06_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m06_pkey;


--
-- Name: trip_y2026m06_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m06_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m07_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m07_pkey;


--
-- Name: trip_y2026m07_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m07_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m08_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m08_pkey;


--
-- Name: trip_y2026m08_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m08_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m09_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m09_pkey;


--
-- Name: trip_y2026m09_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m09_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m10_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m10_pkey;


--
-- Name: trip_y2026m10_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m10_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m11_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m11_pkey;


--
-- Name: trip_y2026m11_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m11_plaza_id_trip_date_idx;


--
-- Name: trip_y2026m12_pkey; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_pkey ATTACH PARTITION toll.trip_y2026m12_pkey;


--
-- Name: trip_y2026m12_plaza_id_trip_date_idx; Type: INDEX ATTACH; Schema: toll; Owner: rpt_owner
--

ALTER INDEX toll.trip_plaza_date_idx ATTACH PARTITION toll.trip_y2026m12_plaza_id_trip_date_idx;


--
-- Name: sub_rpt; Type: SUBSCRIPTION; Schema: -; Owner: postgres
--

CREATE SUBSCRIPTION sub_rpt CONNECTION 'host=tollprod-db1.corvanemobility.com port=5432 dbname=tollprod user=rpt_repl application_name=sub_rpt' PUBLICATION pub_rpt WITH (connect = false, slot_name = 'sub_rpt', binary = true);


ALTER SUBSCRIPTION sub_rpt OWNER TO postgres;

--
-- Name: SCHEMA account; Type: ACL; Schema: -; Owner: rpt_owner
--

GRANT USAGE ON SCHEMA account TO rpt_analyst;
GRANT USAGE ON SCHEMA account TO rpt_board;
GRANT USAGE ON SCHEMA account TO rpt_loader;


--
-- Name: SCHEMA billing; Type: ACL; Schema: -; Owner: rpt_owner
--

GRANT USAGE ON SCHEMA billing TO rpt_analyst;
GRANT USAGE ON SCHEMA billing TO rpt_board;
GRANT USAGE ON SCHEMA billing TO rpt_loader;


--
-- Name: SCHEMA enforcement; Type: ACL; Schema: -; Owner: rpt_owner
--

GRANT USAGE ON SCHEMA enforcement TO rpt_analyst;
GRANT USAGE ON SCHEMA enforcement TO rpt_board;
GRANT USAGE ON SCHEMA enforcement TO rpt_loader;


--
-- Name: SCHEMA interop; Type: ACL; Schema: -; Owner: rpt_owner
--

GRANT USAGE ON SCHEMA interop TO rpt_analyst;
GRANT USAGE ON SCHEMA interop TO rpt_board;
GRANT USAGE ON SCHEMA interop TO rpt_loader;


--
-- Name: SCHEMA roadside; Type: ACL; Schema: -; Owner: rpt_owner
--

GRANT USAGE ON SCHEMA roadside TO rpt_analyst;
GRANT USAGE ON SCHEMA roadside TO rpt_board;
GRANT USAGE ON SCHEMA roadside TO rpt_loader;


--
-- Name: SCHEMA rpt; Type: ACL; Schema: -; Owner: rpt_owner
--

GRANT USAGE ON SCHEMA rpt TO rpt_analyst;
GRANT USAGE ON SCHEMA rpt TO rpt_board;
GRANT USAGE ON SCHEMA rpt TO rpt_loader;


--
-- Name: SCHEMA toll; Type: ACL; Schema: -; Owner: rpt_owner
--

GRANT USAGE ON SCHEMA toll TO rpt_analyst;
GRANT USAGE ON SCHEMA toll TO rpt_board;
GRANT USAGE ON SCHEMA toll TO rpt_loader;


--
-- Name: TABLE account; Type: ACL; Schema: account; Owner: rpt_owner
--

GRANT SELECT ON TABLE account.account TO rpt_analyst;


--
-- Name: TABLE dispute_item; Type: ACL; Schema: billing; Owner: rpt_owner
--

GRANT SELECT ON TABLE billing.dispute_item TO rpt_analyst;


--
-- Name: TABLE invoice; Type: ACL; Schema: billing; Owner: rpt_owner
--

GRANT SELECT ON TABLE billing.invoice TO rpt_analyst;


--
-- Name: TABLE invoice_line; Type: ACL; Schema: billing; Owner: rpt_owner
--

GRANT SELECT ON TABLE billing.invoice_line TO rpt_analyst;


--
-- Name: TABLE line_credit; Type: ACL; Schema: billing; Owner: rpt_owner
--

GRANT SELECT ON TABLE billing.line_credit TO rpt_analyst;


--
-- Name: TABLE violation_case; Type: ACL; Schema: enforcement; Owner: rpt_owner
--

GRANT SELECT ON TABLE enforcement.violation_case TO rpt_analyst;


--
-- Name: TABLE away_trip; Type: ACL; Schema: interop; Owner: rpt_owner
--

GRANT SELECT ON TABLE interop.away_trip TO rpt_analyst;


--
-- Name: TABLE lane; Type: ACL; Schema: roadside; Owner: rpt_owner
--

GRANT SELECT ON TABLE roadside.lane TO rpt_analyst;


--
-- Name: TABLE plaza; Type: ACL; Schema: roadside; Owner: rpt_owner
--

GRANT SELECT ON TABLE roadside.plaza TO rpt_analyst;


--
-- Name: TABLE board_snapshot; Type: ACL; Schema: rpt; Owner: rpt_owner
--

GRANT SELECT ON TABLE rpt.board_snapshot TO rpt_analyst;
GRANT SELECT ON TABLE rpt.board_snapshot TO rpt_board;
GRANT SELECT,INSERT,UPDATE ON TABLE rpt.board_snapshot TO rpt_loader;


--
-- Name: TABLE trip; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip TO rpt_analyst;


--
-- Name: TABLE mv_daily_revenue; Type: ACL; Schema: rpt; Owner: rpt_owner
--

GRANT SELECT ON TABLE rpt.mv_daily_revenue TO rpt_analyst;
GRANT SELECT ON TABLE rpt.mv_daily_revenue TO rpt_board;


--
-- Name: TABLE target; Type: ACL; Schema: rpt; Owner: rpt_owner
--

GRANT SELECT ON TABLE rpt.target TO rpt_analyst;
GRANT SELECT ON TABLE rpt.target TO rpt_board;
GRANT SELECT,INSERT,UPDATE ON TABLE rpt.target TO rpt_loader;


--
-- Name: TABLE trip_flag; Type: ACL; Schema: rpt; Owner: rpt_owner
--

GRANT SELECT ON TABLE rpt.trip_flag TO rpt_analyst;
GRANT SELECT,INSERT,UPDATE ON TABLE rpt.trip_flag TO rpt_loader;


--
-- Name: SEQUENCE trip_flag_flag_id_seq; Type: ACL; Schema: rpt; Owner: rpt_owner
--

GRANT USAGE ON SEQUENCE rpt.trip_flag_flag_id_seq TO rpt_loader;


--
-- Name: TABLE v_dispute_rate; Type: ACL; Schema: rpt; Owner: rpt_owner
--

GRANT SELECT ON TABLE rpt.v_dispute_rate TO rpt_analyst;


--
-- Name: TABLE v_leakage; Type: ACL; Schema: rpt; Owner: rpt_owner
--

GRANT SELECT ON TABLE rpt.v_leakage TO rpt_analyst;
GRANT SELECT ON TABLE rpt.v_leakage TO rpt_board;


--
-- Name: TABLE v_trip_detail; Type: ACL; Schema: rpt; Owner: rpt_owner
--

GRANT SELECT ON TABLE rpt.v_trip_detail TO rpt_analyst;


--
-- Name: TABLE trip_adjustment; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_adjustment TO rpt_analyst;


--
-- Name: TABLE trip_y2019m01; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m01 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m02; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m02 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m03; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m03 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m04; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m04 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m05; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m05 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m06; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m06 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m07; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m07 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m08; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m08 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m09; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m09 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m10; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m10 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m11; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m11 TO rpt_analyst;


--
-- Name: TABLE trip_y2019m12; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2019m12 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m01; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m01 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m02; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m02 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m03; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m03 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m04; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m04 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m05; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m05 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m06; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m06 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m07; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m07 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m08; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m08 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m09; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m09 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m10; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m10 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m11; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m11 TO rpt_analyst;


--
-- Name: TABLE trip_y2020m12; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2020m12 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m01; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m01 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m02; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m02 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m03; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m03 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m04; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m04 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m05; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m05 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m06; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m06 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m07; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m07 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m08; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m08 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m09; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m09 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m10; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m10 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m11; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m11 TO rpt_analyst;


--
-- Name: TABLE trip_y2021m12; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2021m12 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m01; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m01 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m02; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m02 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m03; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m03 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m04; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m04 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m05; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m05 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m06; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m06 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m07; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m07 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m08; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m08 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m09; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m09 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m10; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m10 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m11; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m11 TO rpt_analyst;


--
-- Name: TABLE trip_y2022m12; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2022m12 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m01; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m01 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m02; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m02 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m03; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m03 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m04; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m04 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m05; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m05 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m06; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m06 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m07; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m07 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m08; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m08 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m09; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m09 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m10; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m10 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m11; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m11 TO rpt_analyst;


--
-- Name: TABLE trip_y2023m12; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2023m12 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m01; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m01 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m02; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m02 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m03; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m03 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m04; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m04 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m05; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m05 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m06; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m06 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m07; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m07 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m08; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m08 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m09; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m09 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m10; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m10 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m11; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m11 TO rpt_analyst;


--
-- Name: TABLE trip_y2024m12; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2024m12 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m01; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m01 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m02; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m02 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m03; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m03 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m04; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m04 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m05; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m05 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m06; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m06 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m07; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m07 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m08; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m08 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m09; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m09 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m10; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m10 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m11; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m11 TO rpt_analyst;


--
-- Name: TABLE trip_y2025m12; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2025m12 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m01; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m01 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m02; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m02 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m03; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m03 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m04; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m04 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m05; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m05 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m06; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m06 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m07; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m07 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m08; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m08 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m09; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m09 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m10; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m10 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m11; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m11 TO rpt_analyst;


--
-- Name: TABLE trip_y2026m12; Type: ACL; Schema: toll; Owner: rpt_owner
--

GRANT SELECT ON TABLE toll.trip_y2026m12 TO rpt_analyst;


--
-- PostgreSQL database dump complete
--

\unrestrict TZbqsjA3YsB9UbuXuwcOy8sc2PTWcQStmjAS3yQXU5aT4V5Xdwo6OOpX8PaYqgf

