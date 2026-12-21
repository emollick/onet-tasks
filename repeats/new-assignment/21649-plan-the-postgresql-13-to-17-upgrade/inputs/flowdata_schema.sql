--
-- PostgreSQL database dump
--

-- Dumped from database version 13.16 (Ubuntu 13.16-1.pgdg22.04+1)
-- Dumped by pg_dump version 13.16 (Ubuntu 13.16-1.pgdg22.04+1)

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
-- Name: pg_stat_statements; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_stat_statements WITH SCHEMA public;


--
-- Name: EXTENSION pg_stat_statements; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION pg_stat_statements IS 'track planning and execution statistics of all SQL statements executed';


--
-- Name: pg_trgm; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_trgm WITH SCHEMA public;


--
-- Name: EXTENSION pg_trgm; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION pg_trgm IS 'text similarity measurement and index searching based on trigrams';


--
-- Name: postgis; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS postgis WITH SCHEMA public;


--
-- Name: EXTENSION postgis; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION postgis IS 'PostGIS geometry and geography spatial types and functions';


--
-- Name: stage_to_cfs(double precision, double precision, double precision, double precision); Type: FUNCTION; Schema: public; Owner: kcadmin
--

CREATE FUNCTION public.stage_to_cfs(coeff double precision, expo double precision, gage_offset double precision, stage_ft double precision) RETURNS double precision
    LANGUAGE sql IMMUTABLE STRICT PARALLEL SAFE
    AS $_$
  SELECT CASE WHEN $4 <= $3 THEN 0::double precision
              ELSE $1 * power($4 - $3, $2) END
$_$;


ALTER FUNCTION public.stage_to_cfs(coeff double precision, expo double precision, gage_offset double precision, stage_ft double precision) OWNER TO kcadmin;

--
-- Name: FUNCTION stage_to_cfs(coeff double precision, expo double precision, gage_offset double precision, stage_ft double precision); Type: COMMENT; Schema: public; Owner: kcadmin
--

COMMENT ON FUNCTION public.stage_to_cfs(coeff double precision, expo double precision, gage_offset double precision, stage_ft double precision) IS 'Q = C*(h-e)^n. Parshall flumes and rated sections both use this.';


--
-- Name: touch_updated_at(); Type: FUNCTION; Schema: public; Owner: kcadmin
--

CREATE FUNCTION public.touch_updated_at() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  NEW.updated_at := now();
  RETURN NEW;
END;
$$;


ALTER FUNCTION public.touch_updated_at() OWNER TO kcadmin;

--
-- Name: array_accum(anyelement); Type: AGGREGATE; Schema: public; Owner: kcadmin
--

CREATE AGGREGATE public.array_accum(anyelement) (
    SFUNC = array_append,
    STYPE = anyarray,
    INITCOND = '{}'
);


ALTER AGGREGATE public.array_accum(anyelement) OWNER TO kcadmin;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: alarm_event; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.alarm_event (
    event_id bigint NOT NULL,
    rule_id integer NOT NULL,
    opened_at timestamp with time zone NOT NULL,
    cleared_at timestamp with time zone,
    value double precision,
    ack_by text
);


ALTER TABLE public.alarm_event OWNER TO kcadmin;

--
-- Name: alarm_event_event_id_seq; Type: SEQUENCE; Schema: public; Owner: kcadmin
--

CREATE SEQUENCE public.alarm_event_event_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.alarm_event_event_id_seq OWNER TO kcadmin;

--
-- Name: alarm_event_event_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: kcadmin
--

ALTER SEQUENCE public.alarm_event_event_id_seq OWNED BY public.alarm_event.event_id;


