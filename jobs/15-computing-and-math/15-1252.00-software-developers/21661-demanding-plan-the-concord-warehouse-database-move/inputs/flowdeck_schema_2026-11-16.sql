--
-- PostgreSQL database dump
--

-- Dumped from database version 11.22
-- Dumped by pg_dump version 11.22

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
-- Name: audit; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA audit;


ALTER SCHEMA audit OWNER TO flowdeck_owner;

--
-- Name: cfg; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA cfg;


ALTER SCHEMA cfg OWNER TO flowdeck_owner;

--
-- Name: cust; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA cust;


ALTER SCHEMA cust OWNER TO flowdeck_owner;

--
-- Name: event; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA event;


ALTER SCHEMA event OWNER TO flowdeck_owner;

--
-- Name: intf; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA intf;


ALTER SCHEMA intf OWNER TO flowdeck_owner;

--
-- Name: inv; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA inv;


ALTER SCHEMA inv OWNER TO flowdeck_owner;

--
-- Name: lab; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA lab;


ALTER SCHEMA lab OWNER TO flowdeck_owner;

--
-- Name: ord; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA ord;


ALTER SCHEMA ord OWNER TO flowdeck_owner;

--
-- Name: pick; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA pick;


ALTER SCHEMA pick OWNER TO flowdeck_owner;

--
-- Name: public; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

-- *not* creating schema, since initdb creates it


ALTER SCHEMA public OWNER TO flowdeck_owner;

--
-- Name: recv; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA recv;


ALTER SCHEMA recv OWNER TO flowdeck_owner;

--
-- Name: rpt; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA rpt;


ALTER SCHEMA rpt OWNER TO flowdeck_owner;

--
-- Name: rt; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA rt;


ALTER SCHEMA rt OWNER TO flowdeck_owner;

--
-- Name: ship; Type: SCHEMA; Schema: -; Owner: flowdeck_owner
--

CREATE SCHEMA ship;


ALTER SCHEMA ship OWNER TO flowdeck_owner;

--
-- Name: btree_gist; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS btree_gist WITH SCHEMA public;


--
-- Name: EXTENSION btree_gist; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION btree_gist IS 'support for indexing common datatypes in GiST';


--
-- Name: hstore; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS hstore WITH SCHEMA public;


--
-- Name: EXTENSION hstore; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION hstore IS 'data type for storing sets of (key, value) pairs';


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
-- Name: plpythonu; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS plpythonu WITH SCHEMA pg_catalog;


--
-- Name: EXTENSION plpythonu; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION plpythonu IS 'PL/PythonU untrusted procedural language';


--
-- Name: f_log_change(); Type: FUNCTION; Schema: audit; Owner: flowdeck_owner
--

CREATE FUNCTION audit.f_log_change() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO audit.change_log(table_name,row_key,action,old_row,new_row,changed_by)
  VALUES (TG_TABLE_SCHEMA||'.'||TG_TABLE_NAME, TG_ARGV[0], left(TG_OP,1),
          CASE WHEN TG_OP<>'INSERT' THEN to_jsonb(OLD) END,
          CASE WHEN TG_OP<>'DELETE' THEN to_jsonb(NEW) END, current_user);
  RETURN NULL;
END $$;


ALTER FUNCTION audit.f_log_change() OWNER TO flowdeck_owner;

--
-- Name: uw_slot_score(numeric, numeric, text); Type: FUNCTION; Schema: cust; Owner: flowdeck_owner
--

CREATE FUNCTION cust.uw_slot_score(velocity numeric, cube numeric, level text) RETURNS numeric
    LANGUAGE plpythonu
    AS $$
# UGS slotting score - K. Sandoval 2018-03
w = {'A': 1.0, 'B': 0.82, 'C': 0.55}
if velocity is None or cube is None:
    return None
base = float(velocity) / max(float(cube), 0.01)
if not w.has_key(level):
    plpy.notice("no weight for level " + str(level))
return round(base * w.get(level, 0.4), 3)
$$;


ALTER FUNCTION cust.uw_slot_score(velocity numeric, cube numeric, level text) OWNER TO flowdeck_owner;

--
-- Name: f_ack(bigint, integer, text); Type: FUNCTION; Schema: intf; Owner: flowdeck_owner
--

CREATE FUNCTION intf.f_ack(p_message bigint, p_seq integer, p_code text) RETURNS void
    LANGUAGE sql
    AS $$
  UPDATE intf.host_ack SET ack_code = p_code, status = 'A', updated_at = now()
   WHERE message_id = p_message AND ack_seq = p_seq AND status <> 'X';
$$;


ALTER FUNCTION intf.f_ack(p_message bigint, p_seq integer, p_code text) OWNER TO flowdeck_owner;

--
-- Name: f_claim_next(integer, text); Type: FUNCTION; Schema: pick; Owner: flowdeck_owner
--

CREATE FUNCTION pick.f_claim_next(p_zone integer, p_who text) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE v_wave integer; v_seq integer;
BEGIN
  SELECT wave_id, seq_no INTO v_wave, v_seq FROM pick.wave_release_queue
   WHERE zone_id = p_zone AND state = 'READY' ORDER BY wave_id, seq_no LIMIT 1 FOR UPDATE SKIP LOCKED;
  IF NOT FOUND THEN RETURN NULL; END IF;
  UPDATE pick.wave_release_queue SET state='CLAIMED', claimed_by=p_who, claimed_at=now()
   WHERE wave_id = v_wave AND seq_no = v_seq;
  RETURN v_wave;
END $$;


ALTER FUNCTION pick.f_claim_next(p_zone integer, p_who text) OWNER TO flowdeck_owner;

SET default_tablespace = '';

--
-- Name: change_log; Type: TABLE; Schema: audit; Owner: flowdeck_owner
--

CREATE TABLE audit.change_log (
    change_id bigint NOT NULL,
    table_name character varying(40),
    row_key character varying(40),
    action character varying(2),
    old_row jsonb,
    new_row jsonb,
    changed_by character varying(40),
    changed_at timestamp with time zone DEFAULT now()
);


ALTER TABLE audit.change_log OWNER TO flowdeck_owner;

--
-- Name: change_log_change_id_seq; Type: SEQUENCE; Schema: audit; Owner: flowdeck_owner
--

CREATE SEQUENCE audit.change_log_change_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE audit.change_log_change_id_seq OWNER TO flowdeck_owner;

--
-- Name: change_log_change_id_seq; Type: SEQUENCE OWNED BY; Schema: audit; Owner: flowdeck_owner
--

ALTER SEQUENCE audit.change_log_change_id_seq OWNED BY audit.change_log.change_id;


--
-- Name: login_history; Type: TABLE; Schema: audit; Owner: flowdeck_owner
--

CREATE TABLE audit.login_history (
    login_id bigint NOT NULL,
    user_name character varying(40),
    logged_in_at timestamp with time zone DEFAULT now(),
    source_ip inet,
    success boolean
);


ALTER TABLE audit.login_history OWNER TO flowdeck_owner;

--
-- Name: login_history_login_id_seq; Type: SEQUENCE; Schema: audit; Owner: flowdeck_owner
--

CREATE SEQUENCE audit.login_history_login_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE audit.login_history_login_id_seq OWNER TO flowdeck_owner;

--
-- Name: login_history_login_id_seq; Type: SEQUENCE OWNED BY; Schema: audit; Owner: flowdeck_owner
--

ALTER SEQUENCE audit.login_history_login_id_seq OWNED BY audit.login_history.login_id;


--
-- Name: device; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.device (
    device_id integer NOT NULL,
    device_code character varying(24),
    device_type character varying(16),
    zone_id integer,
    ip_addr inet,
    last_seen timestamp without time zone
);


ALTER TABLE cfg.device OWNER TO flowdeck_owner;

--
-- Name: device_device_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.device_device_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.device_device_id_seq OWNER TO flowdeck_owner;

--
-- Name: device_device_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.device_device_id_seq OWNED BY cfg.device.device_id;


--
-- Name: label_template; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.label_template (
    template_id integer NOT NULL,
    template_code character varying(30),
    version_no integer,
    zpl_body text,
    active boolean
);


ALTER TABLE cfg.label_template OWNER TO flowdeck_owner;

--
-- Name: label_template_template_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.label_template_template_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.label_template_template_id_seq OWNER TO flowdeck_owner;

--
-- Name: label_template_template_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.label_template_template_id_seq OWNED BY cfg.label_template.template_id;


--
-- Name: location; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.location (
    loc_id integer NOT NULL,
    zone_id integer,
    loc_code character varying(14),
    aisle character varying(4),
    bay character varying(4),
    level character varying(4),
    slot character varying(4),
    loc_type character varying(12),
    pick_path_seq integer,
    max_cube numeric(12,3),
    max_weight numeric(12,3),
    active boolean
);


ALTER TABLE cfg.location OWNER TO flowdeck_owner;

--
-- Name: location_loc_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.location_loc_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.location_loc_id_seq OWNER TO flowdeck_owner;

--
-- Name: location_loc_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.location_loc_id_seq OWNED BY cfg.location.loc_id;


--
-- Name: operator; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.operator (
    operator_id integer NOT NULL,
    badge_no character varying(12),
    full_name character varying(80),
    shift_code character varying(6),
    active boolean,
    pin_hash character varying(64)
);


ALTER TABLE cfg.operator OWNER TO flowdeck_owner;

--
-- Name: operator_operator_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.operator_operator_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.operator_operator_id_seq OWNER TO flowdeck_owner;

--
-- Name: operator_operator_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.operator_operator_id_seq OWNED BY cfg.operator.operator_id;


--
-- Name: parameter; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.parameter (
    param_key character varying(80) NOT NULL,
    param_value text,
    updated_by character varying(40),
    updated_at timestamp without time zone DEFAULT now()
);


ALTER TABLE cfg.parameter OWNER TO flowdeck_owner;

--
-- Name: printer; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.printer (
    printer_id integer NOT NULL,
    printer_code character varying(20),
    ip_addr inet,
    model character varying(40),
    zone_id integer
);


ALTER TABLE cfg.printer OWNER TO flowdeck_owner;

--
-- Name: printer_map_legacy; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.printer_map_legacy (
    old_code character varying(20) NOT NULL,
    new_code character varying(20) NOT NULL,
    moved_on date
);


ALTER TABLE cfg.printer_map_legacy OWNER TO flowdeck_owner;

--
-- Name: printer_printer_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.printer_printer_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.printer_printer_id_seq OWNER TO flowdeck_owner;

--
-- Name: printer_printer_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.printer_printer_id_seq OWNED BY cfg.printer.printer_id;


--
-- Name: reason_code; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.reason_code (
    reason_code character varying(12) NOT NULL,
    reason_group character varying(20),
    description character varying(80)
);


ALTER TABLE cfg.reason_code OWNER TO flowdeck_owner;

--
-- Name: site; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.site (
    site_id integer NOT NULL,
    site_code character varying(10),
    site_name character varying(60),
    timezone character varying(40),
    active boolean
);


ALTER TABLE cfg.site OWNER TO flowdeck_owner;

--
-- Name: site_site_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.site_site_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.site_site_id_seq OWNER TO flowdeck_owner;

--
-- Name: site_site_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.site_site_id_seq OWNED BY cfg.site.site_id;


--
-- Name: sorter; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.sorter (
    sorter_id integer NOT NULL,
    sorter_code character varying(12),
    lane_count integer,
    speed_fpm integer
);


ALTER TABLE cfg.sorter OWNER TO flowdeck_owner;

--
-- Name: sorter_lane; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.sorter_lane (
    lane_id integer NOT NULL,
    sorter_id integer,
    lane_no integer,
    door_no character varying(8),
    route_code character varying(12)
);


ALTER TABLE cfg.sorter_lane OWNER TO flowdeck_owner;

--
-- Name: sorter_lane_lane_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.sorter_lane_lane_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.sorter_lane_lane_id_seq OWNER TO flowdeck_owner;

--
-- Name: sorter_lane_lane_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.sorter_lane_lane_id_seq OWNED BY cfg.sorter_lane.lane_id;


--
-- Name: sorter_sorter_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.sorter_sorter_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.sorter_sorter_id_seq OWNER TO flowdeck_owner;

--
-- Name: sorter_sorter_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.sorter_sorter_id_seq OWNED BY cfg.sorter.sorter_id;


--
-- Name: user_account; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.user_account (
    user_id integer NOT NULL,
    user_name character varying(40),
    email character varying(120),
    last_login timestamp with time zone,
    locked boolean
);


ALTER TABLE cfg.user_account OWNER TO flowdeck_owner;

--
-- Name: user_role; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.user_role (
    user_id integer NOT NULL,
    role_code character varying(30) NOT NULL,
    granted_at timestamp with time zone
);


ALTER TABLE cfg.user_role OWNER TO flowdeck_owner;

--
-- Name: wave_template; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.wave_template (
    wave_template_id integer NOT NULL,
    template_name character varying(60),
    cutoff_time character varying(8),
    rule_json jsonb
);


ALTER TABLE cfg.wave_template OWNER TO flowdeck_owner;

--
-- Name: wave_template_wave_template_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.wave_template_wave_template_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.wave_template_wave_template_id_seq OWNER TO flowdeck_owner;

--
-- Name: wave_template_wave_template_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.wave_template_wave_template_id_seq OWNED BY cfg.wave_template.wave_template_id;


--
-- Name: zone; Type: TABLE; Schema: cfg; Owner: flowdeck_owner
--

CREATE TABLE cfg.zone (
    zone_id integer NOT NULL,
    site_id integer,
    zone_code character varying(12),
    zone_name character varying(60),
    zone_type character varying(16)
);


ALTER TABLE cfg.zone OWNER TO flowdeck_owner;

--
-- Name: zone_zone_id_seq; Type: SEQUENCE; Schema: cfg; Owner: flowdeck_owner
--

CREATE SEQUENCE cfg.zone_zone_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cfg.zone_zone_id_seq OWNER TO flowdeck_owner;

--
-- Name: zone_zone_id_seq; Type: SEQUENCE OWNED BY; Schema: cfg; Owner: flowdeck_owner
--

ALTER SEQUENCE cfg.zone_zone_id_seq OWNED BY cfg.zone.zone_id;


--
-- Name: uw_claim; Type: TABLE; Schema: cust; Owner: flowdeck_owner
--

CREATE TABLE cust.uw_claim (
    claim_id bigint NOT NULL,
    claim_no character varying(20),
    trailer_id integer,
    photo_id bigint,
    opened_on date,
    amount numeric(12,3),
    status character varying(10)
);


ALTER TABLE cust.uw_claim OWNER TO flowdeck_owner;

--
-- Name: uw_claim_claim_id_seq; Type: SEQUENCE; Schema: cust; Owner: flowdeck_owner
--

CREATE SEQUENCE cust.uw_claim_claim_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cust.uw_claim_claim_id_seq OWNER TO flowdeck_owner;

--
-- Name: uw_claim_claim_id_seq; Type: SEQUENCE OWNED BY; Schema: cust; Owner: flowdeck_owner
--

ALTER SEQUENCE cust.uw_claim_claim_id_seq OWNED BY cust.uw_claim.claim_id;


--
-- Name: uw_slot_result; Type: TABLE; Schema: cust; Owner: flowdeck_owner
--

CREATE TABLE cust.uw_slot_result (
    result_id bigint NOT NULL,
    run_date date,
    item_id integer,
    loc_code character varying(14),
    score numeric(12,3),
    rank_no integer
);


ALTER TABLE cust.uw_slot_result OWNER TO flowdeck_owner;

--
-- Name: uw_slot_result_result_id_seq; Type: SEQUENCE; Schema: cust; Owner: flowdeck_owner
--

CREATE SEQUENCE cust.uw_slot_result_result_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE cust.uw_slot_result_result_id_seq OWNER TO flowdeck_owner;

--
-- Name: uw_slot_result_result_id_seq; Type: SEQUENCE OWNED BY; Schema: cust; Owner: flowdeck_owner
--

ALTER SEQUENCE cust.uw_slot_result_result_id_seq OWNED BY cust.uw_slot_result.result_id;


--
-- Name: uw_store_calendar; Type: TABLE; Schema: cust; Owner: flowdeck_owner
--

CREATE TABLE cust.uw_store_calendar (
    customer_id integer NOT NULL,
    cal_date date NOT NULL,
    delivery_flag boolean,
    note character varying(80)
);


ALTER TABLE cust.uw_store_calendar OWNER TO flowdeck_owner;

--
-- Name: alert; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.alert (
    alert_id bigint NOT NULL,
    raised_at timestamp without time zone,
    zone_id integer,
    alert_code character varying(16),
    cleared_at timestamp without time zone,
    acked_by integer
);


ALTER TABLE event.alert OWNER TO flowdeck_owner;

--
-- Name: alert_alert_id_seq; Type: SEQUENCE; Schema: event; Owner: flowdeck_owner
--

CREATE SEQUENCE event.alert_alert_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE event.alert_alert_id_seq OWNER TO flowdeck_owner;

--
-- Name: alert_alert_id_seq; Type: SEQUENCE OWNED BY; Schema: event; Owner: flowdeck_owner
--

ALTER SEQUENCE event.alert_alert_id_seq OWNED BY event.alert.alert_id;


--
-- Name: battery_swap; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.battery_swap (
    swap_id bigint NOT NULL,
    device_id integer,
    swapped_at timestamp without time zone,
    level_pct smallint
);


ALTER TABLE event.battery_swap OWNER TO flowdeck_owner;

--
-- Name: battery_swap_swap_id_seq; Type: SEQUENCE; Schema: event; Owner: flowdeck_owner
--

CREATE SEQUENCE event.battery_swap_swap_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE event.battery_swap_swap_id_seq OWNER TO flowdeck_owner;

--
-- Name: battery_swap_swap_id_seq; Type: SEQUENCE OWNED BY; Schema: event; Owner: flowdeck_owner
--

ALTER SEQUENCE event.battery_swap_swap_id_seq OWNED BY event.battery_swap.swap_id;


--
-- Name: conveyor_fault; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault (
    fault_id bigint NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
)
PARTITION BY RANGE (fault_ts);


ALTER TABLE event.conveyor_fault OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_fault_id_seq; Type: SEQUENCE; Schema: event; Owner: flowdeck_owner
--

CREATE SEQUENCE event.conveyor_fault_fault_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE event.conveyor_fault_fault_id_seq OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_fault_id_seq; Type: SEQUENCE OWNED BY; Schema: event; Owner: flowdeck_owner
--

ALTER SEQUENCE event.conveyor_fault_fault_id_seq OWNED BY event.conveyor_fault.fault_id;


--
-- Name: conveyor_fault_p2025_11; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2025_11 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2025_11 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2025_12; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2025_12 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2025_12 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_01; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_01 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_01 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_02; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_02 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_02 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_03; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_03 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_03 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_04; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_04 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_04 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_05; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_05 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_05 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_06; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_06 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_06 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_07; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_07 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_07 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_08; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_08 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_08 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_09; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_09 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_09 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_10; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_10 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_10 OWNER TO flowdeck_owner;

