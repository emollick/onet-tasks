--
-- PostgreSQL database dump
--


-- Dumped from database version 16.13 (Ubuntu 16.13-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.13 (Ubuntu 16.13-0ubuntu0.24.04.1)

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
-- Name: dw; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA dw;


ALTER SCHEMA dw OWNER TO dw_owner;

--
-- Name: SCHEMA dw; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA dw IS 'Conformed dimensions and facts.';


--
-- Name: etl; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA etl;


ALTER SCHEMA etl OWNER TO dw_owner;

--
-- Name: SCHEMA etl; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA etl IS 'Batch control: batch, step log, file registry, watermarks, parameters.';


--
-- Name: ext; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA ext;


ALTER SCHEMA ext OWNER TO dw_owner;

--
-- Name: SCHEMA ext; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA ext IS 'Landing area kept by other services. CRM tables are a logical replica (current state only); PJM and weather tables are written by the feed readers.';


--
-- Name: mart; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA mart;


ALTER SCHEMA mart OWNER TO dw_owner;

--
-- Name: SCHEMA mart; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA mart IS 'Aggregates, forecast, billing export, BI views.';


--
-- Name: stg; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA stg;


ALTER SCHEMA stg OWNER TO dw_owner;

--
-- Name: SCHEMA stg; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA stg IS 'Staging. Holds one batch at a time.';


--
-- Name: load_dim_account(date); Type: FUNCTION; Schema: dw; Owner: dw_owner
--

CREATE FUNCTION dw.load_dim_account(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 050. Close changed rows, open new ones. Returns rows opened.
DECLARE n bigint;
BEGIN
  UPDATE dw.dim_account d
     SET valid_to = p_batch_date - 1, is_current = false
    FROM stg.crm_account s
   WHERE d.account_no = s.account_no AND d.is_current AND d.row_hash <> s.row_hash;
  INSERT INTO dw.dim_account (account_no, customer_name, rate_class, product_code, contract_end, broker_code, status, row_hash, valid_from)
  SELECT s.account_no, s.customer_name, s.rate_class, s.product_code, s.contract_end, s.broker_code, s.status, s.row_hash, p_batch_date
    FROM stg.crm_account s
   WHERE NOT EXISTS (SELECT 1 FROM dw.dim_account d WHERE d.account_no = s.account_no AND d.is_current);
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION dw.load_dim_account(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_fact_interval(date); Type: FUNCTION; Schema: dw; Owner: dw_owner
--

CREATE FUNCTION dw.load_fact_interval(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 060
DECLARE n bigint; m bigint; h int;
BEGIN
  SELECT value::int INTO h FROM etl.param WHERE name = 'HOURS_EXPECTED';
  DELETE FROM dw.fact_interval_usage WHERE usage_date = p_batch_date;
  INSERT INTO dw.fact_interval_usage (usage_date, hour_no, account_key, account_no, meter_no, kwh, quality)
  SELECT r.usage_date, r.hour_no, coalesce(d.account_key, -1), r.account_no, r.meter_no, r.kwh, r.quality
    FROM stg.interval_raw r
    LEFT JOIN dw.dim_account d ON d.account_no = r.account_no AND r.usage_date BETWEEN d.valid_from AND d.valid_to
   WHERE r.usage_date = p_batch_date;
  GET DIAGNOSTICS n = ROW_COUNT;
  SELECT count(DISTINCT meter_no) INTO m FROM dw.fact_interval_usage WHERE usage_date = p_batch_date;
  IF n <> m * h THEN
    RAISE EXCEPTION 'usage gate: % rows for % meters, expected % per meter', n, m, h;
  END IF;
  RETURN n;
END $$;


ALTER FUNCTION dw.load_fact_interval(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_weather(date); Type: FUNCTION; Schema: dw; Owner: dw_owner
--

CREATE FUNCTION dw.load_weather(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 080. Observed hours for the batch date plus the 7 day outlook the reader has stored.
DECLARE n bigint;
BEGIN
  INSERT INTO dw.fact_weather SELECT * FROM ext.weather_obs WHERE obs_date BETWEEN p_batch_date AND p_batch_date + 7
  ON CONFLICT (station, obs_date, hour_no) DO UPDATE SET temp_f = excluded.temp_f, dewpoint_f = excluded.dewpoint_f;
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n = 0 THEN RAISE EXCEPTION 'no weather rows for % onward', p_batch_date; END IF;
  RETURN n;
END $$;


ALTER FUNCTION dw.load_weather(p_batch_date date) OWNER TO dw_owner;

--
-- Name: clear_running(date); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.clear_running(p_batch_date date) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
DECLARE n int;
BEGIN
  UPDATE etl.step_run SET status = 'FAILED', finished_at = clock_timestamp(), note = 'cleared by ' || session_user
   WHERE batch_date = p_batch_date AND status = 'RUNNING';
  GET DIAGNOSTICS n = ROW_COUNT;
  UPDATE etl.batch SET status = 'INCOMPLETE' WHERE batch_date = p_batch_date AND status = 'RUNNING';
  RETURN n;
END $$;


ALTER FUNCTION etl.clear_running(p_batch_date date) OWNER TO dw_owner;

--
-- Name: forget_files(date); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.forget_files(p_batch_date date) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
DECLARE n int;
BEGIN
  DELETE FROM etl.file_registry WHERE batch_date = p_batch_date;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION etl.forget_files(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_lmp(date, bigint); Type: PROCEDURE; Schema: etl; Owner: dw_owner
--

CREATE PROCEDURE etl.load_lmp(IN p_batch_date date, INOUT p_rows bigint DEFAULT 0)
    LANGUAGE plpgsql
    AS $$
-- step 070. Incremental on pub_ts.
DECLARE v_from timestamptz; v_to timestamptz;
BEGIN
  SELECT last_value INTO v_from FROM etl.watermark WHERE source = 'PJM_LMP' FOR UPDATE;
  SELECT coalesce(max(pub_ts), v_from) INTO v_to FROM ext.pjm_lmp_feed;
  UPDATE etl.watermark SET last_value = v_to, updated_at = now() WHERE source = 'PJM_LMP';
  INSERT INTO etl.watermark_history (source, batch_date, old_value, new_value) VALUES ('PJM_LMP', p_batch_date, v_from, v_to);
  COMMIT;  -- let go of the watermark row, the feed reader polls it
  INSERT INTO dw.fact_lmp (market, pnode, price_date, hour_no, lmp)
  SELECT market, pnode, price_date, hour_no, lmp FROM ext.pjm_lmp_feed WHERE pub_ts > v_from AND pub_ts <= v_to
  ON CONFLICT (market, pnode, price_date, hour_no) DO UPDATE SET lmp = excluded.lmp;
  GET DIAGNOSTICS p_rows = ROW_COUNT;
END $$;


ALTER PROCEDURE etl.load_lmp(IN p_batch_date date, INOUT p_rows bigint) OWNER TO dw_owner;

--
-- Name: mark_step(date, text, text, text); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.mark_step(p_batch_date date, p_step text, p_status text, p_note text) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
-- Changes the latest log row for the step, or adds one if the step has never run for that date.
DECLARE v_id bigint;
BEGIN
  SELECT max(run_id) INTO v_id FROM etl.step_run WHERE batch_date = p_batch_date AND step_code = p_step;
  IF v_id IS NULL THEN
    INSERT INTO etl.step_run (batch_date, step_code, status, finished_at, run_by, note)
    VALUES (p_batch_date, p_step, p_status, clock_timestamp(), session_user, p_note);
  ELSE
    UPDATE etl.step_run SET status = p_status, finished_at = clock_timestamp(),
           note = 'marked ' || p_status || ' by ' || session_user || ': ' || p_note WHERE run_id = v_id;
  END IF;
  RETURN p_step || ' ' || p_status;
END $$;


ALTER FUNCTION etl.mark_step(p_batch_date date, p_step text, p_status text, p_note text) OWNER TO dw_owner;

--
-- Name: set_param(text, text); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.set_param(p_name text, p_value text) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
BEGIN
  UPDATE etl.param SET value = p_value, updated_by = session_user, updated_at = now() WHERE name = p_name;
  IF NOT FOUND THEN RAISE EXCEPTION 'no parameter %', p_name; END IF;
  RETURN p_name || '=' || p_value;
END $$;


ALTER FUNCTION etl.set_param(p_name text, p_value text) OWNER TO dw_owner;

--
-- Name: set_watermark(text, timestamp with time zone); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.set_watermark(p_source text, p_value timestamp with time zone) RETURNS timestamp with time zone
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
DECLARE v_old timestamptz;
BEGIN
  SELECT last_value INTO STRICT v_old FROM etl.watermark WHERE source = p_source FOR UPDATE;
  UPDATE etl.watermark SET last_value = p_value, updated_at = now() WHERE source = p_source;
  INSERT INTO etl.watermark_history (source, old_value, new_value) VALUES (p_source, v_old, p_value);
  RETURN p_value;
END $$;


ALTER FUNCTION etl.set_watermark(p_source text, p_value timestamp with time zone) OWNER TO dw_owner;

--
-- Name: build_billing_export(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.build_billing_export(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 140. One Ledgerline file per run, everything not yet exported.
DECLARE n bigint; c bigint;
BEGIN
  IF (SELECT value FROM etl.param WHERE name = 'BILLING_HOLD') = 'Y' THEN
    RAISE EXCEPTION 'billing export on hold (etl.param BILLING_HOLD)';
  END IF;
  c := nextval('mart.billing_control_seq');
  INSERT INTO mart.billing_export_hdr (control_no, batch_date, detail_rows, total_kwh) VALUES (c, p_batch_date, 0, 0);
  INSERT INTO mart.billing_export_dtl (control_no, account_no, usage_date, kwh)
  SELECT c, account_no, usage_date, kwh FROM mart.agg_daily WHERE exported_control_no IS NULL AND account_key <> -1;
  GET DIAGNOSTICS n = ROW_COUNT;
  UPDATE mart.agg_daily SET exported_control_no = c WHERE exported_control_no IS NULL AND account_key <> -1;
  UPDATE mart.billing_export_hdr h
     SET detail_rows = n, total_kwh = (SELECT coalesce(sum(kwh), 0) FROM mart.billing_export_dtl WHERE control_no = c)
   WHERE h.control_no = c;
  RETURN n;
END $$;


ALTER FUNCTION mart.build_billing_export(p_batch_date date) OWNER TO dw_owner;

--
-- Name: build_forecast(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.build_forecast(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 120. Day-ahead load for batch date + 2 (the day the supply desk bids this morning).
-- Same weekday, last 4 weeks, scaled by the latest day against its own 4 week average and by heating/cooling degrees.
DECLARE n bigint; v_target date := p_batch_date + 2; v_scale numeric; v_dd numeric;
BEGIN
  SELECT coalesce(sum(kwh) FILTER (WHERE usage_date = p_batch_date), 0)
         / nullif(avg(kwh_day) FILTER (WHERE TRUE), 0) INTO v_scale
    FROM (SELECT usage_date, sum(kwh) AS kwh, sum(kwh) AS kwh_day FROM mart.agg_daily
           WHERE usage_date IN (p_batch_date, p_batch_date - 7, p_batch_date - 14, p_batch_date - 21) GROUP BY 1) x;
  SELECT 1 + 0.004 * coalesce(avg(abs(temp_f - 65)), 0) / 10 INTO v_dd FROM dw.fact_weather WHERE obs_date = v_target;
  DELETE FROM mart.load_forecast WHERE target_date = v_target;
  INSERT INTO mart.load_forecast (target_date, hour_no, mwh)
  SELECT v_target, hour_no, round(sum(kwh) / 1000 / count(DISTINCT usage_date) * coalesce(v_scale, 1) * v_dd, 4)
    FROM dw.fact_interval_usage
   WHERE usage_date IN (v_target - 7, v_target - 14, v_target - 21, v_target - 28) AND hour_no <= 24 GROUP BY hour_no;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.build_forecast(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_exposure(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.load_exposure(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 090
DECLARE n bigint;
BEGIN
  DELETE FROM mart.exposure_daily WHERE usage_date = p_batch_date;
  INSERT INTO mart.exposure_daily (usage_date, rate_class, kwh, rt_cost)
  SELECT f.usage_date, coalesce(d.rate_class, 'UNKNOWN'), sum(f.kwh), sum(f.kwh / 1000 * l.lmp)
    FROM dw.fact_interval_usage f
    JOIN dw.fact_lmp l ON l.price_date = f.usage_date AND l.hour_no = f.hour_no AND l.market = 'RT' AND l.pnode = 'COMED'
    LEFT JOIN dw.dim_account d ON d.account_key = f.account_key
   WHERE f.usage_date = p_batch_date GROUP BY 1, 2;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.load_exposure(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_mtd(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.load_mtd(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 110. Upsert into the month to date table. New month starts clean.
DECLARE n bigint; v_month date := date_trunc('month', p_batch_date)::date;
BEGIN
  IF extract(day FROM p_batch_date) = 1 THEN
    DELETE FROM mart.account_mtd WHERE month_start = v_month;
  END IF;
  INSERT INTO mart.account_mtd AS m (month_start, account_no, mtd_kwh)
  SELECT v_month, account_no, kwh FROM mart.agg_daily WHERE usage_date = p_batch_date
  ON CONFLICT (month_start, account_no) DO UPDATE SET mtd_kwh = m.mtd_kwh + excluded.mtd_kwh;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.load_mtd(p_batch_date date) OWNER TO dw_owner;

--
-- Name: mark_exported(date, bigint); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.mark_exported(p_usage_date date, p_control_no bigint) RETURNS bigint
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
-- Stamp agg_daily rows that are already in a sent file so step 140 leaves them alone.
DECLARE n bigint;
BEGIN
  UPDATE mart.agg_daily a SET exported_control_no = p_control_no
    FROM mart.billing_export_dtl x
   WHERE x.control_no = p_control_no AND x.account_no = a.account_no AND x.usage_date = a.usage_date
     AND a.usage_date = p_usage_date AND a.exported_control_no IS NULL;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.mark_exported(p_usage_date date, p_control_no bigint) OWNER TO dw_owner;

--
-- Name: rebuild_mtd(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.rebuild_mtd(p_month date) RETURNS bigint
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
DECLARE n bigint; v_month date := date_trunc('month', p_month)::date;
BEGIN
  DELETE FROM mart.account_mtd WHERE month_start = v_month;
  INSERT INTO mart.account_mtd (month_start, account_no, mtd_kwh)
  SELECT v_month, account_no, sum(kwh) FROM mart.agg_daily
   WHERE usage_date >= v_month AND usage_date < v_month + interval '1 month' GROUP BY account_no;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.rebuild_mtd(p_month date) OWNER TO dw_owner;

--
-- Name: snap_crm(); Type: FUNCTION; Schema: stg; Owner: dw_owner
--

CREATE FUNCTION stg.snap_crm() RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 040. Full copy of the CRM replica as it stands now.
DECLARE n bigint;
BEGIN
  TRUNCATE stg.crm_account;
  INSERT INTO stg.crm_account
  SELECT account_no, customer_name, rate_class, product_code, contract_end, broker_code, status,
         md5(concat_ws('|', customer_name, rate_class, product_code, contract_end, broker_code, status))
  FROM ext.crm_account;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION stg.snap_crm() OWNER TO dw_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: dim_account; Type: TABLE; Schema: dw; Owner: dw_owner
--

CREATE TABLE dw.dim_account (
    account_key bigint NOT NULL,
    account_no text NOT NULL,
    customer_name text,
    rate_class text,
    product_code text,
    contract_end date,
    broker_code text,
    status text,
    row_hash text,
    valid_from date NOT NULL,
    valid_to date DEFAULT '9999-12-31'::date NOT NULL,
    is_current boolean DEFAULT true NOT NULL
);


ALTER TABLE dw.dim_account OWNER TO dw_owner;

--
-- Name: TABLE dim_account; Type: COMMENT; Schema: dw; Owner: dw_owner
--

COMMENT ON TABLE dw.dim_account IS 'Type 2. account_key -1 is the unknown member.';


--
-- Name: dim_account_account_key_seq; Type: SEQUENCE; Schema: dw; Owner: dw_owner
--

ALTER TABLE dw.dim_account ALTER COLUMN account_key ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME dw.dim_account_account_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: fact_interval_usage; Type: TABLE; Schema: dw; Owner: dw_owner
--

CREATE TABLE dw.fact_interval_usage (
    usage_date date NOT NULL,
    hour_no smallint NOT NULL,
    account_key bigint NOT NULL,
    account_no text NOT NULL,
    meter_no text NOT NULL,
    kwh numeric(12,3) NOT NULL,
    quality text,
    CONSTRAINT fact_interval_usage_hour_no_check CHECK (((hour_no >= 1) AND (hour_no <= 25)))
);


ALTER TABLE dw.fact_interval_usage OWNER TO dw_owner;

--
-- Name: fact_lmp; Type: TABLE; Schema: dw; Owner: dw_owner
--

CREATE TABLE dw.fact_lmp (
    market text NOT NULL,
    pnode text NOT NULL,
    price_date date NOT NULL,
    hour_no smallint NOT NULL,
    lmp numeric(10,4) NOT NULL
);


ALTER TABLE dw.fact_lmp OWNER TO dw_owner;

--
-- Name: fact_weather; Type: TABLE; Schema: dw; Owner: dw_owner
--

CREATE TABLE dw.fact_weather (
    station text NOT NULL,
    obs_date date NOT NULL,
    hour_no smallint NOT NULL,
    temp_f numeric(5,1),
    dewpoint_f numeric(5,1)
);


ALTER TABLE dw.fact_weather OWNER TO dw_owner;

--
-- Name: batch; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.batch (
    batch_date date NOT NULL,
    status text DEFAULT 'RUNNING'::text NOT NULL,
    opened_at timestamp with time zone DEFAULT now() NOT NULL,
    closed_at timestamp with time zone,
    CONSTRAINT batch_status_check CHECK ((status = ANY (ARRAY['RUNNING'::text, 'INCOMPLETE'::text, 'COMPLETE'::text])))
);


ALTER TABLE etl.batch OWNER TO dw_owner;

--
-- Name: COLUMN batch.batch_date; Type: COMMENT; Schema: etl; Owner: dw_owner
--

COMMENT ON COLUMN etl.batch.batch_date IS 'Usage date. The run that starts at 00:30 on the 15th has batch_date = the 14th.';


--
-- Name: file_registry; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.file_registry (
    file_name text NOT NULL,
    batch_date date NOT NULL,
    row_count integer NOT NULL,
    loaded_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE etl.file_registry OWNER TO dw_owner;

--
-- Name: param; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.param (
    name text NOT NULL,
    value text NOT NULL,
    description text,
    updated_by text DEFAULT SESSION_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE etl.param OWNER TO dw_owner;

--
-- Name: step_config; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.step_config (
    step_code text NOT NULL,
    step_name text NOT NULL,
    seq integer NOT NULL,
    depends_on text DEFAULT ''::text NOT NULL,
    on_fail text NOT NULL,
    max_retries integer DEFAULT 0 NOT NULL,
    timeout_min integer NOT NULL,
    enabled boolean DEFAULT true NOT NULL,
    CONSTRAINT step_config_on_fail_check CHECK ((on_fail = ANY (ARRAY['STOP'::text, 'CONTINUE'::text])))
);


ALTER TABLE etl.step_config OWNER TO dw_owner;

--
-- Name: COLUMN step_config.depends_on; Type: COMMENT; Schema: etl; Owner: dw_owner
--

COMMENT ON COLUMN etl.step_config.depends_on IS 'Space separated step codes. All must be SUCCESS or the step is logged SKIPPED.';


--
-- Name: step_run; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.step_run (
    run_id bigint NOT NULL,
    batch_date date NOT NULL,
    step_code text NOT NULL,
    attempt integer DEFAULT 1 NOT NULL,
    status text NOT NULL,
    started_at timestamp with time zone DEFAULT clock_timestamp() NOT NULL,
    finished_at timestamp with time zone,
    exit_code integer,
    rows_affected bigint,
    forced boolean DEFAULT false NOT NULL,
    run_by text DEFAULT 'cron'::text NOT NULL,
    note text,
    CONSTRAINT step_run_status_check CHECK ((status = ANY (ARRAY['RUNNING'::text, 'SUCCESS'::text, 'FAILED'::text, 'SKIPPED'::text])))
);


ALTER TABLE etl.step_run OWNER TO dw_owner;

--
-- Name: step_run_run_id_seq; Type: SEQUENCE; Schema: etl; Owner: dw_owner
--

ALTER TABLE etl.step_run ALTER COLUMN run_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME etl.step_run_run_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: v_step_status; Type: VIEW; Schema: etl; Owner: dw_owner
--

CREATE VIEW etl.v_step_status AS
 SELECT DISTINCT ON (batch_date, step_code) batch_date,
    step_code,
    attempt,
    status,
    started_at,
    finished_at,
    exit_code,
    rows_affected,
    forced,
    run_by,
    note
   FROM etl.step_run
  ORDER BY batch_date, step_code, run_id DESC;


ALTER VIEW etl.v_step_status OWNER TO dw_owner;

--
-- Name: VIEW v_step_status; Type: COMMENT; Schema: etl; Owner: dw_owner
--

COMMENT ON VIEW etl.v_step_status IS 'Latest log row per step. nightly.sh decides what to run from this.';


--
-- Name: watermark; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.watermark (
    source text NOT NULL,
    last_value timestamp with time zone NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE etl.watermark OWNER TO dw_owner;

--
-- Name: watermark_history; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.watermark_history (
    hist_id bigint NOT NULL,
    source text NOT NULL,
    batch_date date,
    old_value timestamp with time zone,
    new_value timestamp with time zone NOT NULL,
    changed_by text DEFAULT SESSION_USER NOT NULL,
    changed_at timestamp with time zone DEFAULT clock_timestamp() NOT NULL
);


ALTER TABLE etl.watermark_history OWNER TO dw_owner;

--
-- Name: watermark_history_hist_id_seq; Type: SEQUENCE; Schema: etl; Owner: dw_owner
--

ALTER TABLE etl.watermark_history ALTER COLUMN hist_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME etl.watermark_history_hist_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: crm_account; Type: TABLE; Schema: ext; Owner: dw_owner
--

CREATE TABLE ext.crm_account (
    account_no text NOT NULL,
    customer_name text NOT NULL,
    rate_class text NOT NULL,
    product_code text NOT NULL,
    contract_end date,
    broker_code text,
    status text NOT NULL
);


ALTER TABLE ext.crm_account OWNER TO dw_owner;

--
-- Name: pjm_lmp_feed; Type: TABLE; Schema: ext; Owner: dw_owner
--

CREATE TABLE ext.pjm_lmp_feed (
    pub_ts timestamp with time zone NOT NULL,
    market text NOT NULL,
    pnode text NOT NULL,
    price_date date NOT NULL,
    hour_no smallint NOT NULL,
    lmp numeric(10,4) NOT NULL
);


ALTER TABLE ext.pjm_lmp_feed OWNER TO dw_owner;

--
-- Name: weather_obs; Type: TABLE; Schema: ext; Owner: dw_owner
--

CREATE TABLE ext.weather_obs (
    station text NOT NULL,
    obs_date date NOT NULL,
    hour_no smallint NOT NULL,
    temp_f numeric(5,1),
    dewpoint_f numeric(5,1)
);


ALTER TABLE ext.weather_obs OWNER TO dw_owner;

--
-- Name: account_mtd; Type: TABLE; Schema: mart; Owner: dw_owner
--

CREATE TABLE mart.account_mtd (
    month_start date NOT NULL,
    account_no text NOT NULL,
    mtd_kwh numeric(16,3) NOT NULL
);


ALTER TABLE mart.account_mtd OWNER TO dw_owner;

--
-- Name: agg_daily; Type: TABLE; Schema: mart; Owner: dw_owner
--

CREATE TABLE mart.agg_daily (
    usage_date date NOT NULL,
    account_key bigint NOT NULL,
    account_no text NOT NULL,
    kwh numeric(14,3) NOT NULL,
    peak_kwh numeric(12,3) NOT NULL,
    exported_control_no bigint
);


ALTER TABLE mart.agg_daily OWNER TO dw_owner;

--
-- Name: COLUMN agg_daily.exported_control_no; Type: COMMENT; Schema: mart; Owner: dw_owner
--

COMMENT ON COLUMN mart.agg_daily.exported_control_no IS 'Set by step 140 when the row goes into a Ledgerline file.';


--
-- Name: billing_control_seq; Type: SEQUENCE; Schema: mart; Owner: dw_owner
--

CREATE SEQUENCE mart.billing_control_seq
    START WITH 100001
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE mart.billing_control_seq OWNER TO dw_owner;

--
-- Name: billing_export_dtl; Type: TABLE; Schema: mart; Owner: dw_owner
--

CREATE TABLE mart.billing_export_dtl (
    control_no bigint NOT NULL,
    account_no text NOT NULL,
    usage_date date NOT NULL,
    kwh numeric(14,3) NOT NULL
);


ALTER TABLE mart.billing_export_dtl OWNER TO dw_owner;

--
-- Name: billing_export_hdr; Type: TABLE; Schema: mart; Owner: dw_owner
--

CREATE TABLE mart.billing_export_hdr (
    control_no bigint NOT NULL,
    batch_date date NOT NULL,
    detail_rows integer NOT NULL,
    total_kwh numeric(18,3) NOT NULL,
    built_at timestamp with time zone DEFAULT now() NOT NULL,
    sent_at timestamp with time zone
);


ALTER TABLE mart.billing_export_hdr OWNER TO dw_owner;

--
-- Name: exposure_daily; Type: TABLE; Schema: mart; Owner: dw_owner
--

CREATE TABLE mart.exposure_daily (
    usage_date date NOT NULL,
    rate_class text NOT NULL,
    kwh numeric(16,3) NOT NULL,
    rt_cost numeric(16,2) NOT NULL
);


ALTER TABLE mart.exposure_daily OWNER TO dw_owner;

--
-- Name: load_forecast; Type: TABLE; Schema: mart; Owner: dw_owner
--

CREATE TABLE mart.load_forecast (
    target_date date NOT NULL,
    hour_no smallint NOT NULL,
    mwh numeric(12,4) NOT NULL,
    built_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE mart.load_forecast OWNER TO dw_owner;

--
-- Name: mv_exposure; Type: MATERIALIZED VIEW; Schema: mart; Owner: dw_batch
--

CREATE MATERIALIZED VIEW mart.mv_exposure AS
 SELECT usage_date,
    rate_class,
    kwh,
    rt_cost,
        CASE
            WHEN (kwh <> (0)::numeric) THEN round(((rt_cost / kwh) * (1000)::numeric), 2)
            ELSE NULL::numeric
        END AS usd_per_mwh
   FROM mart.exposure_daily
  WITH NO DATA;


ALTER MATERIALIZED VIEW mart.mv_exposure OWNER TO dw_batch;

--
-- Name: mv_mtd_dashboard; Type: MATERIALIZED VIEW; Schema: mart; Owner: dw_batch
--

CREATE MATERIALIZED VIEW mart.mv_mtd_dashboard AS
 SELECT m.month_start,
    d.rate_class,
    count(*) AS accounts,
    sum(m.mtd_kwh) AS mtd_kwh
   FROM (mart.account_mtd m
     LEFT JOIN dw.dim_account d ON (((d.account_no = m.account_no) AND d.is_current)))
  GROUP BY m.month_start, d.rate_class
  WITH NO DATA;


ALTER MATERIALIZED VIEW mart.mv_mtd_dashboard OWNER TO dw_batch;

--
-- Name: crm_account; Type: TABLE; Schema: stg; Owner: dw_owner
--

CREATE TABLE stg.crm_account (
    account_no text,
    customer_name text,
    rate_class text,
    product_code text,
    contract_end date,
    broker_code text,
    status text,
    row_hash text
);


ALTER TABLE stg.crm_account OWNER TO dw_owner;

--
-- Name: interval_raw; Type: TABLE; Schema: stg; Owner: dw_owner
--

CREATE TABLE stg.interval_raw (
    account_no text,
    meter_no text,
    usage_date date,
    hour_no smallint,
    kwh numeric(12,3),
    quality text
);


ALTER TABLE stg.interval_raw OWNER TO dw_owner;

--
-- Name: dim_account dim_account_pkey; Type: CONSTRAINT; Schema: dw; Owner: dw_owner
--

ALTER TABLE ONLY dw.dim_account
    ADD CONSTRAINT dim_account_pkey PRIMARY KEY (account_key);


--
-- Name: fact_interval_usage fact_interval_usage_pkey; Type: CONSTRAINT; Schema: dw; Owner: dw_owner
--

ALTER TABLE ONLY dw.fact_interval_usage
    ADD CONSTRAINT fact_interval_usage_pkey PRIMARY KEY (usage_date, meter_no, hour_no);


--
-- Name: fact_lmp fact_lmp_pkey; Type: CONSTRAINT; Schema: dw; Owner: dw_owner
--

ALTER TABLE ONLY dw.fact_lmp
    ADD CONSTRAINT fact_lmp_pkey PRIMARY KEY (market, pnode, price_date, hour_no);


--
-- Name: fact_weather fact_weather_pkey; Type: CONSTRAINT; Schema: dw; Owner: dw_owner
--

ALTER TABLE ONLY dw.fact_weather
    ADD CONSTRAINT fact_weather_pkey PRIMARY KEY (station, obs_date, hour_no);


--
-- Name: batch batch_pkey; Type: CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.batch
    ADD CONSTRAINT batch_pkey PRIMARY KEY (batch_date);


--
-- Name: file_registry file_registry_pkey; Type: CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.file_registry
    ADD CONSTRAINT file_registry_pkey PRIMARY KEY (file_name);


--
-- Name: param param_pkey; Type: CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.param
    ADD CONSTRAINT param_pkey PRIMARY KEY (name);


--
-- Name: step_config step_config_pkey; Type: CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.step_config
    ADD CONSTRAINT step_config_pkey PRIMARY KEY (step_code);


--
-- Name: step_config step_config_seq_key; Type: CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.step_config
    ADD CONSTRAINT step_config_seq_key UNIQUE (seq);


--
-- Name: step_run step_run_pkey; Type: CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.step_run
    ADD CONSTRAINT step_run_pkey PRIMARY KEY (run_id);


--
-- Name: watermark_history watermark_history_pkey; Type: CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.watermark_history
    ADD CONSTRAINT watermark_history_pkey PRIMARY KEY (hist_id);


--
-- Name: watermark watermark_pkey; Type: CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.watermark
    ADD CONSTRAINT watermark_pkey PRIMARY KEY (source);


--
-- Name: crm_account crm_account_pkey; Type: CONSTRAINT; Schema: ext; Owner: dw_owner
--

ALTER TABLE ONLY ext.crm_account
    ADD CONSTRAINT crm_account_pkey PRIMARY KEY (account_no);


--
-- Name: pjm_lmp_feed pjm_lmp_feed_pkey; Type: CONSTRAINT; Schema: ext; Owner: dw_owner
--

ALTER TABLE ONLY ext.pjm_lmp_feed
    ADD CONSTRAINT pjm_lmp_feed_pkey PRIMARY KEY (market, pnode, price_date, hour_no);


--
-- Name: weather_obs weather_obs_pkey; Type: CONSTRAINT; Schema: ext; Owner: dw_owner
--

ALTER TABLE ONLY ext.weather_obs
    ADD CONSTRAINT weather_obs_pkey PRIMARY KEY (station, obs_date, hour_no);


--
-- Name: account_mtd account_mtd_pkey; Type: CONSTRAINT; Schema: mart; Owner: dw_owner
--

ALTER TABLE ONLY mart.account_mtd
    ADD CONSTRAINT account_mtd_pkey PRIMARY KEY (month_start, account_no);


--
-- Name: agg_daily agg_daily_pkey; Type: CONSTRAINT; Schema: mart; Owner: dw_owner
--

ALTER TABLE ONLY mart.agg_daily
    ADD CONSTRAINT agg_daily_pkey PRIMARY KEY (usage_date, account_no);


--
-- Name: billing_export_dtl billing_export_dtl_pkey; Type: CONSTRAINT; Schema: mart; Owner: dw_owner
--

ALTER TABLE ONLY mart.billing_export_dtl
    ADD CONSTRAINT billing_export_dtl_pkey PRIMARY KEY (control_no, account_no, usage_date);


--
-- Name: billing_export_hdr billing_export_hdr_pkey; Type: CONSTRAINT; Schema: mart; Owner: dw_owner
--

ALTER TABLE ONLY mart.billing_export_hdr
    ADD CONSTRAINT billing_export_hdr_pkey PRIMARY KEY (control_no);


--
-- Name: exposure_daily exposure_daily_pkey; Type: CONSTRAINT; Schema: mart; Owner: dw_owner
--

ALTER TABLE ONLY mart.exposure_daily
    ADD CONSTRAINT exposure_daily_pkey PRIMARY KEY (usage_date, rate_class);


--
-- Name: load_forecast load_forecast_pkey; Type: CONSTRAINT; Schema: mart; Owner: dw_owner
--

ALTER TABLE ONLY mart.load_forecast
    ADD CONSTRAINT load_forecast_pkey PRIMARY KEY (target_date, hour_no);


--
-- Name: dim_account_no_ix; Type: INDEX; Schema: dw; Owner: dw_owner
--

CREATE INDEX dim_account_no_ix ON dw.dim_account USING btree (account_no, valid_from);


--
-- Name: step_run_batch_ix; Type: INDEX; Schema: etl; Owner: dw_owner
--

CREATE INDEX step_run_batch_ix ON etl.step_run USING btree (batch_date, step_code, run_id);


--
-- Name: billing_export_dtl_date_ix; Type: INDEX; Schema: mart; Owner: dw_owner
--

CREATE INDEX billing_export_dtl_date_ix ON mart.billing_export_dtl USING btree (usage_date);


--
-- Name: file_registry file_registry_batch_date_fkey; Type: FK CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.file_registry
    ADD CONSTRAINT file_registry_batch_date_fkey FOREIGN KEY (batch_date) REFERENCES etl.batch(batch_date) ON DELETE CASCADE;


--
-- Name: step_run step_run_batch_date_fkey; Type: FK CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.step_run
    ADD CONSTRAINT step_run_batch_date_fkey FOREIGN KEY (batch_date) REFERENCES etl.batch(batch_date) ON DELETE CASCADE;


--
-- Name: step_run step_run_step_code_fkey; Type: FK CONSTRAINT; Schema: etl; Owner: dw_owner
--

ALTER TABLE ONLY etl.step_run
    ADD CONSTRAINT step_run_step_code_fkey FOREIGN KEY (step_code) REFERENCES etl.step_config(step_code);


--
-- Name: billing_export_dtl billing_export_dtl_control_no_fkey; Type: FK CONSTRAINT; Schema: mart; Owner: dw_owner
--

ALTER TABLE ONLY mart.billing_export_dtl
    ADD CONSTRAINT billing_export_dtl_control_no_fkey FOREIGN KEY (control_no) REFERENCES mart.billing_export_hdr(control_no);


--
-- Name: SCHEMA dw; Type: ACL; Schema: -; Owner: dw_owner
--

GRANT USAGE ON SCHEMA dw TO dw_batch;
GRANT USAGE ON SCHEMA dw TO dw_oncall;
GRANT USAGE ON SCHEMA dw TO bi_reader;


--
-- Name: SCHEMA etl; Type: ACL; Schema: -; Owner: dw_owner
--

GRANT USAGE ON SCHEMA etl TO dw_batch;
GRANT USAGE ON SCHEMA etl TO dw_oncall;


--
-- Name: SCHEMA ext; Type: ACL; Schema: -; Owner: dw_owner
--

GRANT USAGE ON SCHEMA ext TO dw_batch;
GRANT USAGE ON SCHEMA ext TO dw_oncall;


--
-- Name: SCHEMA mart; Type: ACL; Schema: -; Owner: dw_owner
--

GRANT ALL ON SCHEMA mart TO dw_batch;
GRANT USAGE ON SCHEMA mart TO dw_oncall;
GRANT USAGE ON SCHEMA mart TO bi_reader;


--
-- Name: SCHEMA stg; Type: ACL; Schema: -; Owner: dw_owner
--

GRANT USAGE ON SCHEMA stg TO dw_batch;
GRANT USAGE ON SCHEMA stg TO dw_oncall;


--
-- Name: FUNCTION load_dim_account(p_batch_date date); Type: ACL; Schema: dw; Owner: dw_owner
--

REVOKE ALL ON FUNCTION dw.load_dim_account(p_batch_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION dw.load_dim_account(p_batch_date date) TO dw_batch;


--
-- Name: FUNCTION load_fact_interval(p_batch_date date); Type: ACL; Schema: dw; Owner: dw_owner
--

REVOKE ALL ON FUNCTION dw.load_fact_interval(p_batch_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION dw.load_fact_interval(p_batch_date date) TO dw_batch;


--
-- Name: FUNCTION load_weather(p_batch_date date); Type: ACL; Schema: dw; Owner: dw_owner
--

REVOKE ALL ON FUNCTION dw.load_weather(p_batch_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION dw.load_weather(p_batch_date date) TO dw_batch;


--
-- Name: FUNCTION clear_running(p_batch_date date); Type: ACL; Schema: etl; Owner: dw_owner
--

REVOKE ALL ON FUNCTION etl.clear_running(p_batch_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION etl.clear_running(p_batch_date date) TO dw_oncall;


--
-- Name: FUNCTION forget_files(p_batch_date date); Type: ACL; Schema: etl; Owner: dw_owner
--

REVOKE ALL ON FUNCTION etl.forget_files(p_batch_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION etl.forget_files(p_batch_date date) TO dw_oncall;


--
-- Name: PROCEDURE load_lmp(IN p_batch_date date, INOUT p_rows bigint); Type: ACL; Schema: etl; Owner: dw_owner
--

REVOKE ALL ON PROCEDURE etl.load_lmp(IN p_batch_date date, INOUT p_rows bigint) FROM PUBLIC;
GRANT ALL ON PROCEDURE etl.load_lmp(IN p_batch_date date, INOUT p_rows bigint) TO dw_batch;


--
-- Name: FUNCTION mark_step(p_batch_date date, p_step text, p_status text, p_note text); Type: ACL; Schema: etl; Owner: dw_owner
--

REVOKE ALL ON FUNCTION etl.mark_step(p_batch_date date, p_step text, p_status text, p_note text) FROM PUBLIC;
GRANT ALL ON FUNCTION etl.mark_step(p_batch_date date, p_step text, p_status text, p_note text) TO dw_oncall;


--
-- Name: FUNCTION set_param(p_name text, p_value text); Type: ACL; Schema: etl; Owner: dw_owner
--

REVOKE ALL ON FUNCTION etl.set_param(p_name text, p_value text) FROM PUBLIC;
GRANT ALL ON FUNCTION etl.set_param(p_name text, p_value text) TO dw_oncall;


--
-- Name: FUNCTION set_watermark(p_source text, p_value timestamp with time zone); Type: ACL; Schema: etl; Owner: dw_owner
--

REVOKE ALL ON FUNCTION etl.set_watermark(p_source text, p_value timestamp with time zone) FROM PUBLIC;
GRANT ALL ON FUNCTION etl.set_watermark(p_source text, p_value timestamp with time zone) TO dw_oncall;


--
-- Name: FUNCTION build_billing_export(p_batch_date date); Type: ACL; Schema: mart; Owner: dw_owner
--

REVOKE ALL ON FUNCTION mart.build_billing_export(p_batch_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION mart.build_billing_export(p_batch_date date) TO dw_batch;


--
-- Name: FUNCTION build_forecast(p_batch_date date); Type: ACL; Schema: mart; Owner: dw_owner
--

REVOKE ALL ON FUNCTION mart.build_forecast(p_batch_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION mart.build_forecast(p_batch_date date) TO dw_batch;


--
-- Name: FUNCTION load_exposure(p_batch_date date); Type: ACL; Schema: mart; Owner: dw_owner
--

REVOKE ALL ON FUNCTION mart.load_exposure(p_batch_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION mart.load_exposure(p_batch_date date) TO dw_batch;


--
-- Name: FUNCTION load_mtd(p_batch_date date); Type: ACL; Schema: mart; Owner: dw_owner
--

REVOKE ALL ON FUNCTION mart.load_mtd(p_batch_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION mart.load_mtd(p_batch_date date) TO dw_batch;


--
-- Name: FUNCTION mark_exported(p_usage_date date, p_control_no bigint); Type: ACL; Schema: mart; Owner: dw_owner
--

REVOKE ALL ON FUNCTION mart.mark_exported(p_usage_date date, p_control_no bigint) FROM PUBLIC;


--
-- Name: FUNCTION rebuild_mtd(p_month date); Type: ACL; Schema: mart; Owner: dw_owner
--

REVOKE ALL ON FUNCTION mart.rebuild_mtd(p_month date) FROM PUBLIC;


--
-- Name: FUNCTION snap_crm(); Type: ACL; Schema: stg; Owner: dw_owner
--

REVOKE ALL ON FUNCTION stg.snap_crm() FROM PUBLIC;
GRANT ALL ON FUNCTION stg.snap_crm() TO dw_batch;


--
-- Name: TABLE dim_account; Type: ACL; Schema: dw; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE dw.dim_account TO dw_batch;
GRANT SELECT ON TABLE dw.dim_account TO dw_oncall;
GRANT SELECT ON TABLE dw.dim_account TO bi_reader;


--
-- Name: SEQUENCE dim_account_account_key_seq; Type: ACL; Schema: dw; Owner: dw_owner
--

GRANT SELECT,USAGE ON SEQUENCE dw.dim_account_account_key_seq TO dw_batch;


--
-- Name: TABLE fact_interval_usage; Type: ACL; Schema: dw; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE dw.fact_interval_usage TO dw_batch;
GRANT SELECT ON TABLE dw.fact_interval_usage TO dw_oncall;
GRANT SELECT ON TABLE dw.fact_interval_usage TO bi_reader;


--
-- Name: TABLE fact_lmp; Type: ACL; Schema: dw; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE dw.fact_lmp TO dw_batch;
GRANT SELECT ON TABLE dw.fact_lmp TO dw_oncall;
GRANT SELECT ON TABLE dw.fact_lmp TO bi_reader;


--
-- Name: TABLE fact_weather; Type: ACL; Schema: dw; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE dw.fact_weather TO dw_batch;
GRANT SELECT ON TABLE dw.fact_weather TO dw_oncall;
GRANT SELECT ON TABLE dw.fact_weather TO bi_reader;


--
-- Name: TABLE batch; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE etl.batch TO dw_batch;
GRANT SELECT ON TABLE etl.batch TO dw_oncall;


--
-- Name: TABLE file_registry; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE etl.file_registry TO dw_batch;
GRANT SELECT ON TABLE etl.file_registry TO dw_oncall;


--
-- Name: TABLE param; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE etl.param TO dw_batch;
GRANT SELECT ON TABLE etl.param TO dw_oncall;


--
-- Name: TABLE step_config; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE etl.step_config TO dw_batch;
GRANT SELECT ON TABLE etl.step_config TO dw_oncall;


--
-- Name: TABLE step_run; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE etl.step_run TO dw_batch;
GRANT SELECT ON TABLE etl.step_run TO dw_oncall;


--
-- Name: SEQUENCE step_run_run_id_seq; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,USAGE ON SEQUENCE etl.step_run_run_id_seq TO dw_batch;


--
-- Name: TABLE v_step_status; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE etl.v_step_status TO dw_batch;
GRANT SELECT ON TABLE etl.v_step_status TO dw_oncall;


--
-- Name: TABLE watermark; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE etl.watermark TO dw_batch;
GRANT SELECT ON TABLE etl.watermark TO dw_oncall;


--
-- Name: TABLE watermark_history; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE etl.watermark_history TO dw_batch;
GRANT SELECT ON TABLE etl.watermark_history TO dw_oncall;


--
-- Name: SEQUENCE watermark_history_hist_id_seq; Type: ACL; Schema: etl; Owner: dw_owner
--

GRANT SELECT,USAGE ON SEQUENCE etl.watermark_history_hist_id_seq TO dw_batch;


--
-- Name: TABLE crm_account; Type: ACL; Schema: ext; Owner: dw_owner
--

GRANT SELECT ON TABLE ext.crm_account TO dw_batch;
GRANT SELECT ON TABLE ext.crm_account TO dw_oncall;


--
-- Name: TABLE pjm_lmp_feed; Type: ACL; Schema: ext; Owner: dw_owner
--

GRANT SELECT ON TABLE ext.pjm_lmp_feed TO dw_batch;
GRANT SELECT ON TABLE ext.pjm_lmp_feed TO dw_oncall;


--
-- Name: TABLE weather_obs; Type: ACL; Schema: ext; Owner: dw_owner
--

GRANT SELECT ON TABLE ext.weather_obs TO dw_batch;
GRANT SELECT ON TABLE ext.weather_obs TO dw_oncall;


--
-- Name: TABLE account_mtd; Type: ACL; Schema: mart; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE mart.account_mtd TO dw_batch;
GRANT SELECT ON TABLE mart.account_mtd TO dw_oncall;
GRANT SELECT ON TABLE mart.account_mtd TO bi_reader;


--
-- Name: TABLE agg_daily; Type: ACL; Schema: mart; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE mart.agg_daily TO dw_batch;
GRANT SELECT ON TABLE mart.agg_daily TO dw_oncall;
GRANT SELECT ON TABLE mart.agg_daily TO bi_reader;


--
-- Name: SEQUENCE billing_control_seq; Type: ACL; Schema: mart; Owner: dw_owner
--

GRANT SELECT,USAGE ON SEQUENCE mart.billing_control_seq TO dw_batch;


--
-- Name: TABLE billing_export_dtl; Type: ACL; Schema: mart; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE mart.billing_export_dtl TO dw_batch;
GRANT SELECT ON TABLE mart.billing_export_dtl TO dw_oncall;
GRANT SELECT ON TABLE mart.billing_export_dtl TO bi_reader;


--
-- Name: TABLE billing_export_hdr; Type: ACL; Schema: mart; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE mart.billing_export_hdr TO dw_batch;
GRANT SELECT ON TABLE mart.billing_export_hdr TO dw_oncall;
GRANT SELECT ON TABLE mart.billing_export_hdr TO bi_reader;


--
-- Name: TABLE exposure_daily; Type: ACL; Schema: mart; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE mart.exposure_daily TO dw_batch;
GRANT SELECT ON TABLE mart.exposure_daily TO dw_oncall;
GRANT SELECT ON TABLE mart.exposure_daily TO bi_reader;


--
-- Name: TABLE load_forecast; Type: ACL; Schema: mart; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE mart.load_forecast TO dw_batch;
GRANT SELECT ON TABLE mart.load_forecast TO dw_oncall;
GRANT SELECT ON TABLE mart.load_forecast TO bi_reader;


--
-- Name: TABLE mv_exposure; Type: ACL; Schema: mart; Owner: dw_batch
--

GRANT SELECT ON TABLE mart.mv_exposure TO dw_oncall;
GRANT SELECT ON TABLE mart.mv_exposure TO bi_reader;


--
-- Name: TABLE mv_mtd_dashboard; Type: ACL; Schema: mart; Owner: dw_batch
--

GRANT SELECT ON TABLE mart.mv_mtd_dashboard TO dw_oncall;
GRANT SELECT ON TABLE mart.mv_mtd_dashboard TO bi_reader;


--
-- Name: TABLE crm_account; Type: ACL; Schema: stg; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE stg.crm_account TO dw_batch;
GRANT SELECT ON TABLE stg.crm_account TO dw_oncall;


--
-- Name: TABLE interval_raw; Type: ACL; Schema: stg; Owner: dw_owner
--

GRANT SELECT,INSERT,DELETE,TRUNCATE,UPDATE ON TABLE stg.interval_raw TO dw_batch;
GRANT SELECT ON TABLE stg.interval_raw TO dw_oncall;


--
-- PostgreSQL database dump complete
--