--
-- Name: alarm_rule; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.alarm_rule (
    rule_id integer NOT NULL,
    channel_id integer NOT NULL,
    low_limit double precision,
    high_limit double precision,
    stale_minutes integer DEFAULT 45 NOT NULL,
    notify_phone text,
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE public.alarm_rule OWNER TO kcadmin;

--
-- Name: alarm_rule_rule_id_seq; Type: SEQUENCE; Schema: public; Owner: kcadmin
--

CREATE SEQUENCE public.alarm_rule_rule_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.alarm_rule_rule_id_seq OWNER TO kcadmin;

--
-- Name: alarm_rule_rule_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: kcadmin
--

ALTER SEQUENCE public.alarm_rule_rule_id_seq OWNED BY public.alarm_rule.rule_id;


--
-- Name: auth_user; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.auth_user (
    id integer NOT NULL,
    password character varying(128) NOT NULL,
    last_login timestamp with time zone,
    is_superuser boolean NOT NULL,
    username character varying(150) NOT NULL,
    email character varying(254) NOT NULL,
    is_active boolean NOT NULL,
    date_joined timestamp with time zone NOT NULL
);


ALTER TABLE public.auth_user OWNER TO kcadmin;

--
-- Name: auth_user_id_seq; Type: SEQUENCE; Schema: public; Owner: kcadmin
--

CREATE SEQUENCE public.auth_user_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.auth_user_id_seq OWNER TO kcadmin;

--
-- Name: auth_user_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: kcadmin
--

ALTER SEQUENCE public.auth_user_id_seq OWNED BY public.auth_user.id;


--
-- Name: channel; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.channel (
    channel_id integer NOT NULL,
    station_id integer NOT NULL,
    param_code text NOT NULL,
    unit text NOT NULL,
    interval_sec integer DEFAULT 300 NOT NULL,
    sensor_sn text,
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE public.channel OWNER TO kcadmin;

--
-- Name: COLUMN channel.param_code; Type: COMMENT; Schema: public; Owner: kcadmin
--

COMMENT ON COLUMN public.channel.param_code IS 'STG stage ft, GPOS gate position in, BATT, TEMP, RSSI, TURB (3 sites)';


--
-- Name: channel_channel_id_seq; Type: SEQUENCE; Schema: public; Owner: kcadmin
--

CREATE SEQUENCE public.channel_channel_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.channel_channel_id_seq OWNER TO kcadmin;

--
-- Name: channel_channel_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: kcadmin
--

ALTER SEQUENCE public.channel_channel_id_seq OWNED BY public.channel.channel_id;


--
-- Name: client; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.client (
    client_id integer NOT NULL,
    client_code text NOT NULL,
    name text NOT NULL,
    kind text DEFAULT 'ditch_co'::text NOT NULL,
    billing_email text,
    active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT client_kind_check CHECK ((kind = ANY (ARRAY['ditch_co'::text, 'irr_dist'::text, 'ranch'::text, 'municipal'::text, 'other'::text])))
);


ALTER TABLE public.client OWNER TO kcadmin;

--
-- Name: client_client_id_seq; Type: SEQUENCE; Schema: public; Owner: kcadmin
--

CREATE SEQUENCE public.client_client_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.client_client_id_seq OWNER TO kcadmin;

--
-- Name: client_client_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: kcadmin
--

ALTER SEQUENCE public.client_client_id_seq OWNED BY public.client.client_id;


--
-- Name: django_migrations; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.django_migrations (
    id bigint NOT NULL,
    app character varying(255) NOT NULL,
    name character varying(255) NOT NULL,
    applied timestamp with time zone NOT NULL
);


ALTER TABLE public.django_migrations OWNER TO kcadmin;

--
-- Name: django_migrations_id_seq; Type: SEQUENCE; Schema: public; Owner: kcadmin
--

CREATE SEQUENCE public.django_migrations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.django_migrations_id_seq OWNER TO kcadmin;

--
-- Name: django_migrations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: kcadmin
--

ALTER SEQUENCE public.django_migrations_id_seq OWNED BY public.django_migrations.id;


--
-- Name: django_session; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.django_session (
    session_key character varying(40) NOT NULL,
    session_data text NOT NULL,
    expire_date timestamp with time zone NOT NULL
);


ALTER TABLE public.django_session OWNER TO kcadmin;

--
-- Name: rating; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.rating (
    rating_id integer NOT NULL,
    channel_id integer NOT NULL,
    coeff double precision NOT NULL,
    expo double precision NOT NULL,
    gage_offset double precision DEFAULT 0 NOT NULL,
    valid_from timestamp with time zone NOT NULL,
    valid_to timestamp with time zone,
    rated_by text,
    note text
);


ALTER TABLE public.rating OWNER TO kcadmin;

--
-- Name: reading; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
)
PARTITION BY RANGE (ts);


ALTER TABLE public.reading OWNER TO kcadmin;

--
-- Name: mv_daily_flow; Type: MATERIALIZED VIEW; Schema: public; Owner: kcadmin
--

CREATE MATERIALIZED VIEW public.mv_daily_flow AS
 SELECT r.channel_id,
    (timezone('America/Denver'::text, r.ts))::date AS flow_day,
    avg(public.stage_to_cfs(q.coeff, q.expo, q.gage_offset, r.value)) AS mean_cfs,
    max(public.stage_to_cfs(q.coeff, q.expo, q.gage_offset, r.value)) AS max_cfs,
    count(*) AS n
   FROM (public.reading r
     JOIN public.rating q ON (((q.channel_id = r.channel_id) AND (r.ts >= q.valid_from) AND ((q.valid_to IS NULL) OR (r.ts < q.valid_to)))))
  WHERE ((r.ts >= '2025-11-01 00:00:00-06'::timestamp with time zone) AND (r.qflag < 8))
  GROUP BY r.channel_id, ((timezone('America/Denver'::text, r.ts))::date)
  WITH NO DATA;


ALTER MATERIALIZED VIEW public.mv_daily_flow OWNER TO kcadmin;

--
-- Name: MATERIALIZED VIEW mv_daily_flow; Type: COMMENT; Schema: public; Owner: kcadmin
--

COMMENT ON MATERIALIZED VIEW public.mv_daily_flow IS 'Current irrigation year only (Nov 1 start). Recreate with new date every November.';


--
-- Name: mv_latest_reading; Type: MATERIALIZED VIEW; Schema: public; Owner: kcadmin
--

CREATE MATERIALIZED VIEW public.mv_latest_reading AS
 SELECT DISTINCT ON (r.channel_id) r.channel_id,
    r.ts,
    r.value,
    r.qflag
   FROM public.reading r
  WHERE (r.ts > (now() - '2 days'::interval))
  ORDER BY r.channel_id, r.ts DESC
  WITH NO DATA;


ALTER MATERIALIZED VIEW public.mv_latest_reading OWNER TO kcadmin;

--
-- Name: old_wonderware_import; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.old_wonderware_import (
    tag text,
    t timestamp without time zone,
    v numeric,
    src_file text
);


ALTER TABLE public.old_wonderware_import OWNER TO kcadmin;

--
-- Name: TABLE old_wonderware_import; Type: COMMENT; Schema: public; Owner: kcadmin
--

COMMENT ON TABLE public.old_wonderware_import IS 'RM 2017 - leave alone, state asked about it once';


--
-- Name: portal_user_client; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.portal_user_client (
    user_id integer NOT NULL,
    client_id integer NOT NULL,
    role text DEFAULT 'rider'::text NOT NULL
);


ALTER TABLE public.portal_user_client OWNER TO kcadmin;

--
-- Name: rating_rating_id_seq; Type: SEQUENCE; Schema: public; Owner: kcadmin
--

CREATE SEQUENCE public.rating_rating_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.rating_rating_id_seq OWNER TO kcadmin;

--
-- Name: rating_rating_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: kcadmin
--

ALTER SEQUENCE public.rating_rating_id_seq OWNED BY public.rating.rating_id;


--
-- Name: raw_payload; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.raw_payload (
    payload_id bigint NOT NULL,
    station_id integer,
    received_at timestamp with time zone DEFAULT now() NOT NULL,
    gateway text,
    body jsonb NOT NULL
);


ALTER TABLE public.raw_payload OWNER TO kcadmin;

--
-- Name: TABLE raw_payload; Type: COMMENT; Schema: public; Owner: kcadmin
--

COMMENT ON TABLE public.raw_payload IS 'Keep 13 months, pruned by ingest on the 1st';


--
-- Name: raw_payload_payload_id_seq; Type: SEQUENCE; Schema: public; Owner: kcadmin
--

CREATE SEQUENCE public.raw_payload_payload_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.raw_payload_payload_id_seq OWNER TO kcadmin;

--
-- Name: raw_payload_payload_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: kcadmin
--

ALTER SEQUENCE public.raw_payload_payload_id_seq OWNED BY public.raw_payload.payload_id;


--
-- Name: reading_default; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_default (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_default OWNER TO kcadmin;

--
-- Name: reading_y2016; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2016 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2016 OWNER TO kcadmin;

--
-- Name: reading_y2017; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2017 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2017 OWNER TO kcadmin;

--
-- Name: reading_y2018; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2018 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2018 OWNER TO kcadmin;

--
-- Name: reading_y2019; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2019 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2019 OWNER TO kcadmin;

--
-- Name: reading_y2020; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2020 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2020 OWNER TO kcadmin;

--
-- Name: reading_y2021; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2021 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2021 OWNER TO kcadmin;

--
-- Name: reading_y2022; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2022 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2022 OWNER TO kcadmin;

--
-- Name: reading_y2023; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2023 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2023 OWNER TO kcadmin;

--
-- Name: reading_y2024; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2024 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2024 OWNER TO kcadmin;

--
-- Name: reading_y2025; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2025 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2025 OWNER TO kcadmin;

--
-- Name: reading_y2026; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.reading_y2026 (
    channel_id integer NOT NULL,
    ts timestamp with time zone NOT NULL,
    value double precision,
    qflag smallint DEFAULT 0 NOT NULL
);


ALTER TABLE public.reading_y2026 OWNER TO kcadmin;

--
-- Name: station; Type: TABLE; Schema: public; Owner: kcadmin
--

CREATE TABLE public.station (
    station_id integer NOT NULL,
    client_id integer NOT NULL,
    station_code text NOT NULL,
    name text NOT NULL,
    geom public.geometry(Point,4326),
    structure_type text,
    logger_model text,
    modem_imei text,
    wdid text,
    installed_on date,
    retired_on date,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.station OWNER TO kcadmin;

--
-- Name: COLUMN station.wdid; Type: COMMENT; Schema: public; Owner: kcadmin
--

COMMENT ON COLUMN public.station.wdid IS 'State structure number where there is one';


--
-- Name: station_station_id_seq; Type: SEQUENCE; Schema: public; Owner: kcadmin
--

CREATE SEQUENCE public.station_station_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.station_station_id_seq OWNER TO kcadmin;

--
-- Name: station_station_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: kcadmin
--

ALTER SEQUENCE public.station_station_id_seq OWNED BY public.station.station_id;


--
-- Name: v_alarm_open; Type: VIEW; Schema: public; Owner: kcadmin
--

CREATE VIEW public.v_alarm_open AS
 SELECT e.event_id,
    s.station_code,
    c.param_code,
    e.opened_at,
    e.value,
    r.notify_phone
   FROM (((public.alarm_event e
     JOIN public.alarm_rule r USING (rule_id))
     JOIN public.channel c USING (channel_id))
     JOIN public.station s USING (station_id))
  WHERE (e.cleared_at IS NULL);


ALTER VIEW public.v_alarm_open OWNER TO kcadmin;

--
-- Name: v_station_channels; Type: VIEW; Schema: public; Owner: kcadmin
--

CREATE VIEW public.v_station_channels AS
 SELECT s.station_id,
    s.station_code,
    s.name,
    s.client_id,
    count(*) AS n_channels,
    array_to_string(public.array_accum(c.param_code ORDER BY c.param_code), ', '::text) AS channels
   FROM (public.station s
     JOIN public.channel c USING (station_id))
  WHERE (c.active AND (s.retired_on IS NULL))
  GROUP BY s.station_id, s.station_code, s.name, s.client_id;


ALTER VIEW public.v_station_channels OWNER TO kcadmin;

--
-- Name: reading_default; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_default DEFAULT;


--
-- Name: reading_y2016; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2016 FOR VALUES FROM ('2016-01-01 00:00:00-07') TO ('2017-01-01 00:00:00-07');


--
-- Name: reading_y2017; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2017 FOR VALUES FROM ('2017-01-01 00:00:00-07') TO ('2018-01-01 00:00:00-07');


--
-- Name: reading_y2018; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2018 FOR VALUES FROM ('2018-01-01 00:00:00-07') TO ('2019-01-01 00:00:00-07');


--
-- Name: reading_y2019; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2019 FOR VALUES FROM ('2019-01-01 00:00:00-07') TO ('2020-01-01 00:00:00-07');


--
-- Name: reading_y2020; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2020 FOR VALUES FROM ('2020-01-01 00:00:00-07') TO ('2021-01-01 00:00:00-07');


--
-- Name: reading_y2021; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2021 FOR VALUES FROM ('2021-01-01 00:00:00-07') TO ('2022-01-01 00:00:00-07');


--
-- Name: reading_y2022; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2022 FOR VALUES FROM ('2022-01-01 00:00:00-07') TO ('2023-01-01 00:00:00-07');


--
-- Name: reading_y2023; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2023 FOR VALUES FROM ('2023-01-01 00:00:00-07') TO ('2024-01-01 00:00:00-07');


--
-- Name: reading_y2024; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2024 FOR VALUES FROM ('2024-01-01 00:00:00-07') TO ('2025-01-01 00:00:00-07');


--
-- Name: reading_y2025; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2025 FOR VALUES FROM ('2025-01-01 00:00:00-07') TO ('2026-01-01 00:00:00-07');


--
-- Name: reading_y2026; Type: TABLE ATTACH; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading ATTACH PARTITION public.reading_y2026 FOR VALUES FROM ('2026-01-01 00:00:00-07') TO ('2027-01-01 00:00:00-07');


--
-- Name: alarm_event event_id; Type: DEFAULT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.alarm_event ALTER COLUMN event_id SET DEFAULT nextval('public.alarm_event_event_id_seq'::regclass);


--
-- Name: alarm_rule rule_id; Type: DEFAULT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.alarm_rule ALTER COLUMN rule_id SET DEFAULT nextval('public.alarm_rule_rule_id_seq'::regclass);


--
-- Name: auth_user id; Type: DEFAULT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.auth_user ALTER COLUMN id SET DEFAULT nextval('public.auth_user_id_seq'::regclass);


--
-- Name: channel channel_id; Type: DEFAULT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.channel ALTER COLUMN channel_id SET DEFAULT nextval('public.channel_channel_id_seq'::regclass);


--
-- Name: client client_id; Type: DEFAULT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.client ALTER COLUMN client_id SET DEFAULT nextval('public.client_client_id_seq'::regclass);


--
-- Name: django_migrations id; Type: DEFAULT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.django_migrations ALTER COLUMN id SET DEFAULT nextval('public.django_migrations_id_seq'::regclass);


--
-- Name: rating rating_id; Type: DEFAULT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.rating ALTER COLUMN rating_id SET DEFAULT nextval('public.rating_rating_id_seq'::regclass);


--
-- Name: raw_payload payload_id; Type: DEFAULT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.raw_payload ALTER COLUMN payload_id SET DEFAULT nextval('public.raw_payload_payload_id_seq'::regclass);


--
-- Name: station station_id; Type: DEFAULT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.station ALTER COLUMN station_id SET DEFAULT nextval('public.station_station_id_seq'::regclass);


--
-- Name: alarm_event alarm_event_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.alarm_event
    ADD CONSTRAINT alarm_event_pkey PRIMARY KEY (event_id);


--
-- Name: alarm_rule alarm_rule_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.alarm_rule
    ADD CONSTRAINT alarm_rule_pkey PRIMARY KEY (rule_id);


--
-- Name: auth_user auth_user_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.auth_user
    ADD CONSTRAINT auth_user_pkey PRIMARY KEY (id);


--
-- Name: auth_user auth_user_username_key; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.auth_user
    ADD CONSTRAINT auth_user_username_key UNIQUE (username);


--
-- Name: channel channel_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.channel
    ADD CONSTRAINT channel_pkey PRIMARY KEY (channel_id);


--
-- Name: channel channel_station_id_param_code_key; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.channel
    ADD CONSTRAINT channel_station_id_param_code_key UNIQUE (station_id, param_code);


--
-- Name: client client_client_code_key; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.client
    ADD CONSTRAINT client_client_code_key UNIQUE (client_code);


--
-- Name: client client_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.client
    ADD CONSTRAINT client_pkey PRIMARY KEY (client_id);


--
-- Name: django_migrations django_migrations_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.django_migrations
    ADD CONSTRAINT django_migrations_pkey PRIMARY KEY (id);


--
-- Name: django_session django_session_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.django_session
    ADD CONSTRAINT django_session_pkey PRIMARY KEY (session_key);


--
-- Name: portal_user_client portal_user_client_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.portal_user_client
    ADD CONSTRAINT portal_user_client_pkey PRIMARY KEY (user_id, client_id);


--
-- Name: rating rating_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.rating
    ADD CONSTRAINT rating_pkey PRIMARY KEY (rating_id);


--
-- Name: raw_payload raw_payload_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.raw_payload
    ADD CONSTRAINT raw_payload_pkey PRIMARY KEY (payload_id);


--
-- Name: reading reading_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading
    ADD CONSTRAINT reading_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_default reading_default_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_default
    ADD CONSTRAINT reading_default_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2016 reading_y2016_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2016
    ADD CONSTRAINT reading_y2016_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2017 reading_y2017_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2017
    ADD CONSTRAINT reading_y2017_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2018 reading_y2018_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2018
    ADD CONSTRAINT reading_y2018_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2019 reading_y2019_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2019
    ADD CONSTRAINT reading_y2019_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2020 reading_y2020_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2020
    ADD CONSTRAINT reading_y2020_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2021 reading_y2021_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2021
    ADD CONSTRAINT reading_y2021_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2022 reading_y2022_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2022
    ADD CONSTRAINT reading_y2022_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2023 reading_y2023_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2023
    ADD CONSTRAINT reading_y2023_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2024 reading_y2024_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2024
    ADD CONSTRAINT reading_y2024_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2025 reading_y2025_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2025
    ADD CONSTRAINT reading_y2025_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: reading_y2026 reading_y2026_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.reading_y2026
    ADD CONSTRAINT reading_y2026_pkey PRIMARY KEY (channel_id, ts);


--
-- Name: station station_pkey; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.station
    ADD CONSTRAINT station_pkey PRIMARY KEY (station_id);


--
-- Name: station station_station_code_key; Type: CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.station
    ADD CONSTRAINT station_station_code_key UNIQUE (station_code);


--
-- Name: alarm_event_open_idx; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE INDEX alarm_event_open_idx ON public.alarm_event USING btree (rule_id) WHERE (cleared_at IS NULL);


--
-- Name: django_session_expire_idx; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE INDEX django_session_expire_idx ON public.django_session USING btree (expire_date);


--
-- Name: mv_daily_flow_uq; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE UNIQUE INDEX mv_daily_flow_uq ON public.mv_daily_flow USING btree (channel_id, flow_day);


--
-- Name: mv_latest_reading_uq; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE UNIQUE INDEX mv_latest_reading_uq ON public.mv_latest_reading USING btree (channel_id);


--
-- Name: rating_channel_idx; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE INDEX rating_channel_idx ON public.rating USING btree (channel_id, valid_from);


--
-- Name: raw_payload_received_idx; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE INDEX raw_payload_received_idx ON public.raw_payload USING btree (received_at);


--
-- Name: raw_payload_station_idx; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE INDEX raw_payload_station_idx ON public.raw_payload USING btree (station_id, received_at);


--
-- Name: station_client_idx; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE INDEX station_client_idx ON public.station USING btree (client_id);


--
-- Name: station_geom_gix; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE INDEX station_geom_gix ON public.station USING gist (geom);


--
-- Name: station_name_trgm; Type: INDEX; Schema: public; Owner: kcadmin
--

CREATE INDEX station_name_trgm ON public.station USING gin (name public.gin_trgm_ops);


--
-- Name: reading_default_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_default_pkey;


--
-- Name: reading_y2016_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2016_pkey;


--
-- Name: reading_y2017_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2017_pkey;


--
-- Name: reading_y2018_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2018_pkey;


--
-- Name: reading_y2019_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2019_pkey;


--
-- Name: reading_y2020_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2020_pkey;


--
-- Name: reading_y2021_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2021_pkey;


--
-- Name: reading_y2022_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2022_pkey;


--
-- Name: reading_y2023_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2023_pkey;


--
-- Name: reading_y2024_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2024_pkey;


--
-- Name: reading_y2025_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2025_pkey;


--
-- Name: reading_y2026_pkey; Type: INDEX ATTACH; Schema: public; Owner: kcadmin
--

ALTER INDEX public.reading_pkey ATTACH PARTITION public.reading_y2026_pkey;


--
-- Name: client client_touch; Type: TRIGGER; Schema: public; Owner: kcadmin
--

CREATE TRIGGER client_touch BEFORE UPDATE ON public.client FOR EACH ROW EXECUTE FUNCTION public.touch_updated_at();


--
-- Name: station station_touch; Type: TRIGGER; Schema: public; Owner: kcadmin
--

CREATE TRIGGER station_touch BEFORE UPDATE ON public.station FOR EACH ROW EXECUTE FUNCTION public.touch_updated_at();


--
-- Name: alarm_event alarm_event_rule_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.alarm_event
    ADD CONSTRAINT alarm_event_rule_id_fkey FOREIGN KEY (rule_id) REFERENCES public.alarm_rule(rule_id);


--
-- Name: alarm_rule alarm_rule_channel_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.alarm_rule
    ADD CONSTRAINT alarm_rule_channel_id_fkey FOREIGN KEY (channel_id) REFERENCES public.channel(channel_id);


--
-- Name: channel channel_station_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.channel
    ADD CONSTRAINT channel_station_id_fkey FOREIGN KEY (station_id) REFERENCES public.station(station_id);


--
-- Name: portal_user_client portal_user_client_client_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.portal_user_client
    ADD CONSTRAINT portal_user_client_client_id_fkey FOREIGN KEY (client_id) REFERENCES public.client(client_id);


--
-- Name: portal_user_client portal_user_client_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.portal_user_client
    ADD CONSTRAINT portal_user_client_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.auth_user(id);


--
-- Name: rating rating_channel_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.rating
    ADD CONSTRAINT rating_channel_id_fkey FOREIGN KEY (channel_id) REFERENCES public.channel(channel_id);


--
-- Name: station station_client_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: kcadmin
--

ALTER TABLE ONLY public.station
    ADD CONSTRAINT station_client_id_fkey FOREIGN KEY (client_id) REFERENCES public.client(client_id);


--
-- Name: TABLE alarm_event; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.alarm_event TO portal_rw;
GRANT SELECT ON TABLE public.alarm_event TO portal_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.alarm_event TO ingest_rw;


--
-- Name: SEQUENCE alarm_event_event_id_seq; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT USAGE ON SEQUENCE public.alarm_event_event_id_seq TO portal_rw;
GRANT USAGE ON SEQUENCE public.alarm_event_event_id_seq TO ingest_rw;


--
-- Name: TABLE alarm_rule; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.alarm_rule TO portal_rw;
GRANT SELECT ON TABLE public.alarm_rule TO portal_ro;
GRANT SELECT ON TABLE public.alarm_rule TO ingest_rw;


--
-- Name: SEQUENCE alarm_rule_rule_id_seq; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT USAGE ON SEQUENCE public.alarm_rule_rule_id_seq TO portal_rw;
GRANT USAGE ON SEQUENCE public.alarm_rule_rule_id_seq TO ingest_rw;


--
-- Name: TABLE auth_user; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.auth_user TO portal_rw;


--
-- Name: SEQUENCE auth_user_id_seq; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT USAGE ON SEQUENCE public.auth_user_id_seq TO portal_rw;
GRANT USAGE ON SEQUENCE public.auth_user_id_seq TO ingest_rw;


--
-- Name: TABLE channel; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.channel TO portal_rw;
GRANT SELECT ON TABLE public.channel TO portal_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.channel TO ingest_rw;


--
-- Name: SEQUENCE channel_channel_id_seq; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT USAGE ON SEQUENCE public.channel_channel_id_seq TO portal_rw;
GRANT USAGE ON SEQUENCE public.channel_channel_id_seq TO ingest_rw;


--
-- Name: TABLE client; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.client TO portal_rw;
GRANT SELECT ON TABLE public.client TO portal_ro;
GRANT SELECT ON TABLE public.client TO ingest_rw;


--
-- Name: SEQUENCE client_client_id_seq; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT USAGE ON SEQUENCE public.client_client_id_seq TO portal_rw;
GRANT USAGE ON SEQUENCE public.client_client_id_seq TO ingest_rw;


--
-- Name: TABLE django_migrations; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.django_migrations TO portal_rw;


--
-- Name: SEQUENCE django_migrations_id_seq; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT USAGE ON SEQUENCE public.django_migrations_id_seq TO portal_rw;
GRANT USAGE ON SEQUENCE public.django_migrations_id_seq TO ingest_rw;


--
-- Name: TABLE django_session; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.django_session TO portal_rw;


--
-- Name: TABLE rating; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.rating TO portal_rw;
GRANT SELECT ON TABLE public.rating TO portal_ro;
GRANT SELECT ON TABLE public.rating TO ingest_rw;


--
-- Name: TABLE reading; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading TO portal_rw;
GRANT SELECT ON TABLE public.reading TO portal_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.reading TO ingest_rw;


--
-- Name: TABLE mv_daily_flow; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.mv_daily_flow TO portal_rw;
GRANT SELECT ON TABLE public.mv_daily_flow TO portal_ro;


--
-- Name: TABLE mv_latest_reading; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.mv_latest_reading TO portal_rw;
GRANT SELECT ON TABLE public.mv_latest_reading TO portal_ro;


--
-- Name: TABLE old_wonderware_import; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.old_wonderware_import TO portal_rw;
GRANT SELECT ON TABLE public.old_wonderware_import TO portal_ro;


--
-- Name: TABLE portal_user_client; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.portal_user_client TO portal_rw;
GRANT SELECT ON TABLE public.portal_user_client TO portal_ro;


--
-- Name: SEQUENCE rating_rating_id_seq; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT USAGE ON SEQUENCE public.rating_rating_id_seq TO portal_rw;
GRANT USAGE ON SEQUENCE public.rating_rating_id_seq TO ingest_rw;


--
-- Name: TABLE raw_payload; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.raw_payload TO portal_rw;
GRANT SELECT ON TABLE public.raw_payload TO portal_ro;
GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.raw_payload TO ingest_rw;


--
-- Name: SEQUENCE raw_payload_payload_id_seq; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT USAGE ON SEQUENCE public.raw_payload_payload_id_seq TO portal_rw;
GRANT USAGE ON SEQUENCE public.raw_payload_payload_id_seq TO ingest_rw;


--
-- Name: TABLE reading_default; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_default TO portal_rw;
GRANT SELECT ON TABLE public.reading_default TO portal_ro;


--
-- Name: TABLE reading_y2016; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2016 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2016 TO portal_ro;


--
-- Name: TABLE reading_y2017; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2017 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2017 TO portal_ro;


--
-- Name: TABLE reading_y2018; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2018 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2018 TO portal_ro;


--
-- Name: TABLE reading_y2019; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2019 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2019 TO portal_ro;


--
-- Name: TABLE reading_y2020; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2020 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2020 TO portal_ro;


--
-- Name: TABLE reading_y2021; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2021 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2021 TO portal_ro;


--
-- Name: TABLE reading_y2022; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2022 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2022 TO portal_ro;


--
-- Name: TABLE reading_y2023; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2023 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2023 TO portal_ro;


--
-- Name: TABLE reading_y2024; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2024 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2024 TO portal_ro;


--
-- Name: TABLE reading_y2025; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2025 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2025 TO portal_ro;


--
-- Name: TABLE reading_y2026; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.reading_y2026 TO portal_rw;
GRANT SELECT ON TABLE public.reading_y2026 TO portal_ro;


--
-- Name: TABLE station; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.station TO portal_rw;
GRANT SELECT ON TABLE public.station TO portal_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.station TO ingest_rw;


--
-- Name: SEQUENCE station_station_id_seq; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT USAGE ON SEQUENCE public.station_station_id_seq TO portal_rw;
GRANT USAGE ON SEQUENCE public.station_station_id_seq TO ingest_rw;


--
-- Name: TABLE v_alarm_open; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.v_alarm_open TO portal_rw;
GRANT SELECT ON TABLE public.v_alarm_open TO portal_ro;


--
-- Name: TABLE v_station_channels; Type: ACL; Schema: public; Owner: kcadmin
--

GRANT SELECT,INSERT,DELETE,UPDATE ON TABLE public.v_station_channels TO portal_rw;
GRANT SELECT ON TABLE public.v_station_channels TO portal_ro;


--
-- PostgreSQL database dump complete
--