--
-- Name: conveyor_fault_p2026_11; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.conveyor_fault_p2026_11 (
    fault_id bigint DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass) NOT NULL,
    fault_ts timestamp without time zone NOT NULL,
    plc_code character varying(16),
    fault_code character varying(12),
    cleared_ts timestamp without time zone,
    duration_s integer
);


ALTER TABLE event.conveyor_fault_p2026_11 OWNER TO flowdeck_owner;

--
-- Name: divert_event; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event (
    divert_id bigint NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
)
PARTITION BY RANGE (divert_ts);


ALTER TABLE event.divert_event OWNER TO flowdeck_owner;

--
-- Name: divert_event_divert_id_seq; Type: SEQUENCE; Schema: event; Owner: flowdeck_owner
--

CREATE SEQUENCE event.divert_event_divert_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE event.divert_event_divert_id_seq OWNER TO flowdeck_owner;

--
-- Name: divert_event_divert_id_seq; Type: SEQUENCE OWNED BY; Schema: event; Owner: flowdeck_owner
--

ALTER SEQUENCE event.divert_event_divert_id_seq OWNED BY event.divert_event.divert_id;


--
-- Name: divert_event_p2025_11; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2025_11 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2025_11 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2025_12; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2025_12 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2025_12 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_01; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_01 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_01 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_02; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_02 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_02 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_03; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_03 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_03 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_04; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_04 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_04 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_05; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_05 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_05 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_06; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_06 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_06 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_07; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_07 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_07 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_08; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_08 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_08 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_09; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_09 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_09 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_10; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_10 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_10 OWNER TO flowdeck_owner;

--
-- Name: divert_event_p2026_11; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.divert_event_p2026_11 (
    divert_id bigint DEFAULT nextval('event.divert_event_divert_id_seq'::regclass) NOT NULL,
    divert_ts timestamp without time zone NOT NULL,
    sorter_id integer,
    lpn character varying(20),
    planned_lane integer,
    actual_lane integer,
    reason_code character varying(12),
    gap_ms integer
);


ALTER TABLE event.divert_event_p2026_11 OWNER TO flowdeck_owner;

--
-- Name: exception_log; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.exception_log (
    logged_at timestamp without time zone DEFAULT now() NOT NULL,
    source character varying(24),
    severity smallint,
    device_code character varying(24),
    order_ref character varying(24),
    message text,
    detail text
);


ALTER TABLE event.exception_log OWNER TO flowdeck_owner;

--
-- Name: TABLE exception_log; Type: COMMENT; Schema: event; Owner: flowdeck_owner
--

COMMENT ON TABLE event.exception_log IS 'append only - written by all services';


--
-- Name: scan_event; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event (
    scan_id bigint NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
)
PARTITION BY RANGE (scan_ts);


ALTER TABLE event.scan_event OWNER TO flowdeck_owner;

--
-- Name: scan_event_scan_id_seq; Type: SEQUENCE; Schema: event; Owner: flowdeck_owner
--

CREATE SEQUENCE event.scan_event_scan_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE event.scan_event_scan_id_seq OWNER TO flowdeck_owner;

--
-- Name: scan_event_scan_id_seq; Type: SEQUENCE OWNED BY; Schema: event; Owner: flowdeck_owner
--

ALTER SEQUENCE event.scan_event_scan_id_seq OWNED BY event.scan_event.scan_id;


--
-- Name: scan_event_p2025_11; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2025_11 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2025_11 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2025_12; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2025_12 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2025_12 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_01; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_01 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_01 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_02; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_02 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_02 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_03; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_03 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_03 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_04; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_04 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_04 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_05; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_05 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_05 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_06; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_06 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_06 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_07; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_07 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_07 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_08; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_08 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_08 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_09; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_09 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_09 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_10; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_10 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_10 OWNER TO flowdeck_owner;

--
-- Name: scan_event_p2026_11; Type: TABLE; Schema: event; Owner: flowdeck_owner
--

CREATE TABLE event.scan_event_p2026_11 (
    scan_id bigint DEFAULT nextval('event.scan_event_scan_id_seq'::regclass) NOT NULL,
    scan_ts timestamp without time zone DEFAULT now() NOT NULL,
    lpn character varying(20),
    loc_code character varying(14),
    device_code character varying(24),
    operator_id integer,
    scan_type character varying(10),
    order_ref character varying(24),
    result_code smallint,
    reconciled boolean
);


ALTER TABLE event.scan_event_p2026_11 OWNER TO flowdeck_owner;

--
-- Name: host_ack; Type: TABLE; Schema: intf; Owner: flowdeck_owner
--

CREATE TABLE intf.host_ack (
    message_id bigint NOT NULL,
    ack_seq integer NOT NULL,
    ack_code character varying(10),
    status character varying(4) NOT NULL,
    updated_at timestamp without time zone DEFAULT now()
);


ALTER TABLE intf.host_ack OWNER TO flowdeck_owner;

--
-- Name: inbound_message; Type: TABLE; Schema: intf; Owner: flowdeck_owner
--

CREATE TABLE intf.inbound_message (
    message_id bigint NOT NULL,
    source_system character varying(12),
    msg_type character varying(20),
    raw_payload bytea,
    received_at timestamp without time zone DEFAULT now(),
    processed_at timestamp without time zone,
    status character varying(10)
);


ALTER TABLE intf.inbound_message OWNER TO flowdeck_owner;

--
-- Name: inbound_message_message_id_seq; Type: SEQUENCE; Schema: intf; Owner: flowdeck_owner
--

CREATE SEQUENCE intf.inbound_message_message_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE intf.inbound_message_message_id_seq OWNER TO flowdeck_owner;

--
-- Name: inbound_message_message_id_seq; Type: SEQUENCE OWNED BY; Schema: intf; Owner: flowdeck_owner
--

ALTER SEQUENCE intf.inbound_message_message_id_seq OWNED BY intf.inbound_message.message_id;


--
-- Name: item_staging; Type: TABLE; Schema: intf; Owner: flowdeck_owner
--

CREATE TABLE intf.item_staging (
    staging_id bigint NOT NULL,
    batch_no character varying(20),
    item_no character varying(14),
    payload jsonb,
    loaded_at timestamp without time zone DEFAULT now()
);


ALTER TABLE intf.item_staging OWNER TO flowdeck_owner;

--
-- Name: item_staging_staging_id_seq; Type: SEQUENCE; Schema: intf; Owner: flowdeck_owner
--

CREATE SEQUENCE intf.item_staging_staging_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE intf.item_staging_staging_id_seq OWNER TO flowdeck_owner;

--
-- Name: item_staging_staging_id_seq; Type: SEQUENCE OWNED BY; Schema: intf; Owner: flowdeck_owner
--

ALTER SEQUENCE intf.item_staging_staging_id_seq OWNED BY intf.item_staging.staging_id;


--
-- Name: job_run; Type: TABLE; Schema: intf; Owner: flowdeck_owner
--

CREATE TABLE intf.job_run (
    run_id bigint NOT NULL,
    job_name character varying(60),
    started_at timestamp with time zone DEFAULT now(),
    ended_at timestamp with time zone,
    rc integer,
    log_tail text
);


ALTER TABLE intf.job_run OWNER TO flowdeck_owner;

--
-- Name: job_run_run_id_seq; Type: SEQUENCE; Schema: intf; Owner: flowdeck_owner
--

CREATE SEQUENCE intf.job_run_run_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE intf.job_run_run_id_seq OWNER TO flowdeck_owner;

--
-- Name: job_run_run_id_seq; Type: SEQUENCE OWNED BY; Schema: intf; Owner: flowdeck_owner
--

ALTER SEQUENCE intf.job_run_run_id_seq OWNED BY intf.job_run.run_id;


--
-- Name: order_staging; Type: TABLE; Schema: intf; Owner: flowdeck_owner
--

CREATE TABLE intf.order_staging (
    staging_id bigint NOT NULL,
    batch_no character varying(20),
    order_no character varying(20),
    payload jsonb,
    loaded_at timestamp without time zone DEFAULT now()
);


ALTER TABLE intf.order_staging OWNER TO flowdeck_owner;

--
-- Name: order_staging_staging_id_seq; Type: SEQUENCE; Schema: intf; Owner: flowdeck_owner
--

CREATE SEQUENCE intf.order_staging_staging_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE intf.order_staging_staging_id_seq OWNER TO flowdeck_owner;

--
-- Name: order_staging_staging_id_seq; Type: SEQUENCE OWNED BY; Schema: intf; Owner: flowdeck_owner
--

ALTER SEQUENCE intf.order_staging_staging_id_seq OWNED BY intf.order_staging.staging_id;


--
-- Name: outbound_message; Type: TABLE; Schema: intf; Owner: flowdeck_owner
--

CREATE TABLE intf.outbound_message (
    message_id bigint NOT NULL,
    target_system character varying(12),
    msg_type character varying(20),
    ref_no character varying(24),
    body jsonb,
    created_at timestamp without time zone DEFAULT now(),
    sent_at timestamp without time zone,
    status character varying(10)
);


ALTER TABLE intf.outbound_message OWNER TO flowdeck_owner;

--
-- Name: outbound_message_message_id_seq; Type: SEQUENCE; Schema: intf; Owner: flowdeck_owner
--

CREATE SEQUENCE intf.outbound_message_message_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE intf.outbound_message_message_id_seq OWNER TO flowdeck_owner;

--
-- Name: outbound_message_message_id_seq; Type: SEQUENCE OWNED BY; Schema: intf; Owner: flowdeck_owner
--

ALTER SEQUENCE intf.outbound_message_message_id_seq OWNED BY intf.outbound_message.message_id;


--
-- Name: adjustment; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.adjustment (
    adjustment_id bigint NOT NULL,
    item_id integer,
    loc_id integer,
    lot_id bigint,
    qty numeric(12,3),
    reason_code character varying(12),
    operator_id integer,
    adjusted_at timestamp without time zone,
    note text
);


ALTER TABLE inv.adjustment OWNER TO flowdeck_owner;

--
-- Name: adjustment_adjustment_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.adjustment_adjustment_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.adjustment_adjustment_id_seq OWNER TO flowdeck_owner;

--
-- Name: adjustment_adjustment_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.adjustment_adjustment_id_seq OWNED BY inv.adjustment.adjustment_id;


--
-- Name: cycle_count; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.cycle_count (
    count_id bigint NOT NULL,
    loc_id integer,
    item_id integer,
    expected_qty numeric(12,3),
    counted_qty numeric(12,3),
    operator_id integer,
    counted_at timestamp without time zone,
    status character varying(10)
);


ALTER TABLE inv.cycle_count OWNER TO flowdeck_owner;

--
-- Name: cycle_count_count_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.cycle_count_count_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.cycle_count_count_id_seq OWNER TO flowdeck_owner;

--
-- Name: cycle_count_count_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.cycle_count_count_id_seq OWNED BY inv.cycle_count.count_id;


--
-- Name: hold; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.hold (
    hold_id bigint NOT NULL,
    lot_id bigint,
    hold_code character varying(12),
    placed_by character varying(40),
    placed_at timestamp with time zone,
    released_at timestamp with time zone
);


ALTER TABLE inv.hold OWNER TO flowdeck_owner;

--
-- Name: hold_hold_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.hold_hold_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.hold_hold_id_seq OWNER TO flowdeck_owner;

--
-- Name: hold_hold_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.hold_hold_id_seq OWNED BY inv.hold.hold_id;


--
-- Name: item; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.item (
    item_id integer NOT NULL,
    item_no character varying(14),
    gtin character varying(14),
    description character varying(80),
    uom character varying(6),
    case_cube numeric(12,3),
    case_weight numeric(12,3),
    temp_class character varying(8),
    shelf_life_days integer,
    active boolean
);


ALTER TABLE inv.item OWNER TO flowdeck_owner;

--
-- Name: item_item_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.item_item_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.item_item_id_seq OWNER TO flowdeck_owner;

--
-- Name: item_item_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.item_item_id_seq OWNED BY inv.item.item_id;


--
-- Name: item_slot; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.item_slot (
    slot_id integer NOT NULL,
    item_id integer,
    loc_id integer,
    min_qty numeric(12,3),
    max_qty numeric(12,3),
    effective date
);


ALTER TABLE inv.item_slot OWNER TO flowdeck_owner;

--
-- Name: item_slot_slot_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.item_slot_slot_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.item_slot_slot_id_seq OWNER TO flowdeck_owner;

--
-- Name: item_slot_slot_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.item_slot_slot_id_seq OWNED BY inv.item_slot.slot_id;


--
-- Name: item_uom; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.item_uom (
    item_id integer NOT NULL,
    uom character varying(6) NOT NULL,
    qty_per numeric(12,3),
    length_in numeric(12,3),
    width_in numeric(12,3),
    height_in numeric(12,3)
);


ALTER TABLE inv.item_uom OWNER TO flowdeck_owner;

--
-- Name: lot; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.lot (
    lot_id bigint NOT NULL,
    item_id integer,
    lot_no character varying(24),
    receive_date date,
    expire_date date,
    hold_flag boolean
);


ALTER TABLE inv.lot OWNER TO flowdeck_owner;

--
-- Name: lot_alias; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.lot_alias (
    item_id integer NOT NULL,
    alias_code character varying(24),
    lot_no character varying(24) NOT NULL,
    updated_at timestamp without time zone DEFAULT now()
);


ALTER TABLE inv.lot_alias OWNER TO flowdeck_owner;

--
-- Name: lot_lot_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.lot_lot_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.lot_lot_id_seq OWNER TO flowdeck_owner;

--
-- Name: lot_lot_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.lot_lot_id_seq OWNED BY inv.lot.lot_id;


--
-- Name: lpn; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.lpn (
    lpn_id bigint NOT NULL,
    lpn character varying(20),
    parent_lpn character varying(20),
    item_id integer,
    lot_id bigint,
    loc_id integer,
    qty numeric(12,3),
    status character varying(10),
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone DEFAULT now()
);


ALTER TABLE inv.lpn OWNER TO flowdeck_owner;

--
-- Name: lpn_lpn_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.lpn_lpn_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.lpn_lpn_id_seq OWNER TO flowdeck_owner;

--
-- Name: lpn_lpn_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.lpn_lpn_id_seq OWNED BY inv.lpn.lpn_id;


--
-- Name: movement; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.movement (
    movement_id bigint NOT NULL,
    lpn character varying(20),
    item_id integer,
    from_loc character varying(14),
    to_loc character varying(14),
    qty numeric(12,3),
    operator_id integer,
    moved_at timestamp without time zone DEFAULT now(),
    reason_code character varying(12),
    ref_no character varying(24)
);


ALTER TABLE inv.movement OWNER TO flowdeck_owner;

--
-- Name: movement_movement_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.movement_movement_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.movement_movement_id_seq OWNER TO flowdeck_owner;

--
-- Name: movement_movement_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.movement_movement_id_seq OWNED BY inv.movement.movement_id;


--
-- Name: on_hand; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.on_hand (
    on_hand_id bigint NOT NULL,
    loc_id integer,
    item_id integer,
    lot_id bigint,
    qty numeric(12,3),
    alloc_qty numeric(12,3),
    updated_at timestamp without time zone DEFAULT now()
);


ALTER TABLE inv.on_hand OWNER TO flowdeck_owner;

--
-- Name: on_hand_on_hand_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.on_hand_on_hand_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.on_hand_on_hand_id_seq OWNER TO flowdeck_owner;

--
-- Name: on_hand_on_hand_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.on_hand_on_hand_id_seq OWNED BY inv.on_hand.on_hand_id;


--
-- Name: replen_task; Type: TABLE; Schema: inv; Owner: flowdeck_owner
--

CREATE TABLE inv.replen_task (
    replen_id bigint NOT NULL,
    item_id integer,
    from_loc integer,
    to_loc integer,
    qty numeric(12,3),
    priority integer,
    status character varying(10),
    created_at timestamp without time zone DEFAULT now(),
    done_at timestamp without time zone
);


ALTER TABLE inv.replen_task OWNER TO flowdeck_owner;

--
-- Name: replen_task_replen_id_seq; Type: SEQUENCE; Schema: inv; Owner: flowdeck_owner
--

CREATE SEQUENCE inv.replen_task_replen_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE inv.replen_task_replen_id_seq OWNER TO flowdeck_owner;

--
-- Name: replen_task_replen_id_seq; Type: SEQUENCE OWNED BY; Schema: inv; Owner: flowdeck_owner
--

ALTER SEQUENCE inv.replen_task_replen_id_seq OWNED BY inv.replen_task.replen_id;


--
-- Name: v_available; Type: VIEW; Schema: inv; Owner: flowdeck_owner
--

CREATE VIEW inv.v_available AS
 SELECT on_hand.loc_id,
    on_hand.item_id,
    on_hand.lot_id,
    (on_hand.qty - on_hand.alloc_qty) AS available
   FROM inv.on_hand
  WHERE (on_hand.qty > on_hand.alloc_qty);


ALTER VIEW inv.v_available OWNER TO flowdeck_owner;

--
-- Name: label_print_log; Type: TABLE; Schema: lab; Owner: flowdeck_owner
--

CREATE TABLE lab.label_print_log (
    print_id bigint NOT NULL,
    lpn character varying(20),
    template_code character varying(30),
    printer_code character varying(20),
    printed_at timestamp without time zone,
    operator_id integer,
    reprint boolean,
    zpl_hash character varying(40)
);


ALTER TABLE lab.label_print_log OWNER TO flowdeck_owner;

--
-- Name: label_print_log_print_id_seq; Type: SEQUENCE; Schema: lab; Owner: flowdeck_owner
--

CREATE SEQUENCE lab.label_print_log_print_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lab.label_print_log_print_id_seq OWNER TO flowdeck_owner;

--
-- Name: label_print_log_print_id_seq; Type: SEQUENCE OWNED BY; Schema: lab; Owner: flowdeck_owner
--

ALTER SEQUENCE lab.label_print_log_print_id_seq OWNED BY lab.label_print_log.print_id;


--
-- Name: label_queue; Type: TABLE; Schema: lab; Owner: flowdeck_owner
--

CREATE TABLE lab.label_queue (
    queue_id bigint NOT NULL,
    printer_code character varying(20),
    zpl text,
    priority integer,
    queued_at timestamp without time zone DEFAULT now()
);


ALTER TABLE lab.label_queue OWNER TO flowdeck_owner;

--
-- Name: label_queue_queue_id_seq; Type: SEQUENCE; Schema: lab; Owner: flowdeck_owner
--

CREATE SEQUENCE lab.label_queue_queue_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lab.label_queue_queue_id_seq OWNER TO flowdeck_owner;

--
-- Name: label_queue_queue_id_seq; Type: SEQUENCE OWNED BY; Schema: lab; Owner: flowdeck_owner
--

ALTER SEQUENCE lab.label_queue_queue_id_seq OWNED BY lab.label_queue.queue_id;


--
-- Name: serial_block; Type: TABLE; Schema: lab; Owner: flowdeck_owner
--

CREATE TABLE lab.serial_block (
    block_id integer NOT NULL,
    prefix character varying(12),
    next_serial bigint,
    end_serial bigint
);


ALTER TABLE lab.serial_block OWNER TO flowdeck_owner;

--
-- Name: serial_block_block_id_seq; Type: SEQUENCE; Schema: lab; Owner: flowdeck_owner
--

CREATE SEQUENCE lab.serial_block_block_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE lab.serial_block_block_id_seq OWNER TO flowdeck_owner;

--
-- Name: serial_block_block_id_seq; Type: SEQUENCE OWNED BY; Schema: lab; Owner: flowdeck_owner
--

ALTER SEQUENCE lab.serial_block_block_id_seq OWNED BY lab.serial_block.block_id;


--
-- Name: allocation; Type: TABLE; Schema: ord; Owner: flowdeck_owner
--

CREATE TABLE ord.allocation (
    allocation_id bigint NOT NULL,
    order_line_id bigint,
    lpn_id bigint,
    qty numeric(12,3),
    created_at timestamp without time zone DEFAULT now()
);


ALTER TABLE ord.allocation OWNER TO flowdeck_owner;

--
-- Name: allocation_allocation_id_seq; Type: SEQUENCE; Schema: ord; Owner: flowdeck_owner
--

CREATE SEQUENCE ord.allocation_allocation_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ord.allocation_allocation_id_seq OWNER TO flowdeck_owner;

--
-- Name: allocation_allocation_id_seq; Type: SEQUENCE OWNED BY; Schema: ord; Owner: flowdeck_owner
--

ALTER SEQUENCE ord.allocation_allocation_id_seq OWNED BY ord.allocation.allocation_id;


--
-- Name: customer; Type: TABLE; Schema: ord; Owner: flowdeck_owner
--

CREATE TABLE ord.customer (
    customer_id integer NOT NULL,
    customer_no character varying(12),
    name character varying(80),
    route_code character varying(12),
    stop_seq integer,
    active boolean
);


ALTER TABLE ord.customer OWNER TO flowdeck_owner;

--
-- Name: customer_customer_id_seq; Type: SEQUENCE; Schema: ord; Owner: flowdeck_owner
--

CREATE SEQUENCE ord.customer_customer_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ord.customer_customer_id_seq OWNER TO flowdeck_owner;

--
-- Name: customer_customer_id_seq; Type: SEQUENCE OWNED BY; Schema: ord; Owner: flowdeck_owner
--

ALTER SEQUENCE ord.customer_customer_id_seq OWNED BY ord.customer.customer_id;


--
-- Name: order_header; Type: TABLE; Schema: ord; Owner: flowdeck_owner
--

CREATE TABLE ord.order_header (
    order_id bigint NOT NULL,
    order_no character varying(20),
    customer_id integer,
    route_code character varying(12),
    order_date date,
    ship_date date,
    status character varying(10),
    created_at timestamp without time zone DEFAULT now()
);


ALTER TABLE ord.order_header OWNER TO flowdeck_owner;

--
-- Name: order_header_order_id_seq; Type: SEQUENCE; Schema: ord; Owner: flowdeck_owner
--

CREATE SEQUENCE ord.order_header_order_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ord.order_header_order_id_seq OWNER TO flowdeck_owner;

--
-- Name: order_header_order_id_seq; Type: SEQUENCE OWNED BY; Schema: ord; Owner: flowdeck_owner
--

ALTER SEQUENCE ord.order_header_order_id_seq OWNED BY ord.order_header.order_id;


--
-- Name: order_line; Type: TABLE; Schema: ord; Owner: flowdeck_owner
--

CREATE TABLE ord.order_line (
    order_line_id bigint NOT NULL,
    order_id bigint,
    line_no integer,
    item_id integer,
    ordered_qty numeric(12,3),
    shipped_qty numeric(12,3),
    uom character varying(6),
    status character varying(10)
);


ALTER TABLE ord.order_line OWNER TO flowdeck_owner;

--
-- Name: order_line_order_line_id_seq; Type: SEQUENCE; Schema: ord; Owner: flowdeck_owner
--

CREATE SEQUENCE ord.order_line_order_line_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ord.order_line_order_line_id_seq OWNER TO flowdeck_owner;

--
-- Name: order_line_order_line_id_seq; Type: SEQUENCE OWNED BY; Schema: ord; Owner: flowdeck_owner
--

ALTER SEQUENCE ord.order_line_order_line_id_seq OWNED BY ord.order_line.order_line_id;


--
-- Name: order_note; Type: TABLE; Schema: ord; Owner: flowdeck_owner
--

CREATE TABLE ord.order_note (
    note_id bigint NOT NULL,
    order_id bigint,
    note_text text,
    created_by character varying(40),
    created_at timestamp with time zone DEFAULT now()
);


ALTER TABLE ord.order_note OWNER TO flowdeck_owner;

--
-- Name: order_note_note_id_seq; Type: SEQUENCE; Schema: ord; Owner: flowdeck_owner
--

CREATE SEQUENCE ord.order_note_note_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ord.order_note_note_id_seq OWNER TO flowdeck_owner;

--
-- Name: order_note_note_id_seq; Type: SEQUENCE OWNED BY; Schema: ord; Owner: flowdeck_owner
--

ALTER SEQUENCE ord.order_note_note_id_seq OWNED BY ord.order_note.note_id;


--
-- Name: route; Type: TABLE; Schema: ord; Owner: flowdeck_owner
--

CREATE TABLE ord.route (
    route_id integer NOT NULL,
    route_code character varying(12),
    carrier_code character varying(10),
    depart_time character varying(8)
);


ALTER TABLE ord.route OWNER TO flowdeck_owner;

--
-- Name: route_route_id_seq; Type: SEQUENCE; Schema: ord; Owner: flowdeck_owner
--

CREATE SEQUENCE ord.route_route_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ord.route_route_id_seq OWNER TO flowdeck_owner;

--
-- Name: route_route_id_seq; Type: SEQUENCE OWNED BY; Schema: ord; Owner: flowdeck_owner
--

ALTER SEQUENCE ord.route_route_id_seq OWNED BY ord.route.route_id;


--
-- Name: substitution; Type: TABLE; Schema: ord; Owner: flowdeck_owner
--

CREATE TABLE ord.substitution (
    substitution_id bigint NOT NULL,
    order_line_id bigint,
    sub_item_id integer,
    qty numeric(12,3),
    approved_by character varying(40)
);


ALTER TABLE ord.substitution OWNER TO flowdeck_owner;

--
-- Name: substitution_substitution_id_seq; Type: SEQUENCE; Schema: ord; Owner: flowdeck_owner
--

CREATE SEQUENCE ord.substitution_substitution_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ord.substitution_substitution_id_seq OWNER TO flowdeck_owner;

--
-- Name: substitution_substitution_id_seq; Type: SEQUENCE OWNED BY; Schema: ord; Owner: flowdeck_owner
--

ALTER SEQUENCE ord.substitution_substitution_id_seq OWNED BY ord.substitution.substitution_id;


--
-- Name: assignment; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.assignment (
    assignment_id bigint NOT NULL,
    wave_id integer,
    operator_id integer,
    zone_id integer,
    status character varying(10),
    started_at timestamp without time zone DEFAULT now(),
    ended_at timestamp without time zone
);


ALTER TABLE pick.assignment OWNER TO flowdeck_owner;

--
-- Name: assignment_assignment_id_seq; Type: SEQUENCE; Schema: pick; Owner: flowdeck_owner
--

CREATE SEQUENCE pick.assignment_assignment_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE pick.assignment_assignment_id_seq OWNER TO flowdeck_owner;

--
-- Name: assignment_assignment_id_seq; Type: SEQUENCE OWNED BY; Schema: pick; Owner: flowdeck_owner
--

ALTER SEQUENCE pick.assignment_assignment_id_seq OWNED BY pick.assignment.assignment_id;


--
-- Name: labor_std; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.labor_std (
    std_id integer NOT NULL,
    zone_id integer,
    task_type character varying(16),
    units_per_hour numeric(12,3),
    effective date
);


ALTER TABLE pick.labor_std OWNER TO flowdeck_owner;

--
-- Name: labor_std_std_id_seq; Type: SEQUENCE; Schema: pick; Owner: flowdeck_owner
--

CREATE SEQUENCE pick.labor_std_std_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE pick.labor_std_std_id_seq OWNER TO flowdeck_owner;

--
-- Name: labor_std_std_id_seq; Type: SEQUENCE OWNED BY; Schema: pick; Owner: flowdeck_owner
--

ALTER SEQUENCE pick.labor_std_std_id_seq OWNED BY pick.labor_std.std_id;


--
-- Name: pick_task; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task (
    task_id bigint NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
)
PARTITION BY RANGE (wave_date);


ALTER TABLE pick.pick_task OWNER TO flowdeck_owner;

--
-- Name: pick_task_task_id_seq; Type: SEQUENCE; Schema: pick; Owner: flowdeck_owner
--

CREATE SEQUENCE pick.pick_task_task_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE pick.pick_task_task_id_seq OWNER TO flowdeck_owner;

--
-- Name: pick_task_task_id_seq; Type: SEQUENCE OWNED BY; Schema: pick; Owner: flowdeck_owner
--

ALTER SEQUENCE pick.pick_task_task_id_seq OWNED BY pick.pick_task.task_id;


--
-- Name: pick_task_p2025_11; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2025_11 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2025_11 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2025_12; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2025_12 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2025_12 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_01; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_01 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_01 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_02; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_02 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_02 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_03; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_03 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_03 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_04; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_04 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_04 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_05; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_05 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_05 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_06; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_06 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_06 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_07; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_07 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_07 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_08; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_08 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_08 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_09; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_09 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_09 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_10; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_10 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_10 OWNER TO flowdeck_owner;

--
-- Name: pick_task_p2026_11; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.pick_task_p2026_11 (
    task_id bigint DEFAULT nextval('pick.pick_task_task_id_seq'::regclass) NOT NULL,
    wave_date date NOT NULL,
    wave_id integer,
    order_line_id bigint,
    item_id integer,
    from_loc character varying(14),
    lpn character varying(20),
    qty numeric(12,3),
    operator_id integer,
    status character varying(10),
    picked_at timestamp without time zone
);


ALTER TABLE pick.pick_task_p2026_11 OWNER TO flowdeck_owner;

--
-- Name: short_pick; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.short_pick (
    short_id bigint NOT NULL,
    task_id bigint,
    item_id integer,
    short_qty numeric(12,3),
    reason_code character varying(12),
    recorded_at timestamp without time zone
);


ALTER TABLE pick.short_pick OWNER TO flowdeck_owner;

--
-- Name: short_pick_short_id_seq; Type: SEQUENCE; Schema: pick; Owner: flowdeck_owner
--

CREATE SEQUENCE pick.short_pick_short_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE pick.short_pick_short_id_seq OWNER TO flowdeck_owner;

--
-- Name: short_pick_short_id_seq; Type: SEQUENCE OWNED BY; Schema: pick; Owner: flowdeck_owner
--

ALTER SEQUENCE pick.short_pick_short_id_seq OWNED BY pick.short_pick.short_id;


--
-- Name: tote; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.tote (
    tote_id integer NOT NULL,
    tote_barcode character varying(20),
    tote_type character varying(8),
    last_wave_id integer,
    status character varying(10)
);


ALTER TABLE pick.tote OWNER TO flowdeck_owner;

--
-- Name: tote_tote_id_seq; Type: SEQUENCE; Schema: pick; Owner: flowdeck_owner
--

CREATE SEQUENCE pick.tote_tote_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE pick.tote_tote_id_seq OWNER TO flowdeck_owner;

--
-- Name: tote_tote_id_seq; Type: SEQUENCE OWNED BY; Schema: pick; Owner: flowdeck_owner
--

ALTER SEQUENCE pick.tote_tote_id_seq OWNED BY pick.tote.tote_id;


--
-- Name: voice_session; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.voice_session (
    session_id bigint NOT NULL,
    operator_id integer,
    headset_id character varying(20),
    started_at timestamp without time zone DEFAULT now(),
    ended_at timestamp without time zone,
    dialog_version character varying(12)
);


ALTER TABLE pick.voice_session OWNER TO flowdeck_owner;

--
-- Name: voice_session_session_id_seq; Type: SEQUENCE; Schema: pick; Owner: flowdeck_owner
--

CREATE SEQUENCE pick.voice_session_session_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE pick.voice_session_session_id_seq OWNER TO flowdeck_owner;

--
-- Name: voice_session_session_id_seq; Type: SEQUENCE OWNED BY; Schema: pick; Owner: flowdeck_owner
--

ALTER SEQUENCE pick.voice_session_session_id_seq OWNED BY pick.voice_session.session_id;


--
-- Name: wave; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.wave (
    wave_id integer NOT NULL,
    wave_no character varying(16),
    wave_date date,
    status character varying(10),
    released_at timestamp without time zone,
    closed_at timestamp without time zone
);


ALTER TABLE pick.wave OWNER TO flowdeck_owner;

--
-- Name: wave_order; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.wave_order (
    wave_id integer NOT NULL,
    order_id bigint NOT NULL,
    seq_no integer
);


ALTER TABLE pick.wave_order OWNER TO flowdeck_owner;

--
-- Name: wave_release_queue; Type: TABLE; Schema: pick; Owner: flowdeck_owner
--

CREATE TABLE pick.wave_release_queue (
    wave_id integer NOT NULL,
    seq_no integer NOT NULL,
    zone_id integer,
    state character varying(10),
    claimed_by character varying(24),
    claimed_at timestamp without time zone
);


ALTER TABLE pick.wave_release_queue OWNER TO flowdeck_owner;

--
-- Name: wave_wave_id_seq; Type: SEQUENCE; Schema: pick; Owner: flowdeck_owner
--

CREATE SEQUENCE pick.wave_wave_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE pick.wave_wave_id_seq OWNER TO flowdeck_owner;

--
-- Name: wave_wave_id_seq; Type: SEQUENCE OWNED BY; Schema: pick; Owner: flowdeck_owner
--

ALTER SEQUENCE pick.wave_wave_id_seq OWNED BY pick.wave.wave_id;


--
-- Name: appointment; Type: TABLE; Schema: recv; Owner: flowdeck_owner
--

CREATE TABLE recv.appointment (
    appt_id bigint NOT NULL,
    vendor_no character varying(12),
    door_no character varying(8),
    start_at timestamp without time zone,
    end_at timestamp without time zone,
    status character varying(10)
);


ALTER TABLE recv.appointment OWNER TO flowdeck_owner;

--
-- Name: appointment_appt_id_seq; Type: SEQUENCE; Schema: recv; Owner: flowdeck_owner
--

CREATE SEQUENCE recv.appointment_appt_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE recv.appointment_appt_id_seq OWNER TO flowdeck_owner;

--
-- Name: appointment_appt_id_seq; Type: SEQUENCE OWNED BY; Schema: recv; Owner: flowdeck_owner
--

ALTER SEQUENCE recv.appointment_appt_id_seq OWNED BY recv.appointment.appt_id;


--
-- Name: damage_photo; Type: TABLE; Schema: recv; Owner: flowdeck_owner
--

CREATE TABLE recv.damage_photo (
    photo_id bigint NOT NULL,
    receipt_id bigint,
    lpn character varying(20),
    taken_at timestamp without time zone DEFAULT now(),
    image_lo oid,
    note text
);


ALTER TABLE recv.damage_photo OWNER TO flowdeck_owner;

--
-- Name: COLUMN damage_photo.image_lo; Type: COMMENT; Schema: recv; Owner: flowdeck_owner
--

COMMENT ON COLUMN recv.damage_photo.image_lo IS 'handle returned by lo_create(), written by FlowDeck DocStore';


--
-- Name: damage_photo_photo_id_seq; Type: SEQUENCE; Schema: recv; Owner: flowdeck_owner
--

CREATE SEQUENCE recv.damage_photo_photo_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE recv.damage_photo_photo_id_seq OWNER TO flowdeck_owner;

--
-- Name: damage_photo_photo_id_seq; Type: SEQUENCE OWNED BY; Schema: recv; Owner: flowdeck_owner
--

ALTER SEQUENCE recv.damage_photo_photo_id_seq OWNED BY recv.damage_photo.photo_id;


--
-- Name: po_line; Type: TABLE; Schema: recv; Owner: flowdeck_owner
--

CREATE TABLE recv.po_line (
    po_line_id bigint NOT NULL,
    po_id bigint,
    line_no integer,
    item_id integer,
    ordered_qty numeric(12,3),
    received_qty numeric(12,3)
);


ALTER TABLE recv.po_line OWNER TO flowdeck_owner;

--
-- Name: po_line_po_line_id_seq; Type: SEQUENCE; Schema: recv; Owner: flowdeck_owner
--

CREATE SEQUENCE recv.po_line_po_line_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE recv.po_line_po_line_id_seq OWNER TO flowdeck_owner;

--
-- Name: po_line_po_line_id_seq; Type: SEQUENCE OWNED BY; Schema: recv; Owner: flowdeck_owner
--

ALTER SEQUENCE recv.po_line_po_line_id_seq OWNED BY recv.po_line.po_line_id;


--
-- Name: purchase_order; Type: TABLE; Schema: recv; Owner: flowdeck_owner
--

CREATE TABLE recv.purchase_order (
    po_id bigint NOT NULL,
    po_no character varying(16),
    vendor_no character varying(12),
    due_date date,
    status character varying(10)
);


ALTER TABLE recv.purchase_order OWNER TO flowdeck_owner;

--
-- Name: purchase_order_po_id_seq; Type: SEQUENCE; Schema: recv; Owner: flowdeck_owner
--

CREATE SEQUENCE recv.purchase_order_po_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE recv.purchase_order_po_id_seq OWNER TO flowdeck_owner;

--
-- Name: purchase_order_po_id_seq; Type: SEQUENCE OWNED BY; Schema: recv; Owner: flowdeck_owner
--

ALTER SEQUENCE recv.purchase_order_po_id_seq OWNED BY recv.purchase_order.po_id;


--
-- Name: receipt; Type: TABLE; Schema: recv; Owner: flowdeck_owner
--

CREATE TABLE recv.receipt (
    receipt_id bigint NOT NULL,
    po_id bigint,
    door_no character varying(8),
    arrived_at timestamp without time zone,
    closed_at timestamp without time zone,
    carrier_code character varying(10)
);


ALTER TABLE recv.receipt OWNER TO flowdeck_owner;

--
-- Name: receipt_line; Type: TABLE; Schema: recv; Owner: flowdeck_owner
--

CREATE TABLE recv.receipt_line (
    receipt_line_id bigint NOT NULL,
    receipt_id bigint,
    item_id integer,
    lpn character varying(20),
    lot_no character varying(24),
    qty numeric(12,3),
    received_at timestamp without time zone DEFAULT now()
);


ALTER TABLE recv.receipt_line OWNER TO flowdeck_owner;

--
-- Name: receipt_line_receipt_line_id_seq; Type: SEQUENCE; Schema: recv; Owner: flowdeck_owner
--

CREATE SEQUENCE recv.receipt_line_receipt_line_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE recv.receipt_line_receipt_line_id_seq OWNER TO flowdeck_owner;

--
-- Name: receipt_line_receipt_line_id_seq; Type: SEQUENCE OWNED BY; Schema: recv; Owner: flowdeck_owner
--

ALTER SEQUENCE recv.receipt_line_receipt_line_id_seq OWNED BY recv.receipt_line.receipt_line_id;


--
-- Name: receipt_receipt_id_seq; Type: SEQUENCE; Schema: recv; Owner: flowdeck_owner
--

CREATE SEQUENCE recv.receipt_receipt_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE recv.receipt_receipt_id_seq OWNER TO flowdeck_owner;

--
-- Name: receipt_receipt_id_seq; Type: SEQUENCE OWNED BY; Schema: recv; Owner: flowdeck_owner
--

ALTER SEQUENCE recv.receipt_receipt_id_seq OWNED BY recv.receipt.receipt_id;


--
-- Name: daily_lane_totals; Type: TABLE; Schema: rpt; Owner: flowdeck_owner
--

CREATE TABLE rpt.daily_lane_totals (
    ship_date date NOT NULL,
    sorter_code character varying(12),
    lane_no integer,
    cartons integer,
    no_reads integer
);


ALTER TABLE rpt.daily_lane_totals OWNER TO flowdeck_owner;

--
-- Name: TABLE daily_lane_totals; Type: COMMENT; Schema: rpt; Owner: flowdeck_owner
--

COMMENT ON TABLE rpt.daily_lane_totals IS 'rebuilt 03:30 nightly by rpt job (truncate + insert)';


--
-- Name: hourly_throughput; Type: TABLE; Schema: rpt; Owner: flowdeck_owner
--

CREATE TABLE rpt.hourly_throughput (
    bucket_start timestamp without time zone NOT NULL,
    zone_id integer NOT NULL,
    units integer,
    labor_hours numeric(12,3)
);


ALTER TABLE rpt.hourly_throughput OWNER TO flowdeck_owner;

--
-- Name: load_plan; Type: TABLE; Schema: ship; Owner: flowdeck_owner
--

CREATE TABLE ship.load_plan (
    load_plan_id integer NOT NULL,
    route_code character varying(12),
    ship_date date,
    trailer_id integer,
    planned_cube numeric(12,3),
    status character varying(10)
);


ALTER TABLE ship.load_plan OWNER TO flowdeck_owner;

--
-- Name: mv_claims_by_route; Type: MATERIALIZED VIEW; Schema: rpt; Owner: flowdeck_owner
--

CREATE MATERIALIZED VIEW rpt.mv_claims_by_route AS
 SELECT l.route_code,
    date_trunc('month'::text, (c.opened_on)::timestamp without time zone) AS month_start,
    count(*) AS claims,
    sum(c.amount) AS amount
   FROM (cust.uw_claim c
     JOIN ship.load_plan l ON ((l.trailer_id = c.trailer_id)))
  GROUP BY l.route_code, (date_trunc('month'::text, (c.opened_on)::timestamp without time zone))
  WITH NO DATA;


ALTER MATERIALIZED VIEW rpt.mv_claims_by_route OWNER TO flowdeck_owner;

--
-- Name: mv_item_velocity; Type: MATERIALIZED VIEW; Schema: rpt; Owner: flowdeck_owner
--

CREATE MATERIALIZED VIEW rpt.mv_item_velocity AS
 SELECT t.item_id,
    date_trunc('week'::text, t.picked_at) AS week_start,
    count(*) AS lines,
    sum(t.qty) AS units
   FROM pick.pick_task t
  GROUP BY t.item_id, (date_trunc('week'::text, t.picked_at))
  WITH NO DATA;


ALTER MATERIALIZED VIEW rpt.mv_item_velocity OWNER TO flowdeck_owner;

--
-- Name: mv_lane_accuracy; Type: MATERIALIZED VIEW; Schema: rpt; Owner: flowdeck_owner
--

CREATE MATERIALIZED VIEW rpt.mv_lane_accuracy AS
 SELECT d.sorter_id,
    d.planned_lane,
    (d.divert_ts)::date AS divert_date,
    count(*) AS diverts,
    count(*) FILTER (WHERE (d.planned_lane = d.actual_lane)) AS on_lane
   FROM event.divert_event d
  GROUP BY d.sorter_id, d.planned_lane, ((d.divert_ts)::date)
  WITH NO DATA;


ALTER MATERIALIZED VIEW rpt.mv_lane_accuracy OWNER TO flowdeck_owner;

--
-- Name: operator_day; Type: TABLE; Schema: rpt; Owner: flowdeck_owner
--

CREATE TABLE rpt.operator_day (
    work_date date NOT NULL,
    operator_id integer NOT NULL,
    units integer,
    hours numeric(12,3),
    pct_std numeric(12,3)
);


ALTER TABLE rpt.operator_day OWNER TO flowdeck_owner;

--
-- Name: plc_heartbeat; Type: TABLE; Schema: rt; Owner: flowdeck_owner
--

CREATE UNLOGGED TABLE rt.plc_heartbeat (
    plc_code character varying(16) NOT NULL,
    last_beat_at timestamp without time zone,
    cycle_ms integer
);


ALTER TABLE rt.plc_heartbeat OWNER TO flowdeck_owner;

--
-- Name: tote_position; Type: TABLE; Schema: rt; Owner: flowdeck_owner
--

CREATE UNLOGGED TABLE rt.tote_position (
    tote_barcode character varying(20) NOT NULL,
    node_code character varying(16),
    target_lane integer,
    last_read_at timestamp without time zone,
    plc_seq bigint
);


ALTER TABLE rt.tote_position OWNER TO flowdeck_owner;

--
-- Name: TABLE tote_position; Type: COMMENT; Schema: rt; Owner: flowdeck_owner
--

COMMENT ON TABLE rt.tote_position IS 'last known node per tote, from PLC bridge';


--
-- Name: bol; Type: TABLE; Schema: ship; Owner: flowdeck_owner
--

CREATE TABLE ship.bol (
    bol_id bigint NOT NULL,
    bol_no character varying(20),
    trailer_id integer,
    printed_at timestamp without time zone,
    signed_by character varying(60)
);


ALTER TABLE ship.bol OWNER TO flowdeck_owner;

--
-- Name: bol_bol_id_seq; Type: SEQUENCE; Schema: ship; Owner: flowdeck_owner
--

CREATE SEQUENCE ship.bol_bol_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ship.bol_bol_id_seq OWNER TO flowdeck_owner;

--
-- Name: bol_bol_id_seq; Type: SEQUENCE OWNED BY; Schema: ship; Owner: flowdeck_owner
--

ALTER SEQUENCE ship.bol_bol_id_seq OWNED BY ship.bol.bol_id;


--
-- Name: carton; Type: TABLE; Schema: ship; Owner: flowdeck_owner
--

CREATE TABLE ship.carton (
    carton_id bigint NOT NULL,
    carton_lpn character varying(20),
    order_id bigint,
    route_code character varying(12),
    weight numeric(12,3),
    cube numeric(12,3),
    packed_at timestamp without time zone,
    loaded_at timestamp without time zone DEFAULT now(),
    trailer_id integer,
    status character varying(10)
);


ALTER TABLE ship.carton OWNER TO flowdeck_owner;

--
-- Name: carton_carton_id_seq; Type: SEQUENCE; Schema: ship; Owner: flowdeck_owner
--

CREATE SEQUENCE ship.carton_carton_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ship.carton_carton_id_seq OWNER TO flowdeck_owner;

--
-- Name: carton_carton_id_seq; Type: SEQUENCE OWNED BY; Schema: ship; Owner: flowdeck_owner
--

ALTER SEQUENCE ship.carton_carton_id_seq OWNED BY ship.carton.carton_id;


--
-- Name: load_photo; Type: TABLE; Schema: ship; Owner: flowdeck_owner
--

CREATE TABLE ship.load_photo (
    photo_id bigint NOT NULL,
    trailer_id integer,
    carton_lpn character varying(20),
    taken_at timestamp without time zone DEFAULT now(),
    taken_by integer,
    image_lo oid,
    mime_type character varying(40)
);


ALTER TABLE ship.load_photo OWNER TO flowdeck_owner;

--
-- Name: COLUMN load_photo.image_lo; Type: COMMENT; Schema: ship; Owner: flowdeck_owner
--

COMMENT ON COLUMN ship.load_photo.image_lo IS 'handle returned by lo_create(), written by FlowDeck DocStore';


--
-- Name: load_photo_photo_id_seq; Type: SEQUENCE; Schema: ship; Owner: flowdeck_owner
--

CREATE SEQUENCE ship.load_photo_photo_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ship.load_photo_photo_id_seq OWNER TO flowdeck_owner;

--
-- Name: load_photo_photo_id_seq; Type: SEQUENCE OWNED BY; Schema: ship; Owner: flowdeck_owner
--

ALTER SEQUENCE ship.load_photo_photo_id_seq OWNED BY ship.load_photo.photo_id;


--
-- Name: load_plan_load_plan_id_seq; Type: SEQUENCE; Schema: ship; Owner: flowdeck_owner
--

CREATE SEQUENCE ship.load_plan_load_plan_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ship.load_plan_load_plan_id_seq OWNER TO flowdeck_owner;

--
-- Name: load_plan_load_plan_id_seq; Type: SEQUENCE OWNED BY; Schema: ship; Owner: flowdeck_owner
--

ALTER SEQUENCE ship.load_plan_load_plan_id_seq OWNED BY ship.load_plan.load_plan_id;


--
-- Name: stop; Type: TABLE; Schema: ship; Owner: flowdeck_owner
--

CREATE TABLE ship.stop (
    stop_id bigint NOT NULL,
    trailer_id integer,
    customer_id integer,
    stop_seq integer,
    eta timestamp without time zone
);


ALTER TABLE ship.stop OWNER TO flowdeck_owner;

--
-- Name: stop_stop_id_seq; Type: SEQUENCE; Schema: ship; Owner: flowdeck_owner
--

CREATE SEQUENCE ship.stop_stop_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ship.stop_stop_id_seq OWNER TO flowdeck_owner;

--
-- Name: stop_stop_id_seq; Type: SEQUENCE OWNED BY; Schema: ship; Owner: flowdeck_owner
--

ALTER SEQUENCE ship.stop_stop_id_seq OWNED BY ship.stop.stop_id;


--
-- Name: trailer; Type: TABLE; Schema: ship; Owner: flowdeck_owner
--

CREATE TABLE ship.trailer (
    trailer_id integer NOT NULL,
    trailer_no character varying(16),
    carrier_code character varying(10),
    door_no character varying(8),
    sealed_at timestamp without time zone,
    departed_at timestamp without time zone,
    seal_no character varying(20)
);


ALTER TABLE ship.trailer OWNER TO flowdeck_owner;

--
-- Name: trailer_trailer_id_seq; Type: SEQUENCE; Schema: ship; Owner: flowdeck_owner
--

CREATE SEQUENCE ship.trailer_trailer_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE ship.trailer_trailer_id_seq OWNER TO flowdeck_owner;

--
-- Name: trailer_trailer_id_seq; Type: SEQUENCE OWNED BY; Schema: ship; Owner: flowdeck_owner
--

ALTER SEQUENCE ship.trailer_trailer_id_seq OWNED BY ship.trailer.trailer_id;


--
-- Name: conveyor_fault_p2025_11; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2025_11 FOR VALUES FROM ('2025-11-01 00:00:00') TO ('2025-12-01 00:00:00');


--
-- Name: conveyor_fault_p2025_12; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2025_12 FOR VALUES FROM ('2025-12-01 00:00:00') TO ('2026-01-01 00:00:00');


--
-- Name: conveyor_fault_p2026_01; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_01 FOR VALUES FROM ('2026-01-01 00:00:00') TO ('2026-02-01 00:00:00');


--
-- Name: conveyor_fault_p2026_02; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_02 FOR VALUES FROM ('2026-02-01 00:00:00') TO ('2026-03-01 00:00:00');


--
-- Name: conveyor_fault_p2026_03; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_03 FOR VALUES FROM ('2026-03-01 00:00:00') TO ('2026-04-01 00:00:00');


--
-- Name: conveyor_fault_p2026_04; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_04 FOR VALUES FROM ('2026-04-01 00:00:00') TO ('2026-05-01 00:00:00');


--
-- Name: conveyor_fault_p2026_05; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_05 FOR VALUES FROM ('2026-05-01 00:00:00') TO ('2026-06-01 00:00:00');


--
-- Name: conveyor_fault_p2026_06; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_06 FOR VALUES FROM ('2026-06-01 00:00:00') TO ('2026-07-01 00:00:00');


--
-- Name: conveyor_fault_p2026_07; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_07 FOR VALUES FROM ('2026-07-01 00:00:00') TO ('2026-08-01 00:00:00');


--
-- Name: conveyor_fault_p2026_08; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_08 FOR VALUES FROM ('2026-08-01 00:00:00') TO ('2026-09-01 00:00:00');


--
-- Name: conveyor_fault_p2026_09; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_09 FOR VALUES FROM ('2026-09-01 00:00:00') TO ('2026-10-01 00:00:00');


--
-- Name: conveyor_fault_p2026_10; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_10 FOR VALUES FROM ('2026-10-01 00:00:00') TO ('2026-11-01 00:00:00');


--
-- Name: conveyor_fault_p2026_11; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ATTACH PARTITION event.conveyor_fault_p2026_11 FOR VALUES FROM ('2026-11-01 00:00:00') TO ('2026-12-01 00:00:00');


--
-- Name: divert_event_p2025_11; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2025_11 FOR VALUES FROM ('2025-11-01 00:00:00') TO ('2025-12-01 00:00:00');


--
-- Name: divert_event_p2025_12; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2025_12 FOR VALUES FROM ('2025-12-01 00:00:00') TO ('2026-01-01 00:00:00');


--
-- Name: divert_event_p2026_01; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_01 FOR VALUES FROM ('2026-01-01 00:00:00') TO ('2026-02-01 00:00:00');


--
-- Name: divert_event_p2026_02; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_02 FOR VALUES FROM ('2026-02-01 00:00:00') TO ('2026-03-01 00:00:00');


--
-- Name: divert_event_p2026_03; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_03 FOR VALUES FROM ('2026-03-01 00:00:00') TO ('2026-04-01 00:00:00');


--
-- Name: divert_event_p2026_04; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_04 FOR VALUES FROM ('2026-04-01 00:00:00') TO ('2026-05-01 00:00:00');


--
-- Name: divert_event_p2026_05; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_05 FOR VALUES FROM ('2026-05-01 00:00:00') TO ('2026-06-01 00:00:00');


--
-- Name: divert_event_p2026_06; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_06 FOR VALUES FROM ('2026-06-01 00:00:00') TO ('2026-07-01 00:00:00');


--
-- Name: divert_event_p2026_07; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_07 FOR VALUES FROM ('2026-07-01 00:00:00') TO ('2026-08-01 00:00:00');


--
-- Name: divert_event_p2026_08; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_08 FOR VALUES FROM ('2026-08-01 00:00:00') TO ('2026-09-01 00:00:00');


--
-- Name: divert_event_p2026_09; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_09 FOR VALUES FROM ('2026-09-01 00:00:00') TO ('2026-10-01 00:00:00');


--
-- Name: divert_event_p2026_10; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_10 FOR VALUES FROM ('2026-10-01 00:00:00') TO ('2026-11-01 00:00:00');


--
-- Name: divert_event_p2026_11; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ATTACH PARTITION event.divert_event_p2026_11 FOR VALUES FROM ('2026-11-01 00:00:00') TO ('2026-12-01 00:00:00');


--
-- Name: scan_event_p2025_11; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2025_11 FOR VALUES FROM ('2025-11-01 00:00:00') TO ('2025-12-01 00:00:00');


--
-- Name: scan_event_p2025_12; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2025_12 FOR VALUES FROM ('2025-12-01 00:00:00') TO ('2026-01-01 00:00:00');


--
-- Name: scan_event_p2026_01; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_01 FOR VALUES FROM ('2026-01-01 00:00:00') TO ('2026-02-01 00:00:00');


--
-- Name: scan_event_p2026_02; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_02 FOR VALUES FROM ('2026-02-01 00:00:00') TO ('2026-03-01 00:00:00');


--
-- Name: scan_event_p2026_03; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_03 FOR VALUES FROM ('2026-03-01 00:00:00') TO ('2026-04-01 00:00:00');


--
-- Name: scan_event_p2026_04; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_04 FOR VALUES FROM ('2026-04-01 00:00:00') TO ('2026-05-01 00:00:00');


--
-- Name: scan_event_p2026_05; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_05 FOR VALUES FROM ('2026-05-01 00:00:00') TO ('2026-06-01 00:00:00');


--
-- Name: scan_event_p2026_06; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_06 FOR VALUES FROM ('2026-06-01 00:00:00') TO ('2026-07-01 00:00:00');


--
-- Name: scan_event_p2026_07; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_07 FOR VALUES FROM ('2026-07-01 00:00:00') TO ('2026-08-01 00:00:00');


--
-- Name: scan_event_p2026_08; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_08 FOR VALUES FROM ('2026-08-01 00:00:00') TO ('2026-09-01 00:00:00');


--
-- Name: scan_event_p2026_09; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_09 FOR VALUES FROM ('2026-09-01 00:00:00') TO ('2026-10-01 00:00:00');


--
-- Name: scan_event_p2026_10; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_10 FOR VALUES FROM ('2026-10-01 00:00:00') TO ('2026-11-01 00:00:00');


--
-- Name: scan_event_p2026_11; Type: TABLE ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ATTACH PARTITION event.scan_event_p2026_11 FOR VALUES FROM ('2026-11-01 00:00:00') TO ('2026-12-01 00:00:00');


--
-- Name: pick_task_p2025_11; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2025_11 FOR VALUES FROM ('2025-11-01') TO ('2025-12-01');


--
-- Name: pick_task_p2025_12; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2025_12 FOR VALUES FROM ('2025-12-01') TO ('2026-01-01');


--
-- Name: pick_task_p2026_01; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_01 FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');


--
-- Name: pick_task_p2026_02; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_02 FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');


--
-- Name: pick_task_p2026_03; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_03 FOR VALUES FROM ('2026-03-01') TO ('2026-04-01');


--
-- Name: pick_task_p2026_04; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_04 FOR VALUES FROM ('2026-04-01') TO ('2026-05-01');


--
-- Name: pick_task_p2026_05; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_05 FOR VALUES FROM ('2026-05-01') TO ('2026-06-01');


--
-- Name: pick_task_p2026_06; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_06 FOR VALUES FROM ('2026-06-01') TO ('2026-07-01');


--
-- Name: pick_task_p2026_07; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_07 FOR VALUES FROM ('2026-07-01') TO ('2026-08-01');


--
-- Name: pick_task_p2026_08; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_08 FOR VALUES FROM ('2026-08-01') TO ('2026-09-01');


--
-- Name: pick_task_p2026_09; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_09 FOR VALUES FROM ('2026-09-01') TO ('2026-10-01');


--
-- Name: pick_task_p2026_10; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_10 FOR VALUES FROM ('2026-10-01') TO ('2026-11-01');


--
-- Name: pick_task_p2026_11; Type: TABLE ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ATTACH PARTITION pick.pick_task_p2026_11 FOR VALUES FROM ('2026-11-01') TO ('2026-12-01');


--
-- Name: change_log change_id; Type: DEFAULT; Schema: audit; Owner: flowdeck_owner
--

ALTER TABLE ONLY audit.change_log ALTER COLUMN change_id SET DEFAULT nextval('audit.change_log_change_id_seq'::regclass);


--
-- Name: login_history login_id; Type: DEFAULT; Schema: audit; Owner: flowdeck_owner
--

ALTER TABLE ONLY audit.login_history ALTER COLUMN login_id SET DEFAULT nextval('audit.login_history_login_id_seq'::regclass);


--
-- Name: device device_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.device ALTER COLUMN device_id SET DEFAULT nextval('cfg.device_device_id_seq'::regclass);


--
-- Name: label_template template_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.label_template ALTER COLUMN template_id SET DEFAULT nextval('cfg.label_template_template_id_seq'::regclass);


--
-- Name: location loc_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.location ALTER COLUMN loc_id SET DEFAULT nextval('cfg.location_loc_id_seq'::regclass);


--
-- Name: operator operator_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.operator ALTER COLUMN operator_id SET DEFAULT nextval('cfg.operator_operator_id_seq'::regclass);


--
-- Name: printer printer_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.printer ALTER COLUMN printer_id SET DEFAULT nextval('cfg.printer_printer_id_seq'::regclass);


--
-- Name: site site_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.site ALTER COLUMN site_id SET DEFAULT nextval('cfg.site_site_id_seq'::regclass);


--
-- Name: sorter sorter_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.sorter ALTER COLUMN sorter_id SET DEFAULT nextval('cfg.sorter_sorter_id_seq'::regclass);


--
-- Name: sorter_lane lane_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.sorter_lane ALTER COLUMN lane_id SET DEFAULT nextval('cfg.sorter_lane_lane_id_seq'::regclass);


--
-- Name: wave_template wave_template_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.wave_template ALTER COLUMN wave_template_id SET DEFAULT nextval('cfg.wave_template_wave_template_id_seq'::regclass);


--
-- Name: zone zone_id; Type: DEFAULT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.zone ALTER COLUMN zone_id SET DEFAULT nextval('cfg.zone_zone_id_seq'::regclass);


--
-- Name: uw_claim claim_id; Type: DEFAULT; Schema: cust; Owner: flowdeck_owner
--

ALTER TABLE ONLY cust.uw_claim ALTER COLUMN claim_id SET DEFAULT nextval('cust.uw_claim_claim_id_seq'::regclass);


--
-- Name: uw_slot_result result_id; Type: DEFAULT; Schema: cust; Owner: flowdeck_owner
--

ALTER TABLE ONLY cust.uw_slot_result ALTER COLUMN result_id SET DEFAULT nextval('cust.uw_slot_result_result_id_seq'::regclass);


--
-- Name: alert alert_id; Type: DEFAULT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.alert ALTER COLUMN alert_id SET DEFAULT nextval('event.alert_alert_id_seq'::regclass);


--
-- Name: battery_swap swap_id; Type: DEFAULT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.battery_swap ALTER COLUMN swap_id SET DEFAULT nextval('event.battery_swap_swap_id_seq'::regclass);


--
-- Name: conveyor_fault fault_id; Type: DEFAULT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault ALTER COLUMN fault_id SET DEFAULT nextval('event.conveyor_fault_fault_id_seq'::regclass);


--
-- Name: divert_event divert_id; Type: DEFAULT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event ALTER COLUMN divert_id SET DEFAULT nextval('event.divert_event_divert_id_seq'::regclass);


--
-- Name: scan_event scan_id; Type: DEFAULT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event ALTER COLUMN scan_id SET DEFAULT nextval('event.scan_event_scan_id_seq'::regclass);


--
-- Name: inbound_message message_id; Type: DEFAULT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.inbound_message ALTER COLUMN message_id SET DEFAULT nextval('intf.inbound_message_message_id_seq'::regclass);


--
-- Name: item_staging staging_id; Type: DEFAULT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.item_staging ALTER COLUMN staging_id SET DEFAULT nextval('intf.item_staging_staging_id_seq'::regclass);


--
-- Name: job_run run_id; Type: DEFAULT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.job_run ALTER COLUMN run_id SET DEFAULT nextval('intf.job_run_run_id_seq'::regclass);


--
-- Name: order_staging staging_id; Type: DEFAULT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.order_staging ALTER COLUMN staging_id SET DEFAULT nextval('intf.order_staging_staging_id_seq'::regclass);


--
-- Name: outbound_message message_id; Type: DEFAULT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.outbound_message ALTER COLUMN message_id SET DEFAULT nextval('intf.outbound_message_message_id_seq'::regclass);


--
-- Name: adjustment adjustment_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.adjustment ALTER COLUMN adjustment_id SET DEFAULT nextval('inv.adjustment_adjustment_id_seq'::regclass);


--
-- Name: cycle_count count_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.cycle_count ALTER COLUMN count_id SET DEFAULT nextval('inv.cycle_count_count_id_seq'::regclass);


--
-- Name: hold hold_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.hold ALTER COLUMN hold_id SET DEFAULT nextval('inv.hold_hold_id_seq'::regclass);


--
-- Name: item item_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.item ALTER COLUMN item_id SET DEFAULT nextval('inv.item_item_id_seq'::regclass);


--
-- Name: item_slot slot_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.item_slot ALTER COLUMN slot_id SET DEFAULT nextval('inv.item_slot_slot_id_seq'::regclass);


--
-- Name: lot lot_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.lot ALTER COLUMN lot_id SET DEFAULT nextval('inv.lot_lot_id_seq'::regclass);


--
-- Name: lpn lpn_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.lpn ALTER COLUMN lpn_id SET DEFAULT nextval('inv.lpn_lpn_id_seq'::regclass);


--
-- Name: movement movement_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.movement ALTER COLUMN movement_id SET DEFAULT nextval('inv.movement_movement_id_seq'::regclass);


--
-- Name: on_hand on_hand_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.on_hand ALTER COLUMN on_hand_id SET DEFAULT nextval('inv.on_hand_on_hand_id_seq'::regclass);


--
-- Name: replen_task replen_id; Type: DEFAULT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.replen_task ALTER COLUMN replen_id SET DEFAULT nextval('inv.replen_task_replen_id_seq'::regclass);


--
-- Name: label_print_log print_id; Type: DEFAULT; Schema: lab; Owner: flowdeck_owner
--

ALTER TABLE ONLY lab.label_print_log ALTER COLUMN print_id SET DEFAULT nextval('lab.label_print_log_print_id_seq'::regclass);


--
-- Name: label_queue queue_id; Type: DEFAULT; Schema: lab; Owner: flowdeck_owner
--

ALTER TABLE ONLY lab.label_queue ALTER COLUMN queue_id SET DEFAULT nextval('lab.label_queue_queue_id_seq'::regclass);


--
-- Name: serial_block block_id; Type: DEFAULT; Schema: lab; Owner: flowdeck_owner
--

ALTER TABLE ONLY lab.serial_block ALTER COLUMN block_id SET DEFAULT nextval('lab.serial_block_block_id_seq'::regclass);


--
-- Name: allocation allocation_id; Type: DEFAULT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.allocation ALTER COLUMN allocation_id SET DEFAULT nextval('ord.allocation_allocation_id_seq'::regclass);


--
-- Name: customer customer_id; Type: DEFAULT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.customer ALTER COLUMN customer_id SET DEFAULT nextval('ord.customer_customer_id_seq'::regclass);


--
-- Name: order_header order_id; Type: DEFAULT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.order_header ALTER COLUMN order_id SET DEFAULT nextval('ord.order_header_order_id_seq'::regclass);


--
-- Name: order_line order_line_id; Type: DEFAULT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.order_line ALTER COLUMN order_line_id SET DEFAULT nextval('ord.order_line_order_line_id_seq'::regclass);


--
-- Name: order_note note_id; Type: DEFAULT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.order_note ALTER COLUMN note_id SET DEFAULT nextval('ord.order_note_note_id_seq'::regclass);


--
-- Name: route route_id; Type: DEFAULT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.route ALTER COLUMN route_id SET DEFAULT nextval('ord.route_route_id_seq'::regclass);


--
-- Name: substitution substitution_id; Type: DEFAULT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.substitution ALTER COLUMN substitution_id SET DEFAULT nextval('ord.substitution_substitution_id_seq'::regclass);


--
-- Name: assignment assignment_id; Type: DEFAULT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.assignment ALTER COLUMN assignment_id SET DEFAULT nextval('pick.assignment_assignment_id_seq'::regclass);


--
-- Name: labor_std std_id; Type: DEFAULT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.labor_std ALTER COLUMN std_id SET DEFAULT nextval('pick.labor_std_std_id_seq'::regclass);


--
-- Name: pick_task task_id; Type: DEFAULT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task ALTER COLUMN task_id SET DEFAULT nextval('pick.pick_task_task_id_seq'::regclass);


--
-- Name: short_pick short_id; Type: DEFAULT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.short_pick ALTER COLUMN short_id SET DEFAULT nextval('pick.short_pick_short_id_seq'::regclass);


--
-- Name: tote tote_id; Type: DEFAULT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.tote ALTER COLUMN tote_id SET DEFAULT nextval('pick.tote_tote_id_seq'::regclass);


--
-- Name: voice_session session_id; Type: DEFAULT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.voice_session ALTER COLUMN session_id SET DEFAULT nextval('pick.voice_session_session_id_seq'::regclass);


--
-- Name: wave wave_id; Type: DEFAULT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.wave ALTER COLUMN wave_id SET DEFAULT nextval('pick.wave_wave_id_seq'::regclass);


--
-- Name: appointment appt_id; Type: DEFAULT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.appointment ALTER COLUMN appt_id SET DEFAULT nextval('recv.appointment_appt_id_seq'::regclass);


--
-- Name: damage_photo photo_id; Type: DEFAULT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.damage_photo ALTER COLUMN photo_id SET DEFAULT nextval('recv.damage_photo_photo_id_seq'::regclass);


--
-- Name: po_line po_line_id; Type: DEFAULT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.po_line ALTER COLUMN po_line_id SET DEFAULT nextval('recv.po_line_po_line_id_seq'::regclass);


--
-- Name: purchase_order po_id; Type: DEFAULT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.purchase_order ALTER COLUMN po_id SET DEFAULT nextval('recv.purchase_order_po_id_seq'::regclass);


--
-- Name: receipt receipt_id; Type: DEFAULT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.receipt ALTER COLUMN receipt_id SET DEFAULT nextval('recv.receipt_receipt_id_seq'::regclass);


--
-- Name: receipt_line receipt_line_id; Type: DEFAULT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.receipt_line ALTER COLUMN receipt_line_id SET DEFAULT nextval('recv.receipt_line_receipt_line_id_seq'::regclass);


--
-- Name: bol bol_id; Type: DEFAULT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.bol ALTER COLUMN bol_id SET DEFAULT nextval('ship.bol_bol_id_seq'::regclass);


--
-- Name: carton carton_id; Type: DEFAULT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.carton ALTER COLUMN carton_id SET DEFAULT nextval('ship.carton_carton_id_seq'::regclass);


--
-- Name: load_photo photo_id; Type: DEFAULT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.load_photo ALTER COLUMN photo_id SET DEFAULT nextval('ship.load_photo_photo_id_seq'::regclass);


--
-- Name: load_plan load_plan_id; Type: DEFAULT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.load_plan ALTER COLUMN load_plan_id SET DEFAULT nextval('ship.load_plan_load_plan_id_seq'::regclass);


--
-- Name: stop stop_id; Type: DEFAULT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.stop ALTER COLUMN stop_id SET DEFAULT nextval('ship.stop_stop_id_seq'::regclass);


--
-- Name: trailer trailer_id; Type: DEFAULT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.trailer ALTER COLUMN trailer_id SET DEFAULT nextval('ship.trailer_trailer_id_seq'::regclass);


--
-- Name: change_log change_log_pkey; Type: CONSTRAINT; Schema: audit; Owner: flowdeck_owner
--

ALTER TABLE ONLY audit.change_log
    ADD CONSTRAINT change_log_pkey PRIMARY KEY (change_id);


--
-- Name: login_history login_history_pkey; Type: CONSTRAINT; Schema: audit; Owner: flowdeck_owner
--

ALTER TABLE ONLY audit.login_history
    ADD CONSTRAINT login_history_pkey PRIMARY KEY (login_id);


--
-- Name: device device_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.device
    ADD CONSTRAINT device_pkey PRIMARY KEY (device_id);


--
-- Name: label_template label_template_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.label_template
    ADD CONSTRAINT label_template_pkey PRIMARY KEY (template_id);


--
-- Name: location location_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.location
    ADD CONSTRAINT location_pkey PRIMARY KEY (loc_id);


--
-- Name: operator operator_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.operator
    ADD CONSTRAINT operator_pkey PRIMARY KEY (operator_id);


--
-- Name: parameter parameter_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.parameter
    ADD CONSTRAINT parameter_pkey PRIMARY KEY (param_key);


--
-- Name: printer printer_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.printer
    ADD CONSTRAINT printer_pkey PRIMARY KEY (printer_id);


--
-- Name: reason_code reason_code_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.reason_code
    ADD CONSTRAINT reason_code_pkey PRIMARY KEY (reason_code);


--
-- Name: site site_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.site
    ADD CONSTRAINT site_pkey PRIMARY KEY (site_id);


--
-- Name: sorter_lane sorter_lane_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.sorter_lane
    ADD CONSTRAINT sorter_lane_pkey PRIMARY KEY (lane_id);


--
-- Name: sorter sorter_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.sorter
    ADD CONSTRAINT sorter_pkey PRIMARY KEY (sorter_id);


--
-- Name: user_account user_account_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.user_account
    ADD CONSTRAINT user_account_pkey PRIMARY KEY (user_id);


--
-- Name: user_role user_role_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.user_role
    ADD CONSTRAINT user_role_pkey PRIMARY KEY (user_id, role_code);


--
-- Name: wave_template wave_template_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.wave_template
    ADD CONSTRAINT wave_template_pkey PRIMARY KEY (wave_template_id);


--
-- Name: zone zone_pkey; Type: CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.zone
    ADD CONSTRAINT zone_pkey PRIMARY KEY (zone_id);


--
-- Name: uw_claim uw_claim_pkey; Type: CONSTRAINT; Schema: cust; Owner: flowdeck_owner
--

ALTER TABLE ONLY cust.uw_claim
    ADD CONSTRAINT uw_claim_pkey PRIMARY KEY (claim_id);


--
-- Name: uw_slot_result uw_slot_result_pkey; Type: CONSTRAINT; Schema: cust; Owner: flowdeck_owner
--

ALTER TABLE ONLY cust.uw_slot_result
    ADD CONSTRAINT uw_slot_result_pkey PRIMARY KEY (result_id);


--
-- Name: uw_store_calendar uw_store_calendar_pkey; Type: CONSTRAINT; Schema: cust; Owner: flowdeck_owner
--

ALTER TABLE ONLY cust.uw_store_calendar
    ADD CONSTRAINT uw_store_calendar_pkey PRIMARY KEY (customer_id, cal_date);


--
-- Name: alert alert_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.alert
    ADD CONSTRAINT alert_pkey PRIMARY KEY (alert_id);


--
-- Name: battery_swap battery_swap_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.battery_swap
    ADD CONSTRAINT battery_swap_pkey PRIMARY KEY (swap_id);


--
-- Name: conveyor_fault conveyor_fault_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault
    ADD CONSTRAINT conveyor_fault_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2025_11 conveyor_fault_p2025_11_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2025_11
    ADD CONSTRAINT conveyor_fault_p2025_11_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2025_12 conveyor_fault_p2025_12_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2025_12
    ADD CONSTRAINT conveyor_fault_p2025_12_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_01 conveyor_fault_p2026_01_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_01
    ADD CONSTRAINT conveyor_fault_p2026_01_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_02 conveyor_fault_p2026_02_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_02
    ADD CONSTRAINT conveyor_fault_p2026_02_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_03 conveyor_fault_p2026_03_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_03
    ADD CONSTRAINT conveyor_fault_p2026_03_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_04 conveyor_fault_p2026_04_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_04
    ADD CONSTRAINT conveyor_fault_p2026_04_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_05 conveyor_fault_p2026_05_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_05
    ADD CONSTRAINT conveyor_fault_p2026_05_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_06 conveyor_fault_p2026_06_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_06
    ADD CONSTRAINT conveyor_fault_p2026_06_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_07 conveyor_fault_p2026_07_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_07
    ADD CONSTRAINT conveyor_fault_p2026_07_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_08 conveyor_fault_p2026_08_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_08
    ADD CONSTRAINT conveyor_fault_p2026_08_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_09 conveyor_fault_p2026_09_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_09
    ADD CONSTRAINT conveyor_fault_p2026_09_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_10 conveyor_fault_p2026_10_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_10
    ADD CONSTRAINT conveyor_fault_p2026_10_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: conveyor_fault_p2026_11 conveyor_fault_p2026_11_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.conveyor_fault_p2026_11
    ADD CONSTRAINT conveyor_fault_p2026_11_pkey PRIMARY KEY (fault_id, fault_ts);


--
-- Name: divert_event divert_event_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event
    ADD CONSTRAINT divert_event_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2025_11 divert_event_p2025_11_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2025_11
    ADD CONSTRAINT divert_event_p2025_11_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2025_12 divert_event_p2025_12_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2025_12
    ADD CONSTRAINT divert_event_p2025_12_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_01 divert_event_p2026_01_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_01
    ADD CONSTRAINT divert_event_p2026_01_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_02 divert_event_p2026_02_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_02
    ADD CONSTRAINT divert_event_p2026_02_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_03 divert_event_p2026_03_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_03
    ADD CONSTRAINT divert_event_p2026_03_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_04 divert_event_p2026_04_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_04
    ADD CONSTRAINT divert_event_p2026_04_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_05 divert_event_p2026_05_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_05
    ADD CONSTRAINT divert_event_p2026_05_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_06 divert_event_p2026_06_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_06
    ADD CONSTRAINT divert_event_p2026_06_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_07 divert_event_p2026_07_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_07
    ADD CONSTRAINT divert_event_p2026_07_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_08 divert_event_p2026_08_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_08
    ADD CONSTRAINT divert_event_p2026_08_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_09 divert_event_p2026_09_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_09
    ADD CONSTRAINT divert_event_p2026_09_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_10 divert_event_p2026_10_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_10
    ADD CONSTRAINT divert_event_p2026_10_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: divert_event_p2026_11 divert_event_p2026_11_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.divert_event_p2026_11
    ADD CONSTRAINT divert_event_p2026_11_pkey PRIMARY KEY (divert_id, divert_ts);


--
-- Name: scan_event scan_event_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event
    ADD CONSTRAINT scan_event_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2025_11 scan_event_p2025_11_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2025_11
    ADD CONSTRAINT scan_event_p2025_11_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2025_12 scan_event_p2025_12_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2025_12
    ADD CONSTRAINT scan_event_p2025_12_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_01 scan_event_p2026_01_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_01
    ADD CONSTRAINT scan_event_p2026_01_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_02 scan_event_p2026_02_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_02
    ADD CONSTRAINT scan_event_p2026_02_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_03 scan_event_p2026_03_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_03
    ADD CONSTRAINT scan_event_p2026_03_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_04 scan_event_p2026_04_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_04
    ADD CONSTRAINT scan_event_p2026_04_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_05 scan_event_p2026_05_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_05
    ADD CONSTRAINT scan_event_p2026_05_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_06 scan_event_p2026_06_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_06
    ADD CONSTRAINT scan_event_p2026_06_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_07 scan_event_p2026_07_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_07
    ADD CONSTRAINT scan_event_p2026_07_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_08 scan_event_p2026_08_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_08
    ADD CONSTRAINT scan_event_p2026_08_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_09 scan_event_p2026_09_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_09
    ADD CONSTRAINT scan_event_p2026_09_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_10 scan_event_p2026_10_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_10
    ADD CONSTRAINT scan_event_p2026_10_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: scan_event_p2026_11 scan_event_p2026_11_pkey; Type: CONSTRAINT; Schema: event; Owner: flowdeck_owner
--

ALTER TABLE ONLY event.scan_event_p2026_11
    ADD CONSTRAINT scan_event_p2026_11_pkey PRIMARY KEY (scan_id, scan_ts);


--
-- Name: inbound_message inbound_message_pkey; Type: CONSTRAINT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.inbound_message
    ADD CONSTRAINT inbound_message_pkey PRIMARY KEY (message_id);


--
-- Name: item_staging item_staging_pkey; Type: CONSTRAINT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.item_staging
    ADD CONSTRAINT item_staging_pkey PRIMARY KEY (staging_id);


--
-- Name: job_run job_run_pkey; Type: CONSTRAINT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.job_run
    ADD CONSTRAINT job_run_pkey PRIMARY KEY (run_id);


--
-- Name: order_staging order_staging_pkey; Type: CONSTRAINT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.order_staging
    ADD CONSTRAINT order_staging_pkey PRIMARY KEY (staging_id);


--
-- Name: outbound_message outbound_message_pkey; Type: CONSTRAINT; Schema: intf; Owner: flowdeck_owner
--

ALTER TABLE ONLY intf.outbound_message
    ADD CONSTRAINT outbound_message_pkey PRIMARY KEY (message_id);


--
-- Name: adjustment adjustment_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.adjustment
    ADD CONSTRAINT adjustment_pkey PRIMARY KEY (adjustment_id);


--
-- Name: cycle_count cycle_count_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.cycle_count
    ADD CONSTRAINT cycle_count_pkey PRIMARY KEY (count_id);


--
-- Name: hold hold_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.hold
    ADD CONSTRAINT hold_pkey PRIMARY KEY (hold_id);


--
-- Name: item item_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.item
    ADD CONSTRAINT item_pkey PRIMARY KEY (item_id);


--
-- Name: item_slot item_slot_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.item_slot
    ADD CONSTRAINT item_slot_pkey PRIMARY KEY (slot_id);


--
-- Name: item_uom item_uom_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.item_uom
    ADD CONSTRAINT item_uom_pkey PRIMARY KEY (item_id, uom);


--
-- Name: lot lot_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.lot
    ADD CONSTRAINT lot_pkey PRIMARY KEY (lot_id);


--
-- Name: lpn lpn_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.lpn
    ADD CONSTRAINT lpn_pkey PRIMARY KEY (lpn_id);


--
-- Name: movement movement_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.movement
    ADD CONSTRAINT movement_pkey PRIMARY KEY (movement_id);


--
-- Name: on_hand on_hand_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.on_hand
    ADD CONSTRAINT on_hand_pkey PRIMARY KEY (on_hand_id);


--
-- Name: replen_task replen_task_pkey; Type: CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.replen_task
    ADD CONSTRAINT replen_task_pkey PRIMARY KEY (replen_id);


--
-- Name: label_print_log label_print_log_pkey; Type: CONSTRAINT; Schema: lab; Owner: flowdeck_owner
--

ALTER TABLE ONLY lab.label_print_log
    ADD CONSTRAINT label_print_log_pkey PRIMARY KEY (print_id);


--
-- Name: label_queue label_queue_pkey; Type: CONSTRAINT; Schema: lab; Owner: flowdeck_owner
--

ALTER TABLE ONLY lab.label_queue
    ADD CONSTRAINT label_queue_pkey PRIMARY KEY (queue_id);


--
-- Name: serial_block serial_block_pkey; Type: CONSTRAINT; Schema: lab; Owner: flowdeck_owner
--

ALTER TABLE ONLY lab.serial_block
    ADD CONSTRAINT serial_block_pkey PRIMARY KEY (block_id);


--
-- Name: allocation allocation_pkey; Type: CONSTRAINT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.allocation
    ADD CONSTRAINT allocation_pkey PRIMARY KEY (allocation_id);


--
-- Name: customer customer_pkey; Type: CONSTRAINT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.customer
    ADD CONSTRAINT customer_pkey PRIMARY KEY (customer_id);


--
-- Name: order_header order_header_pkey; Type: CONSTRAINT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.order_header
    ADD CONSTRAINT order_header_pkey PRIMARY KEY (order_id);


--
-- Name: order_line order_line_pkey; Type: CONSTRAINT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.order_line
    ADD CONSTRAINT order_line_pkey PRIMARY KEY (order_line_id);


--
-- Name: order_note order_note_pkey; Type: CONSTRAINT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.order_note
    ADD CONSTRAINT order_note_pkey PRIMARY KEY (note_id);


--
-- Name: route route_pkey; Type: CONSTRAINT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.route
    ADD CONSTRAINT route_pkey PRIMARY KEY (route_id);


--
-- Name: substitution substitution_pkey; Type: CONSTRAINT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.substitution
    ADD CONSTRAINT substitution_pkey PRIMARY KEY (substitution_id);


--
-- Name: assignment assignment_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.assignment
    ADD CONSTRAINT assignment_pkey PRIMARY KEY (assignment_id);


--
-- Name: labor_std labor_std_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.labor_std
    ADD CONSTRAINT labor_std_pkey PRIMARY KEY (std_id);


--
-- Name: pick_task pick_task_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task
    ADD CONSTRAINT pick_task_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2025_11 pick_task_p2025_11_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2025_11
    ADD CONSTRAINT pick_task_p2025_11_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2025_12 pick_task_p2025_12_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2025_12
    ADD CONSTRAINT pick_task_p2025_12_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_01 pick_task_p2026_01_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_01
    ADD CONSTRAINT pick_task_p2026_01_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_02 pick_task_p2026_02_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_02
    ADD CONSTRAINT pick_task_p2026_02_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_03 pick_task_p2026_03_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_03
    ADD CONSTRAINT pick_task_p2026_03_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_04 pick_task_p2026_04_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_04
    ADD CONSTRAINT pick_task_p2026_04_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_05 pick_task_p2026_05_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_05
    ADD CONSTRAINT pick_task_p2026_05_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_06 pick_task_p2026_06_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_06
    ADD CONSTRAINT pick_task_p2026_06_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_07 pick_task_p2026_07_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_07
    ADD CONSTRAINT pick_task_p2026_07_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_08 pick_task_p2026_08_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_08
    ADD CONSTRAINT pick_task_p2026_08_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_09 pick_task_p2026_09_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_09
    ADD CONSTRAINT pick_task_p2026_09_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_10 pick_task_p2026_10_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_10
    ADD CONSTRAINT pick_task_p2026_10_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: pick_task_p2026_11 pick_task_p2026_11_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.pick_task_p2026_11
    ADD CONSTRAINT pick_task_p2026_11_pkey PRIMARY KEY (task_id, wave_date);


--
-- Name: short_pick short_pick_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.short_pick
    ADD CONSTRAINT short_pick_pkey PRIMARY KEY (short_id);


--
-- Name: tote tote_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.tote
    ADD CONSTRAINT tote_pkey PRIMARY KEY (tote_id);


--
-- Name: voice_session voice_session_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.voice_session
    ADD CONSTRAINT voice_session_pkey PRIMARY KEY (session_id);


--
-- Name: wave_order wave_order_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.wave_order
    ADD CONSTRAINT wave_order_pkey PRIMARY KEY (wave_id, order_id);


--
-- Name: wave wave_pkey; Type: CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.wave
    ADD CONSTRAINT wave_pkey PRIMARY KEY (wave_id);


--
-- Name: appointment appointment_pkey; Type: CONSTRAINT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.appointment
    ADD CONSTRAINT appointment_pkey PRIMARY KEY (appt_id);


--
-- Name: damage_photo damage_photo_pkey; Type: CONSTRAINT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.damage_photo
    ADD CONSTRAINT damage_photo_pkey PRIMARY KEY (photo_id);


--
-- Name: po_line po_line_pkey; Type: CONSTRAINT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.po_line
    ADD CONSTRAINT po_line_pkey PRIMARY KEY (po_line_id);


--
-- Name: purchase_order purchase_order_pkey; Type: CONSTRAINT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.purchase_order
    ADD CONSTRAINT purchase_order_pkey PRIMARY KEY (po_id);


--
-- Name: receipt_line receipt_line_pkey; Type: CONSTRAINT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.receipt_line
    ADD CONSTRAINT receipt_line_pkey PRIMARY KEY (receipt_line_id);


--
-- Name: receipt receipt_pkey; Type: CONSTRAINT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.receipt
    ADD CONSTRAINT receipt_pkey PRIMARY KEY (receipt_id);


--
-- Name: hourly_throughput hourly_throughput_pkey; Type: CONSTRAINT; Schema: rpt; Owner: flowdeck_owner
--

ALTER TABLE ONLY rpt.hourly_throughput
    ADD CONSTRAINT hourly_throughput_pkey PRIMARY KEY (bucket_start, zone_id);


--
-- Name: operator_day operator_day_pkey; Type: CONSTRAINT; Schema: rpt; Owner: flowdeck_owner
--

ALTER TABLE ONLY rpt.operator_day
    ADD CONSTRAINT operator_day_pkey PRIMARY KEY (work_date, operator_id);


--
-- Name: plc_heartbeat plc_heartbeat_pkey; Type: CONSTRAINT; Schema: rt; Owner: flowdeck_owner
--

ALTER TABLE ONLY rt.plc_heartbeat
    ADD CONSTRAINT plc_heartbeat_pkey PRIMARY KEY (plc_code);


--
-- Name: tote_position tote_position_pkey; Type: CONSTRAINT; Schema: rt; Owner: flowdeck_owner
--

ALTER TABLE ONLY rt.tote_position
    ADD CONSTRAINT tote_position_pkey PRIMARY KEY (tote_barcode);


--
-- Name: bol bol_pkey; Type: CONSTRAINT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.bol
    ADD CONSTRAINT bol_pkey PRIMARY KEY (bol_id);


--
-- Name: carton carton_pkey; Type: CONSTRAINT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.carton
    ADD CONSTRAINT carton_pkey PRIMARY KEY (carton_id);


--
-- Name: load_photo load_photo_pkey; Type: CONSTRAINT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.load_photo
    ADD CONSTRAINT load_photo_pkey PRIMARY KEY (photo_id);


--
-- Name: load_plan load_plan_pkey; Type: CONSTRAINT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.load_plan
    ADD CONSTRAINT load_plan_pkey PRIMARY KEY (load_plan_id);


--
-- Name: stop stop_pkey; Type: CONSTRAINT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.stop
    ADD CONSTRAINT stop_pkey PRIMARY KEY (stop_id);


--
-- Name: trailer trailer_pkey; Type: CONSTRAINT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.trailer
    ADD CONSTRAINT trailer_pkey PRIMARY KEY (trailer_id);


--
-- Name: ix_change_log_changed_at; Type: INDEX; Schema: audit; Owner: flowdeck_owner
--

CREATE INDEX ix_change_log_changed_at ON audit.change_log USING btree (changed_at);


--
-- Name: ix_change_log_table_name_row_key; Type: INDEX; Schema: audit; Owner: flowdeck_owner
--

CREATE INDEX ix_change_log_table_name_row_key ON audit.change_log USING btree (table_name, row_key);


--
-- Name: ix_login_history_user_name_logged_in_at; Type: INDEX; Schema: audit; Owner: flowdeck_owner
--

CREATE INDEX ix_login_history_user_name_logged_in_at ON audit.login_history USING btree (user_name, logged_in_at);


--
-- Name: ix_location_aisle_bay; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE INDEX ix_location_aisle_bay ON cfg.location USING btree (aisle, bay);


--
-- Name: ix_location_pick_path_seq; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE INDEX ix_location_pick_path_seq ON cfg.location USING btree (pick_path_seq);


--
-- Name: ux_device_device_code; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_device_device_code ON cfg.device USING btree (device_code);


--
-- Name: ux_label_template_template_code_version_no; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_label_template_template_code_version_no ON cfg.label_template USING btree (template_code, version_no);


--
-- Name: ux_location_loc_code; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_location_loc_code ON cfg.location USING btree (loc_code);


--
-- Name: ux_operator_badge_no; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_operator_badge_no ON cfg.operator USING btree (badge_no);


--
-- Name: ux_printer_printer_code; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_printer_printer_code ON cfg.printer USING btree (printer_code);


--
-- Name: ux_sorter_lane_sorter_id_lane_no; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_sorter_lane_sorter_id_lane_no ON cfg.sorter_lane USING btree (sorter_id, lane_no);


--
-- Name: ux_sorter_sorter_code; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_sorter_sorter_code ON cfg.sorter USING btree (sorter_code);


--
-- Name: ux_user_account_lower_name; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_user_account_lower_name ON cfg.user_account USING btree (lower((user_name)::text));


--
-- Name: ux_zone_zone_code; Type: INDEX; Schema: cfg; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_zone_zone_code ON cfg.zone USING btree (zone_code);


--
-- Name: ix_uw_claim_trailer_id; Type: INDEX; Schema: cust; Owner: flowdeck_owner
--

CREATE INDEX ix_uw_claim_trailer_id ON cust.uw_claim USING btree (trailer_id);


--
-- Name: ix_uw_slot_result_item_id_run_date; Type: INDEX; Schema: cust; Owner: flowdeck_owner
--

CREATE INDEX ix_uw_slot_result_item_id_run_date ON cust.uw_slot_result USING btree (item_id, run_date);


--
-- Name: ix_uw_slot_result_loc_code; Type: INDEX; Schema: cust; Owner: flowdeck_owner
--

CREATE INDEX ix_uw_slot_result_loc_code ON cust.uw_slot_result USING btree (loc_code COLLATE "C");


--
-- Name: ux_uw_claim_claim_no; Type: INDEX; Schema: cust; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_uw_claim_claim_no ON cust.uw_claim USING btree (claim_no);


--
-- Name: ix_conveyor_fault_plc_code_fault_ts; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_conveyor_fault_plc_code_fault_ts ON ONLY event.conveyor_fault USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2025_11_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2025_11_plc_code_fault_ts_idx ON event.conveyor_fault_p2025_11 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2025_12_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2025_12_plc_code_fault_ts_idx ON event.conveyor_fault_p2025_12 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_01_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_01_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_01 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_02_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_02_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_02 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_03_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_03_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_03 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_04_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_04_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_04 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_05_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_05_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_05 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_06_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_06_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_06 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_07_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_07_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_07 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_08_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_08_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_08 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_09_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_09_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_09 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_10_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_10_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_10 USING btree (plc_code, fault_ts);


--
-- Name: conveyor_fault_p2026_11_plc_code_fault_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX conveyor_fault_p2026_11_plc_code_fault_ts_idx ON event.conveyor_fault_p2026_11 USING btree (plc_code, fault_ts);


--
-- Name: ix_divert_event_lpn; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_divert_event_lpn ON ONLY event.divert_event USING btree (lpn);


--
-- Name: divert_event_p2025_11_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2025_11_lpn_idx ON event.divert_event_p2025_11 USING btree (lpn);


--
-- Name: ix_divert_event_sorter_id_divert_ts; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_divert_event_sorter_id_divert_ts ON ONLY event.divert_event USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2025_11_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2025_11_sorter_id_divert_ts_idx ON event.divert_event_p2025_11 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2025_12_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2025_12_lpn_idx ON event.divert_event_p2025_12 USING btree (lpn);


--
-- Name: divert_event_p2025_12_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2025_12_sorter_id_divert_ts_idx ON event.divert_event_p2025_12 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_01_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_01_lpn_idx ON event.divert_event_p2026_01 USING btree (lpn);


--
-- Name: divert_event_p2026_01_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_01_sorter_id_divert_ts_idx ON event.divert_event_p2026_01 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_02_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_02_lpn_idx ON event.divert_event_p2026_02 USING btree (lpn);


--
-- Name: divert_event_p2026_02_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_02_sorter_id_divert_ts_idx ON event.divert_event_p2026_02 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_03_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_03_lpn_idx ON event.divert_event_p2026_03 USING btree (lpn);


--
-- Name: divert_event_p2026_03_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_03_sorter_id_divert_ts_idx ON event.divert_event_p2026_03 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_04_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_04_lpn_idx ON event.divert_event_p2026_04 USING btree (lpn);


--
-- Name: divert_event_p2026_04_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_04_sorter_id_divert_ts_idx ON event.divert_event_p2026_04 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_05_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_05_lpn_idx ON event.divert_event_p2026_05 USING btree (lpn);


--
-- Name: divert_event_p2026_05_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_05_sorter_id_divert_ts_idx ON event.divert_event_p2026_05 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_06_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_06_lpn_idx ON event.divert_event_p2026_06 USING btree (lpn);


--
-- Name: divert_event_p2026_06_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_06_sorter_id_divert_ts_idx ON event.divert_event_p2026_06 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_07_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_07_lpn_idx ON event.divert_event_p2026_07 USING btree (lpn);


--
-- Name: divert_event_p2026_07_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_07_sorter_id_divert_ts_idx ON event.divert_event_p2026_07 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_08_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_08_lpn_idx ON event.divert_event_p2026_08 USING btree (lpn);


--
-- Name: divert_event_p2026_08_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_08_sorter_id_divert_ts_idx ON event.divert_event_p2026_08 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_09_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_09_lpn_idx ON event.divert_event_p2026_09 USING btree (lpn);


--
-- Name: divert_event_p2026_09_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_09_sorter_id_divert_ts_idx ON event.divert_event_p2026_09 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_10_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_10_lpn_idx ON event.divert_event_p2026_10 USING btree (lpn);


--
-- Name: divert_event_p2026_10_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_10_sorter_id_divert_ts_idx ON event.divert_event_p2026_10 USING btree (sorter_id, divert_ts);


--
-- Name: divert_event_p2026_11_lpn_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_11_lpn_idx ON event.divert_event_p2026_11 USING btree (lpn);


--
-- Name: divert_event_p2026_11_sorter_id_divert_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX divert_event_p2026_11_sorter_id_divert_ts_idx ON event.divert_event_p2026_11 USING btree (sorter_id, divert_ts);


--
-- Name: ix_alert_raised_at; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_alert_raised_at ON event.alert USING btree (raised_at);


--
-- Name: ix_battery_swap_device_id_swapped_at; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_battery_swap_device_id_swapped_at ON event.battery_swap USING btree (device_id, swapped_at);


--
-- Name: ix_exception_log_logged_at; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_exception_log_logged_at ON event.exception_log USING btree (logged_at);


--
-- Name: ix_exception_log_order_ref_logged_at; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_exception_log_order_ref_logged_at ON event.exception_log USING btree (order_ref, logged_at);


--
-- Name: ix_scan_event_loc_code_scan_ts; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_scan_event_loc_code_scan_ts ON ONLY event.scan_event USING btree (loc_code, scan_ts);


--
-- Name: ix_scan_event_lpn_scan_ts; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_scan_event_lpn_scan_ts ON ONLY event.scan_event USING btree (lpn, scan_ts);


--
-- Name: ix_scan_event_order_ref; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX ix_scan_event_order_ref ON ONLY event.scan_event USING btree (order_ref);


--
-- Name: scan_event_p2025_11_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2025_11_loc_code_scan_ts_idx ON event.scan_event_p2025_11 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2025_11_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2025_11_lpn_scan_ts_idx ON event.scan_event_p2025_11 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2025_11_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2025_11_order_ref_idx ON event.scan_event_p2025_11 USING btree (order_ref);


--
-- Name: scan_event_p2025_12_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2025_12_loc_code_scan_ts_idx ON event.scan_event_p2025_12 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2025_12_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2025_12_lpn_scan_ts_idx ON event.scan_event_p2025_12 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2025_12_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2025_12_order_ref_idx ON event.scan_event_p2025_12 USING btree (order_ref);


--
-- Name: scan_event_p2026_01_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_01_loc_code_scan_ts_idx ON event.scan_event_p2026_01 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_01_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_01_lpn_scan_ts_idx ON event.scan_event_p2026_01 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_01_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_01_order_ref_idx ON event.scan_event_p2026_01 USING btree (order_ref);


--
-- Name: scan_event_p2026_02_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_02_loc_code_scan_ts_idx ON event.scan_event_p2026_02 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_02_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_02_lpn_scan_ts_idx ON event.scan_event_p2026_02 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_02_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_02_order_ref_idx ON event.scan_event_p2026_02 USING btree (order_ref);


--
-- Name: scan_event_p2026_03_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_03_loc_code_scan_ts_idx ON event.scan_event_p2026_03 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_03_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_03_lpn_scan_ts_idx ON event.scan_event_p2026_03 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_03_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_03_order_ref_idx ON event.scan_event_p2026_03 USING btree (order_ref);


--
-- Name: scan_event_p2026_04_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_04_loc_code_scan_ts_idx ON event.scan_event_p2026_04 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_04_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_04_lpn_scan_ts_idx ON event.scan_event_p2026_04 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_04_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_04_order_ref_idx ON event.scan_event_p2026_04 USING btree (order_ref);


--
-- Name: scan_event_p2026_05_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_05_loc_code_scan_ts_idx ON event.scan_event_p2026_05 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_05_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_05_lpn_scan_ts_idx ON event.scan_event_p2026_05 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_05_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_05_order_ref_idx ON event.scan_event_p2026_05 USING btree (order_ref);


--
-- Name: scan_event_p2026_06_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_06_loc_code_scan_ts_idx ON event.scan_event_p2026_06 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_06_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_06_lpn_scan_ts_idx ON event.scan_event_p2026_06 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_06_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_06_order_ref_idx ON event.scan_event_p2026_06 USING btree (order_ref);


--
-- Name: scan_event_p2026_07_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_07_loc_code_scan_ts_idx ON event.scan_event_p2026_07 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_07_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_07_lpn_scan_ts_idx ON event.scan_event_p2026_07 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_07_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_07_order_ref_idx ON event.scan_event_p2026_07 USING btree (order_ref);


--
-- Name: scan_event_p2026_08_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_08_loc_code_scan_ts_idx ON event.scan_event_p2026_08 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_08_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_08_lpn_scan_ts_idx ON event.scan_event_p2026_08 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_08_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_08_order_ref_idx ON event.scan_event_p2026_08 USING btree (order_ref);


--
-- Name: scan_event_p2026_09_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_09_loc_code_scan_ts_idx ON event.scan_event_p2026_09 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_09_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_09_lpn_scan_ts_idx ON event.scan_event_p2026_09 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_09_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_09_order_ref_idx ON event.scan_event_p2026_09 USING btree (order_ref);


--
-- Name: scan_event_p2026_10_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_10_loc_code_scan_ts_idx ON event.scan_event_p2026_10 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_10_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_10_lpn_scan_ts_idx ON event.scan_event_p2026_10 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_10_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_10_order_ref_idx ON event.scan_event_p2026_10 USING btree (order_ref);


--
-- Name: scan_event_p2026_11_loc_code_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_11_loc_code_scan_ts_idx ON event.scan_event_p2026_11 USING btree (loc_code, scan_ts);


--
-- Name: scan_event_p2026_11_lpn_scan_ts_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_11_lpn_scan_ts_idx ON event.scan_event_p2026_11 USING btree (lpn, scan_ts);


--
-- Name: scan_event_p2026_11_order_ref_idx; Type: INDEX; Schema: event; Owner: flowdeck_owner
--

CREATE INDEX scan_event_p2026_11_order_ref_idx ON event.scan_event_p2026_11 USING btree (order_ref);


--
-- Name: ix_host_ack_message_id; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_host_ack_message_id ON intf.host_ack USING btree (message_id);


--
-- Name: ix_inbound_message_received_at; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_inbound_message_received_at ON intf.inbound_message USING btree (received_at);


--
-- Name: ix_inbound_message_status_received_at; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_inbound_message_status_received_at ON intf.inbound_message USING btree (status, received_at);


--
-- Name: ix_item_staging_batch_no; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_item_staging_batch_no ON intf.item_staging USING btree (batch_no);


--
-- Name: ix_job_run_job_name_started_at; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_job_run_job_name_started_at ON intf.job_run USING btree (job_name, started_at);


--
-- Name: ix_order_staging_batch_no; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_order_staging_batch_no ON intf.order_staging USING btree (batch_no);


--
-- Name: ix_order_staging_order_no; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_order_staging_order_no ON intf.order_staging USING btree (order_no);


--
-- Name: ix_outbound_message_created_at; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_outbound_message_created_at ON intf.outbound_message USING btree (created_at);


--
-- Name: ix_outbound_message_ref_no; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_outbound_message_ref_no ON intf.outbound_message USING btree (ref_no);


--
-- Name: ix_outbound_message_status_created_at; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE INDEX ix_outbound_message_status_created_at ON intf.outbound_message USING btree (status, created_at);


--
-- Name: ux_host_ack_message_id_ack_seq; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_host_ack_message_id_ack_seq ON intf.host_ack USING btree (message_id, ack_seq) WHERE ((status)::text <> 'X'::text);


--
-- Name: ux_inbound_message_payload_md5; Type: INDEX; Schema: intf; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_inbound_message_payload_md5 ON intf.inbound_message USING btree (md5(raw_payload));


--
-- Name: ix_adjustment_item_id_adjusted_at; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_adjustment_item_id_adjusted_at ON inv.adjustment USING btree (item_id, adjusted_at);


--
-- Name: ix_cycle_count_loc_id_counted_at; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_cycle_count_loc_id_counted_at ON inv.cycle_count USING btree (loc_id, counted_at);


--
-- Name: ix_cycle_count_status; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_cycle_count_status ON inv.cycle_count USING btree (status);


--
-- Name: ix_hold_lot_id; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_hold_lot_id ON inv.hold USING btree (lot_id);


--
-- Name: ix_item_description_trgm; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_item_description_trgm ON inv.item USING gin (description public.gin_trgm_ops);


--
-- Name: ix_item_gtin; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_item_gtin ON inv.item USING btree (gtin);


--
-- Name: ix_item_slot_item_id; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_item_slot_item_id ON inv.item_slot USING btree (item_id);


--
-- Name: ix_item_slot_loc_id; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_item_slot_loc_id ON inv.item_slot USING btree (loc_id);


--
-- Name: ix_lot_expire_date; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_lot_expire_date ON inv.lot USING btree (expire_date);


--
-- Name: ix_lpn_item_id_status; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_lpn_item_id_status ON inv.lpn USING btree (item_id, status);


--
-- Name: ix_lpn_loc_id; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_lpn_loc_id ON inv.lpn USING btree (loc_id);


--
-- Name: ix_lpn_parent_lpn; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_lpn_parent_lpn ON inv.lpn USING btree (parent_lpn);


--
-- Name: ix_movement_item_id_moved_at; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_movement_item_id_moved_at ON inv.movement USING btree (item_id, moved_at);


--
-- Name: ix_movement_lpn_moved_at; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_movement_lpn_moved_at ON inv.movement USING btree (lpn, moved_at);


--
-- Name: ix_movement_ref_no; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_movement_ref_no ON inv.movement USING btree (ref_no);


--
-- Name: ix_on_hand_item_id; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_on_hand_item_id ON inv.on_hand USING btree (item_id);


--
-- Name: ix_replen_task_created_at; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_replen_task_created_at ON inv.replen_task USING btree (created_at);


--
-- Name: ix_replen_task_item_id; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_replen_task_item_id ON inv.replen_task USING btree (item_id);


--
-- Name: ix_replen_task_status_priority; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE INDEX ix_replen_task_status_priority ON inv.replen_task USING btree (status, priority);


--
-- Name: ux_item_item_no; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_item_item_no ON inv.item USING btree (item_no);


--
-- Name: ux_lot_alias_item_id_alias_code; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_lot_alias_item_id_alias_code ON inv.lot_alias USING btree (item_id, alias_code);


--
-- Name: ux_lot_item_id_lot_no; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_lot_item_id_lot_no ON inv.lot USING btree (item_id, lot_no);


--
-- Name: ux_lpn_lpn; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_lpn_lpn ON inv.lpn USING btree (lpn);


--
-- Name: ux_on_hand_loc_id_item_id_lot_id; Type: INDEX; Schema: inv; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_on_hand_loc_id_item_id_lot_id ON inv.on_hand USING btree (loc_id, item_id, lot_id);


--
-- Name: ix_label_print_log_lpn; Type: INDEX; Schema: lab; Owner: flowdeck_owner
--

CREATE INDEX ix_label_print_log_lpn ON lab.label_print_log USING btree (lpn);


--
-- Name: ix_label_print_log_printer_code_printed_at; Type: INDEX; Schema: lab; Owner: flowdeck_owner
--

CREATE INDEX ix_label_print_log_printer_code_printed_at ON lab.label_print_log USING btree (printer_code, printed_at);


--
-- Name: ix_label_queue_printer_code_priority; Type: INDEX; Schema: lab; Owner: flowdeck_owner
--

CREATE INDEX ix_label_queue_printer_code_priority ON lab.label_queue USING btree (printer_code, priority);


--
-- Name: ux_serial_block_prefix; Type: INDEX; Schema: lab; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_serial_block_prefix ON lab.serial_block USING btree (prefix);


--
-- Name: ix_allocation_lpn_id; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE INDEX ix_allocation_lpn_id ON ord.allocation USING btree (lpn_id);


--
-- Name: ix_allocation_order_line_id; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE INDEX ix_allocation_order_line_id ON ord.allocation USING btree (order_line_id);


--
-- Name: ix_order_header_customer_id_ship_date; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE INDEX ix_order_header_customer_id_ship_date ON ord.order_header USING btree (customer_id, ship_date);


--
-- Name: ix_order_header_route_code_ship_date; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE INDEX ix_order_header_route_code_ship_date ON ord.order_header USING btree (route_code, ship_date);


--
-- Name: ix_order_header_ship_date; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE INDEX ix_order_header_ship_date ON ord.order_header USING btree (ship_date);


--
-- Name: ix_order_line_item_id; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE INDEX ix_order_line_item_id ON ord.order_line USING btree (item_id);


--
-- Name: ix_order_note_order_id; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE INDEX ix_order_note_order_id ON ord.order_note USING btree (order_id);


--
-- Name: ix_substitution_order_line_id; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE INDEX ix_substitution_order_line_id ON ord.substitution USING btree (order_line_id);


--
-- Name: ux_customer_customer_no; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_customer_customer_no ON ord.customer USING btree (customer_no);


--
-- Name: ux_order_header_order_no; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_order_header_order_no ON ord.order_header USING btree (order_no);


--
-- Name: ux_order_line_order_id_line_no; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_order_line_order_id_line_no ON ord.order_line USING btree (order_id, line_no);


--
-- Name: ux_route_route_code; Type: INDEX; Schema: ord; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_route_route_code ON ord.route USING btree (route_code);


--
-- Name: ix_assignment_operator_id_started_at; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_assignment_operator_id_started_at ON pick.assignment USING btree (operator_id, started_at);


--
-- Name: ix_assignment_wave_id; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_assignment_wave_id ON pick.assignment USING btree (wave_id);


--
-- Name: ix_pick_task_lpn; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_pick_task_lpn ON ONLY pick.pick_task USING btree (lpn);


--
-- Name: ix_pick_task_operator_id_picked_at; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_pick_task_operator_id_picked_at ON ONLY pick.pick_task USING btree (operator_id, picked_at);


--
-- Name: ix_pick_task_wave_id_status; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_pick_task_wave_id_status ON ONLY pick.pick_task USING btree (wave_id, status);


--
-- Name: ix_short_pick_item_id_recorded_at; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_short_pick_item_id_recorded_at ON pick.short_pick USING btree (item_id, recorded_at);


--
-- Name: ix_short_pick_task_id; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_short_pick_task_id ON pick.short_pick USING btree (task_id);


--
-- Name: ix_voice_session_operator_id_started_at; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_voice_session_operator_id_started_at ON pick.voice_session USING btree (operator_id, started_at);


--
-- Name: ix_wave_order_order_id; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_wave_order_order_id ON pick.wave_order USING btree (order_id);


--
-- Name: ix_wave_wave_date; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX ix_wave_wave_date ON pick.wave USING btree (wave_date);


--
-- Name: pick_task_p2025_11_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2025_11_lpn_idx ON pick.pick_task_p2025_11 USING btree (lpn);


--
-- Name: pick_task_p2025_11_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2025_11_operator_id_picked_at_idx ON pick.pick_task_p2025_11 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2025_11_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2025_11_wave_id_status_idx ON pick.pick_task_p2025_11 USING btree (wave_id, status);


--
-- Name: pick_task_p2025_12_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2025_12_lpn_idx ON pick.pick_task_p2025_12 USING btree (lpn);


--
-- Name: pick_task_p2025_12_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2025_12_operator_id_picked_at_idx ON pick.pick_task_p2025_12 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2025_12_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2025_12_wave_id_status_idx ON pick.pick_task_p2025_12 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_01_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_01_lpn_idx ON pick.pick_task_p2026_01 USING btree (lpn);


--
-- Name: pick_task_p2026_01_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_01_operator_id_picked_at_idx ON pick.pick_task_p2026_01 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_01_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_01_wave_id_status_idx ON pick.pick_task_p2026_01 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_02_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_02_lpn_idx ON pick.pick_task_p2026_02 USING btree (lpn);


--
-- Name: pick_task_p2026_02_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_02_operator_id_picked_at_idx ON pick.pick_task_p2026_02 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_02_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_02_wave_id_status_idx ON pick.pick_task_p2026_02 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_03_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_03_lpn_idx ON pick.pick_task_p2026_03 USING btree (lpn);


--
-- Name: pick_task_p2026_03_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_03_operator_id_picked_at_idx ON pick.pick_task_p2026_03 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_03_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_03_wave_id_status_idx ON pick.pick_task_p2026_03 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_04_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_04_lpn_idx ON pick.pick_task_p2026_04 USING btree (lpn);


--
-- Name: pick_task_p2026_04_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_04_operator_id_picked_at_idx ON pick.pick_task_p2026_04 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_04_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_04_wave_id_status_idx ON pick.pick_task_p2026_04 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_05_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_05_lpn_idx ON pick.pick_task_p2026_05 USING btree (lpn);


--
-- Name: pick_task_p2026_05_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_05_operator_id_picked_at_idx ON pick.pick_task_p2026_05 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_05_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_05_wave_id_status_idx ON pick.pick_task_p2026_05 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_06_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_06_lpn_idx ON pick.pick_task_p2026_06 USING btree (lpn);


--
-- Name: pick_task_p2026_06_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_06_operator_id_picked_at_idx ON pick.pick_task_p2026_06 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_06_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_06_wave_id_status_idx ON pick.pick_task_p2026_06 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_07_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_07_lpn_idx ON pick.pick_task_p2026_07 USING btree (lpn);


--
-- Name: pick_task_p2026_07_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_07_operator_id_picked_at_idx ON pick.pick_task_p2026_07 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_07_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_07_wave_id_status_idx ON pick.pick_task_p2026_07 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_08_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_08_lpn_idx ON pick.pick_task_p2026_08 USING btree (lpn);


--
-- Name: pick_task_p2026_08_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_08_operator_id_picked_at_idx ON pick.pick_task_p2026_08 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_08_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_08_wave_id_status_idx ON pick.pick_task_p2026_08 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_09_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_09_lpn_idx ON pick.pick_task_p2026_09 USING btree (lpn);


--
-- Name: pick_task_p2026_09_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_09_operator_id_picked_at_idx ON pick.pick_task_p2026_09 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_09_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_09_wave_id_status_idx ON pick.pick_task_p2026_09 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_10_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_10_lpn_idx ON pick.pick_task_p2026_10 USING btree (lpn);


--
-- Name: pick_task_p2026_10_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_10_operator_id_picked_at_idx ON pick.pick_task_p2026_10 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_10_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_10_wave_id_status_idx ON pick.pick_task_p2026_10 USING btree (wave_id, status);


--
-- Name: pick_task_p2026_11_lpn_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_11_lpn_idx ON pick.pick_task_p2026_11 USING btree (lpn);


--
-- Name: pick_task_p2026_11_operator_id_picked_at_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_11_operator_id_picked_at_idx ON pick.pick_task_p2026_11 USING btree (operator_id, picked_at);


--
-- Name: pick_task_p2026_11_wave_id_status_idx; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE INDEX pick_task_p2026_11_wave_id_status_idx ON pick.pick_task_p2026_11 USING btree (wave_id, status);


--
-- Name: ux_tote_tote_barcode; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_tote_tote_barcode ON pick.tote USING btree (tote_barcode);


--
-- Name: ux_wave_release_queue_wave_id_seq_no; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_wave_release_queue_wave_id_seq_no ON pick.wave_release_queue USING btree (wave_id, seq_no);


--
-- Name: ux_wave_wave_no; Type: INDEX; Schema: pick; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_wave_wave_no ON pick.wave USING btree (wave_no);


--
-- Name: ix_appointment_start_at; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE INDEX ix_appointment_start_at ON recv.appointment USING btree (start_at);


--
-- Name: ix_damage_photo_receipt_id; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE INDEX ix_damage_photo_receipt_id ON recv.damage_photo USING btree (receipt_id);


--
-- Name: ix_po_line_item_id; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE INDEX ix_po_line_item_id ON recv.po_line USING btree (item_id);


--
-- Name: ix_purchase_order_vendor_no; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE INDEX ix_purchase_order_vendor_no ON recv.purchase_order USING btree (vendor_no);


--
-- Name: ix_receipt_arrived_at; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE INDEX ix_receipt_arrived_at ON recv.receipt USING btree (arrived_at);


--
-- Name: ix_receipt_line_lpn; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE INDEX ix_receipt_line_lpn ON recv.receipt_line USING btree (lpn);


--
-- Name: ix_receipt_line_receipt_id; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE INDEX ix_receipt_line_receipt_id ON recv.receipt_line USING btree (receipt_id);


--
-- Name: ix_receipt_po_id; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE INDEX ix_receipt_po_id ON recv.receipt USING btree (po_id);


--
-- Name: ux_po_line_po_id_line_no; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_po_line_po_id_line_no ON recv.po_line USING btree (po_id, line_no);


--
-- Name: ux_purchase_order_po_no; Type: INDEX; Schema: recv; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_purchase_order_po_no ON recv.purchase_order USING btree (po_no);


--
-- Name: ix_daily_lane_totals_ship_date; Type: INDEX; Schema: rpt; Owner: flowdeck_owner
--

CREATE INDEX ix_daily_lane_totals_ship_date ON rpt.daily_lane_totals USING btree (ship_date);


--
-- Name: ix_operator_day_operator_id; Type: INDEX; Schema: rpt; Owner: flowdeck_owner
--

CREATE INDEX ix_operator_day_operator_id ON rpt.operator_day USING btree (operator_id);


--
-- Name: ux_mv_item_velocity; Type: INDEX; Schema: rpt; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_mv_item_velocity ON rpt.mv_item_velocity USING btree (item_id, week_start);


--
-- Name: ux_mv_lane_accuracy; Type: INDEX; Schema: rpt; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_mv_lane_accuracy ON rpt.mv_lane_accuracy USING btree (sorter_id, planned_lane, divert_date);


--
-- Name: ix_carton_order_id; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_carton_order_id ON ship.carton USING btree (order_id);


--
-- Name: ix_carton_route_code_packed_at; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_carton_route_code_packed_at ON ship.carton USING btree (route_code, packed_at);


--
-- Name: ix_carton_trailer_id; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_carton_trailer_id ON ship.carton USING btree (trailer_id);


--
-- Name: ix_load_photo_carton_lpn; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_load_photo_carton_lpn ON ship.load_photo USING btree (carton_lpn);


--
-- Name: ix_load_photo_trailer_id; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_load_photo_trailer_id ON ship.load_photo USING btree (trailer_id);


--
-- Name: ix_load_plan_route_code_ship_date; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_load_plan_route_code_ship_date ON ship.load_plan USING btree (route_code, ship_date);


--
-- Name: ix_stop_customer_id; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_stop_customer_id ON ship.stop USING btree (customer_id);


--
-- Name: ix_stop_trailer_id; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_stop_trailer_id ON ship.stop USING btree (trailer_id);


--
-- Name: ix_trailer_departed_at; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_trailer_departed_at ON ship.trailer USING btree (departed_at);


--
-- Name: ix_trailer_trailer_no; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE INDEX ix_trailer_trailer_no ON ship.trailer USING btree (trailer_no);


--
-- Name: ux_bol_bol_no; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_bol_bol_no ON ship.bol USING btree (bol_no);


--
-- Name: ux_carton_carton_lpn; Type: INDEX; Schema: ship; Owner: flowdeck_owner
--

CREATE UNIQUE INDEX ux_carton_carton_lpn ON ship.carton USING btree (carton_lpn);


--
-- Name: conveyor_fault_p2025_11_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2025_11_pkey;


--
-- Name: conveyor_fault_p2025_11_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2025_11_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2025_12_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2025_12_pkey;


--
-- Name: conveyor_fault_p2025_12_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2025_12_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_01_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_01_pkey;


--
-- Name: conveyor_fault_p2026_01_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_01_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_02_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_02_pkey;


--
-- Name: conveyor_fault_p2026_02_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_02_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_03_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_03_pkey;


--
-- Name: conveyor_fault_p2026_03_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_03_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_04_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_04_pkey;


--
-- Name: conveyor_fault_p2026_04_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_04_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_05_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_05_pkey;


--
-- Name: conveyor_fault_p2026_05_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_05_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_06_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_06_pkey;


--
-- Name: conveyor_fault_p2026_06_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_06_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_07_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_07_pkey;


--
-- Name: conveyor_fault_p2026_07_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_07_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_08_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_08_pkey;


--
-- Name: conveyor_fault_p2026_08_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_08_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_09_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_09_pkey;


--
-- Name: conveyor_fault_p2026_09_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_09_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_10_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_10_pkey;


--
-- Name: conveyor_fault_p2026_10_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_10_plc_code_fault_ts_idx;


--
-- Name: conveyor_fault_p2026_11_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.conveyor_fault_pkey ATTACH PARTITION event.conveyor_fault_p2026_11_pkey;


--
-- Name: conveyor_fault_p2026_11_plc_code_fault_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_conveyor_fault_plc_code_fault_ts ATTACH PARTITION event.conveyor_fault_p2026_11_plc_code_fault_ts_idx;


--
-- Name: divert_event_p2025_11_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2025_11_lpn_idx;


--
-- Name: divert_event_p2025_11_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2025_11_pkey;


--
-- Name: divert_event_p2025_11_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2025_11_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2025_12_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2025_12_lpn_idx;


--
-- Name: divert_event_p2025_12_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2025_12_pkey;


--
-- Name: divert_event_p2025_12_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2025_12_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_01_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_01_lpn_idx;


--
-- Name: divert_event_p2026_01_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_01_pkey;


--
-- Name: divert_event_p2026_01_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_01_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_02_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_02_lpn_idx;


--
-- Name: divert_event_p2026_02_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_02_pkey;


--
-- Name: divert_event_p2026_02_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_02_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_03_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_03_lpn_idx;


--
-- Name: divert_event_p2026_03_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_03_pkey;


--
-- Name: divert_event_p2026_03_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_03_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_04_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_04_lpn_idx;


--
-- Name: divert_event_p2026_04_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_04_pkey;


--
-- Name: divert_event_p2026_04_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_04_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_05_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_05_lpn_idx;


--
-- Name: divert_event_p2026_05_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_05_pkey;


--
-- Name: divert_event_p2026_05_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_05_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_06_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_06_lpn_idx;


--
-- Name: divert_event_p2026_06_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_06_pkey;


--
-- Name: divert_event_p2026_06_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_06_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_07_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_07_lpn_idx;


--
-- Name: divert_event_p2026_07_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_07_pkey;


--
-- Name: divert_event_p2026_07_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_07_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_08_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_08_lpn_idx;


--
-- Name: divert_event_p2026_08_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_08_pkey;


--
-- Name: divert_event_p2026_08_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_08_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_09_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_09_lpn_idx;


--
-- Name: divert_event_p2026_09_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_09_pkey;


--
-- Name: divert_event_p2026_09_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_09_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_10_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_10_lpn_idx;


--
-- Name: divert_event_p2026_10_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_10_pkey;


--
-- Name: divert_event_p2026_10_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_10_sorter_id_divert_ts_idx;


--
-- Name: divert_event_p2026_11_lpn_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_lpn ATTACH PARTITION event.divert_event_p2026_11_lpn_idx;


--
-- Name: divert_event_p2026_11_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.divert_event_pkey ATTACH PARTITION event.divert_event_p2026_11_pkey;


--
-- Name: divert_event_p2026_11_sorter_id_divert_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_divert_event_sorter_id_divert_ts ATTACH PARTITION event.divert_event_p2026_11_sorter_id_divert_ts_idx;


--
-- Name: scan_event_p2025_11_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2025_11_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2025_11_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2025_11_lpn_scan_ts_idx;


--
-- Name: scan_event_p2025_11_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2025_11_order_ref_idx;


--
-- Name: scan_event_p2025_11_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2025_11_pkey;


--
-- Name: scan_event_p2025_12_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2025_12_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2025_12_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2025_12_lpn_scan_ts_idx;


--
-- Name: scan_event_p2025_12_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2025_12_order_ref_idx;


--
-- Name: scan_event_p2025_12_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2025_12_pkey;


--
-- Name: scan_event_p2026_01_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_01_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_01_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_01_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_01_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_01_order_ref_idx;


--
-- Name: scan_event_p2026_01_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_01_pkey;


--
-- Name: scan_event_p2026_02_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_02_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_02_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_02_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_02_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_02_order_ref_idx;


--
-- Name: scan_event_p2026_02_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_02_pkey;


--
-- Name: scan_event_p2026_03_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_03_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_03_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_03_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_03_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_03_order_ref_idx;


--
-- Name: scan_event_p2026_03_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_03_pkey;


--
-- Name: scan_event_p2026_04_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_04_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_04_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_04_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_04_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_04_order_ref_idx;


--
-- Name: scan_event_p2026_04_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_04_pkey;


--
-- Name: scan_event_p2026_05_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_05_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_05_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_05_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_05_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_05_order_ref_idx;


--
-- Name: scan_event_p2026_05_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_05_pkey;


--
-- Name: scan_event_p2026_06_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_06_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_06_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_06_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_06_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_06_order_ref_idx;


--
-- Name: scan_event_p2026_06_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_06_pkey;


--
-- Name: scan_event_p2026_07_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_07_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_07_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_07_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_07_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_07_order_ref_idx;


--
-- Name: scan_event_p2026_07_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_07_pkey;


--
-- Name: scan_event_p2026_08_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_08_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_08_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_08_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_08_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_08_order_ref_idx;


--
-- Name: scan_event_p2026_08_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_08_pkey;


--
-- Name: scan_event_p2026_09_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_09_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_09_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_09_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_09_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_09_order_ref_idx;


--
-- Name: scan_event_p2026_09_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_09_pkey;


--
-- Name: scan_event_p2026_10_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_10_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_10_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_10_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_10_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_10_order_ref_idx;


--
-- Name: scan_event_p2026_10_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_10_pkey;


--
-- Name: scan_event_p2026_11_loc_code_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_loc_code_scan_ts ATTACH PARTITION event.scan_event_p2026_11_loc_code_scan_ts_idx;


--
-- Name: scan_event_p2026_11_lpn_scan_ts_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_lpn_scan_ts ATTACH PARTITION event.scan_event_p2026_11_lpn_scan_ts_idx;


--
-- Name: scan_event_p2026_11_order_ref_idx; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.ix_scan_event_order_ref ATTACH PARTITION event.scan_event_p2026_11_order_ref_idx;


--
-- Name: scan_event_p2026_11_pkey; Type: INDEX ATTACH; Schema: event; Owner: flowdeck_owner
--

ALTER INDEX event.scan_event_pkey ATTACH PARTITION event.scan_event_p2026_11_pkey;


--
-- Name: pick_task_p2025_11_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2025_11_lpn_idx;


--
-- Name: pick_task_p2025_11_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2025_11_operator_id_picked_at_idx;


--
-- Name: pick_task_p2025_11_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2025_11_pkey;


--
-- Name: pick_task_p2025_11_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2025_11_wave_id_status_idx;


--
-- Name: pick_task_p2025_12_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2025_12_lpn_idx;


--
-- Name: pick_task_p2025_12_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2025_12_operator_id_picked_at_idx;


--
-- Name: pick_task_p2025_12_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2025_12_pkey;


--
-- Name: pick_task_p2025_12_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2025_12_wave_id_status_idx;


--
-- Name: pick_task_p2026_01_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_01_lpn_idx;


--
-- Name: pick_task_p2026_01_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_01_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_01_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_01_pkey;


--
-- Name: pick_task_p2026_01_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_01_wave_id_status_idx;


--
-- Name: pick_task_p2026_02_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_02_lpn_idx;


--
-- Name: pick_task_p2026_02_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_02_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_02_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_02_pkey;


--
-- Name: pick_task_p2026_02_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_02_wave_id_status_idx;


--
-- Name: pick_task_p2026_03_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_03_lpn_idx;


--
-- Name: pick_task_p2026_03_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_03_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_03_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_03_pkey;


--
-- Name: pick_task_p2026_03_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_03_wave_id_status_idx;


--
-- Name: pick_task_p2026_04_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_04_lpn_idx;


--
-- Name: pick_task_p2026_04_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_04_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_04_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_04_pkey;


--
-- Name: pick_task_p2026_04_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_04_wave_id_status_idx;


--
-- Name: pick_task_p2026_05_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_05_lpn_idx;


--
-- Name: pick_task_p2026_05_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_05_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_05_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_05_pkey;


--
-- Name: pick_task_p2026_05_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_05_wave_id_status_idx;


--
-- Name: pick_task_p2026_06_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_06_lpn_idx;


--
-- Name: pick_task_p2026_06_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_06_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_06_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_06_pkey;


--
-- Name: pick_task_p2026_06_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_06_wave_id_status_idx;


--
-- Name: pick_task_p2026_07_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_07_lpn_idx;


--
-- Name: pick_task_p2026_07_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_07_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_07_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_07_pkey;


--
-- Name: pick_task_p2026_07_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_07_wave_id_status_idx;


--
-- Name: pick_task_p2026_08_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_08_lpn_idx;


--
-- Name: pick_task_p2026_08_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_08_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_08_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_08_pkey;


--
-- Name: pick_task_p2026_08_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_08_wave_id_status_idx;


--
-- Name: pick_task_p2026_09_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_09_lpn_idx;


--
-- Name: pick_task_p2026_09_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_09_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_09_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_09_pkey;


--
-- Name: pick_task_p2026_09_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_09_wave_id_status_idx;


--
-- Name: pick_task_p2026_10_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_10_lpn_idx;


--
-- Name: pick_task_p2026_10_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_10_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_10_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_10_pkey;


--
-- Name: pick_task_p2026_10_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_10_wave_id_status_idx;


--
-- Name: pick_task_p2026_11_lpn_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_lpn ATTACH PARTITION pick.pick_task_p2026_11_lpn_idx;


--
-- Name: pick_task_p2026_11_operator_id_picked_at_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_operator_id_picked_at ATTACH PARTITION pick.pick_task_p2026_11_operator_id_picked_at_idx;


--
-- Name: pick_task_p2026_11_pkey; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.pick_task_pkey ATTACH PARTITION pick.pick_task_p2026_11_pkey;


--
-- Name: pick_task_p2026_11_wave_id_status_idx; Type: INDEX ATTACH; Schema: pick; Owner: flowdeck_owner
--

ALTER INDEX pick.ix_pick_task_wave_id_status ATTACH PARTITION pick.pick_task_p2026_11_wave_id_status_idx;


--
-- Name: location trg_audit; Type: TRIGGER; Schema: cfg; Owner: flowdeck_owner
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON cfg.location FOR EACH ROW EXECUTE PROCEDURE audit.f_log_change();


--
-- Name: parameter trg_audit; Type: TRIGGER; Schema: cfg; Owner: flowdeck_owner
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON cfg.parameter FOR EACH ROW EXECUTE PROCEDURE audit.f_log_change();


--
-- Name: hold trg_audit; Type: TRIGGER; Schema: inv; Owner: flowdeck_owner
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON inv.hold FOR EACH ROW EXECUTE PROCEDURE audit.f_log_change();


--
-- Name: item trg_audit; Type: TRIGGER; Schema: inv; Owner: flowdeck_owner
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON inv.item FOR EACH ROW EXECUTE PROCEDURE audit.f_log_change();


--
-- Name: item_slot trg_audit; Type: TRIGGER; Schema: inv; Owner: flowdeck_owner
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON inv.item_slot FOR EACH ROW EXECUTE PROCEDURE audit.f_log_change();


--
-- Name: order_header trg_audit; Type: TRIGGER; Schema: ord; Owner: flowdeck_owner
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON ord.order_header FOR EACH ROW EXECUTE PROCEDURE audit.f_log_change();


--
-- Name: location location_zone_id_fkey; Type: FK CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.location
    ADD CONSTRAINT location_zone_id_fkey FOREIGN KEY (zone_id) REFERENCES cfg.zone(zone_id);


--
-- Name: zone zone_site_id_fkey; Type: FK CONSTRAINT; Schema: cfg; Owner: flowdeck_owner
--

ALTER TABLE ONLY cfg.zone
    ADD CONSTRAINT zone_site_id_fkey FOREIGN KEY (site_id) REFERENCES cfg.site(site_id);


--
-- Name: uw_claim uw_claim_trailer_id_fkey; Type: FK CONSTRAINT; Schema: cust; Owner: flowdeck_owner
--

ALTER TABLE ONLY cust.uw_claim
    ADD CONSTRAINT uw_claim_trailer_id_fkey FOREIGN KEY (trailer_id) REFERENCES ship.trailer(trailer_id);


--
-- Name: lot lot_item_id_fkey; Type: FK CONSTRAINT; Schema: inv; Owner: flowdeck_owner
--

ALTER TABLE ONLY inv.lot
    ADD CONSTRAINT lot_item_id_fkey FOREIGN KEY (item_id) REFERENCES inv.item(item_id);


--
-- Name: order_header order_header_customer_id_fkey; Type: FK CONSTRAINT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.order_header
    ADD CONSTRAINT order_header_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES ord.customer(customer_id);


--
-- Name: order_line order_line_order_id_fkey; Type: FK CONSTRAINT; Schema: ord; Owner: flowdeck_owner
--

ALTER TABLE ONLY ord.order_line
    ADD CONSTRAINT order_line_order_id_fkey FOREIGN KEY (order_id) REFERENCES ord.order_header(order_id);


--
-- Name: wave_order wave_order_wave_id_fkey; Type: FK CONSTRAINT; Schema: pick; Owner: flowdeck_owner
--

ALTER TABLE ONLY pick.wave_order
    ADD CONSTRAINT wave_order_wave_id_fkey FOREIGN KEY (wave_id) REFERENCES pick.wave(wave_id);


--
-- Name: damage_photo damage_photo_receipt_id_fkey; Type: FK CONSTRAINT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.damage_photo
    ADD CONSTRAINT damage_photo_receipt_id_fkey FOREIGN KEY (receipt_id) REFERENCES recv.receipt(receipt_id);


--
-- Name: po_line po_line_po_id_fkey; Type: FK CONSTRAINT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.po_line
    ADD CONSTRAINT po_line_po_id_fkey FOREIGN KEY (po_id) REFERENCES recv.purchase_order(po_id);


--
-- Name: receipt_line receipt_line_receipt_id_fkey; Type: FK CONSTRAINT; Schema: recv; Owner: flowdeck_owner
--

ALTER TABLE ONLY recv.receipt_line
    ADD CONSTRAINT receipt_line_receipt_id_fkey FOREIGN KEY (receipt_id) REFERENCES recv.receipt(receipt_id);


--
-- Name: load_photo load_photo_trailer_id_fkey; Type: FK CONSTRAINT; Schema: ship; Owner: flowdeck_owner
--

ALTER TABLE ONLY ship.load_photo
    ADD CONSTRAINT load_photo_trailer_id_fkey FOREIGN KEY (trailer_id) REFERENCES ship.trailer(trailer_id);


--
-- Name: SCHEMA public; Type: ACL; Schema: -; Owner: flowdeck_owner
--

REVOKE USAGE ON SCHEMA public FROM PUBLIC;
GRANT ALL ON SCHEMA public TO PUBLIC;


--
-- PostgreSQL database dump complete
--

