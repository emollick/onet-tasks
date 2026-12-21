--
-- PostgreSQL database dump
--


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
-- Name: mart; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA mart;


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: bridge_site_utility; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.bridge_site_utility (
    site_cd character varying(5) NOT NULL,
    utility_acct_key integer NOT NULL,
    alloc_pct numeric(5,4) NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: dim_date; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_date (
    date_key integer NOT NULL,
    cal_date date NOT NULL,
    day_of_week smallint NOT NULL,
    day_name character varying(9) NOT NULL,
    is_weekend boolean NOT NULL,
    is_holiday boolean NOT NULL,
    month_start date NOT NULL,
    month_name character varying(9) NOT NULL,
    cal_quarter character(6) NOT NULL,
    cal_year smallint NOT NULL,
    utility_season character(1) NOT NULL
);


--
-- Name: COLUMN dim_date.day_of_week; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_date.day_of_week IS 'ISO, 1 = Monday';


--
-- Name: COLUMN dim_date.utility_season; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_date.utility_season IS 'H = June-Sept, L = Oct-May. Same months for DWP and SCE';


--
-- Name: dim_driver; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_driver (
    driver_key integer NOT NULL,
    driver_ref character(16),
    driver_type_cd character(1) NOT NULL,
    home_site_cd character varying(5),
    home_zip3 character(3),
    signup_date date,
    is_marketing_ok boolean DEFAULT false NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN dim_driver.driver_ref; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_driver.driver_ref IS 'SHA-256 of app user id, first 16 chars';


--
-- Name: COLUMN dim_driver.home_site_cd; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_driver.home_site_cd IS 'Building the resident registered from. Residents only';


--
-- Name: dim_fault_code; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_fault_code (
    fault_key integer NOT NULL,
    fault_cd character varying(12) NOT NULL,
    fault_desc character varying(120) NOT NULL,
    severity_cd character(1) NOT NULL,
    counts_as_down boolean NOT NULL,
    is_excludable boolean NOT NULL
);


--
-- Name: dim_host; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_host (
    host_key integer NOT NULL,
    host_no character varying(8) NOT NULL,
    legal_name character varying(120) NOT NULL,
    dba_name character varying(120),
    host_type_cd character(2) NOT NULL,
    contact_name character varying(80),
    contact_email character varying(120),
    statement_delivery_cd character(1) NOT NULL,
    onboard_date date NOT NULL,
    is_active boolean NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: dim_host_agreement; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_host_agreement (
    agreement_key integer NOT NULL,
    agreement_no character varying(8) NOT NULL,
    host_key integer NOT NULL,
    site_cd character varying(5) NOT NULL,
    share_basis_cd character(1) NOT NULL,
    rev_share_pct numeric(5,4) NOT NULL,
    min_monthly_amt numeric(8,2) DEFAULT 0 NOT NULL,
    elec_reimb_rate numeric(6,4) DEFAULT 0 NOT NULL,
    start_date date NOT NULL,
    end_date date,
    prior_agreement_key integer,
    signed_doc_ref character varying(40) NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN dim_host_agreement.elec_reimb_rate; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_host_agreement.elec_reimb_rate IS '$/kWh paid back to host where charging runs off the house meter. 0 = we hold the utility account';


--
-- Name: COLUMN dim_host_agreement.prior_agreement_key; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_host_agreement.prior_agreement_key IS 'Agreement this one replaced at the same site';


--
-- Name: dim_port; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_port (
    port_key integer NOT NULL,
    port_id character varying(8) NOT NULL,
    site_cd character varying(5) NOT NULL,
    make_model character varying(60) NOT NULL,
    serial_no character varying(24) NOT NULL,
    level_cd character(2) NOT NULL,
    connector_cd character varying(8) NOT NULL,
    rated_kw numeric(5,1) NOT NULL,
    lcfs_fse_id character varying(12),
    commissioned_date date NOT NULL,
    retired_date date,
    port_status_cd character(1) NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN dim_port.rated_kw; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_port.rated_kw IS 'Nameplate max output';


--
-- Name: COLUMN dim_port.lcfs_fse_id; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_port.lcfs_fse_id IS 'ID from CARB when the port is registered for LCFS credits. Blank = not registered';


--
-- Name: dim_price_plan; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_price_plan (
    price_plan_key integer NOT NULL,
    plan_cd character varying(8) NOT NULL,
    plan_name character varying(60) NOT NULL,
    price_per_kwh numeric(6,4) NOT NULL,
    session_fee_amt numeric(6,2) NOT NULL,
    idle_fee_per_min numeric(6,4) NOT NULL,
    idle_grace_min smallint NOT NULL,
    eff_from date NOT NULL,
    eff_to date DEFAULT '9999-12-31'::date NOT NULL,
    is_current boolean NOT NULL
);


--
-- Name: dim_site; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_site (
    site_key integer NOT NULL,
    site_cd character varying(5) NOT NULL,
    site_name character varying(80) NOT NULL,
    host_key integer NOT NULL,
    street_addr character varying(120) NOT NULL,
    city character varying(40) NOT NULL,
    zip character(5) NOT NULL,
    utility_cd character varying(4) NOT NULL,
    access_type_cd character(1) NOT NULL,
    go_live_date date NOT NULL,
    eff_from date NOT NULL,
    eff_to date DEFAULT '9999-12-31'::date NOT NULL,
    is_current boolean NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: TABLE dim_site; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON TABLE mart.dim_site IS 'Versioned. New row when host, site name or access type changes.';


--
-- Name: dim_utility_account; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_utility_account (
    utility_acct_key integer NOT NULL,
    acct_last4 character(4) NOT NULL,
    utility_cd character varying(4) NOT NULL,
    rate_sched character varying(20) NOT NULL,
    meter_no character varying(16) NOT NULL,
    opened_date date NOT NULL,
    closed_date date,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN dim_utility_account.rate_sched; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_utility_account.rate_sched IS 'As printed on the bill';


--
-- Name: etl_batch; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.etl_batch (
    batch_id integer NOT NULL,
    job_name character varying(30) NOT NULL,
    started_ts timestamp with time zone NOT NULL,
    finished_ts timestamp with time zone,
    batch_status_cd character(1) NOT NULL,
    rows_loaded integer,
    message character varying(200)
);


--
-- Name: COLUMN etl_batch.rows_loaded; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.etl_batch.rows_loaded IS 'Inserts + updates, all tables in the job';


--
-- Name: fact_fault_event; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_fault_event (
    fault_event_key integer NOT NULL,
    port_key integer NOT NULL,
    site_key integer NOT NULL,
    fault_key integer NOT NULL,
    opened_date_key integer NOT NULL,
    cleared_date_key integer,
    opened_ts timestamp with time zone NOT NULL,
    cleared_ts timestamp with time zone,
    minutes_open integer,
    ticket_no character varying(10),
    resolution_cd character(2),
    batch_id integer NOT NULL
);


--
-- Name: COLUMN fact_fault_event.ticket_no; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.fact_fault_event.ticket_no IS 'Field ops ticket, if one was opened';


--
-- Name: fact_fault_event_fault_event_key_seq; Type: SEQUENCE; Schema: mart; Owner: -
--

ALTER TABLE mart.fact_fault_event ALTER COLUMN fault_event_key ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mart.fact_fault_event_fault_event_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: fact_host_statement; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_host_statement (
    statement_key integer NOT NULL,
    statement_no character varying(20) NOT NULL,
    month_date_key integer NOT NULL,
    host_key integer NOT NULL,
    site_key integer NOT NULL,
    agreement_key integer NOT NULL,
    session_cnt integer NOT NULL,
    kwh_delivered numeric(10,3) NOT NULL,
    gross_revenue_amt numeric(10,2) NOT NULL,
    processing_fee_amt numeric(10,2) NOT NULL,
    energy_cost_amt numeric(10,2) NOT NULL,
    elec_reimb_amt numeric(10,2) NOT NULL,
    share_basis_amt numeric(10,2) NOT NULL,
    rev_share_pct numeric(5,4) NOT NULL,
    share_amt numeric(10,2) NOT NULL,
    min_topup_amt numeric(10,2) NOT NULL,
    adjustment_amt numeric(10,2) DEFAULT 0 NOT NULL,
    adjustment_note character varying(200),
    payable_amt numeric(10,2) NOT NULL,
    statement_status_cd character(1) DEFAULT 'D'::bpchar NOT NULL,
    issued_date date,
    paid_date date
);


--
-- Name: COLUMN fact_host_statement.adjustment_amt; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.fact_host_statement.adjustment_amt IS 'Manual, +/-. Reason in adjustment_note';


--
-- Name: fact_host_statement_statement_key_seq; Type: SEQUENCE; Schema: mart; Owner: -
--

ALTER TABLE mart.fact_host_statement ALTER COLUMN statement_key ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mart.fact_host_statement_statement_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: fact_port_day; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_port_day (
    date_key integer NOT NULL,
    port_key integer NOT NULL,
    site_key integer NOT NULL,
    minutes_in_day smallint NOT NULL,
    minutes_down smallint NOT NULL,
    minutes_excluded smallint NOT NULL,
    uptime_pct numeric(5,2) NOT NULL,
    session_cnt smallint NOT NULL,
    minutes_plugged integer NOT NULL,
    kwh_delivered numeric(9,3) NOT NULL,
    batch_id integer NOT NULL
);


--
-- Name: fact_session; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_session (
    session_key bigint NOT NULL,
    cpms_session_id character varying(20) NOT NULL,
    port_key integer NOT NULL,
    site_key integer NOT NULL,
    driver_key integer DEFAULT 0 NOT NULL,
    price_plan_key integer NOT NULL,
    start_date_key integer NOT NULL,
    end_date_key integer NOT NULL,
    start_ts timestamp without time zone NOT NULL,
    end_ts timestamp without time zone NOT NULL,
    plug_minutes integer NOT NULL,
    charge_minutes integer NOT NULL,
    idle_minutes integer NOT NULL,
    kwh_delivered numeric(8,3) NOT NULL,
    energy_amt numeric(8,2) NOT NULL,
    idle_amt numeric(8,2) NOT NULL,
    session_fee_amt numeric(8,2) NOT NULL,
    gross_amt numeric(8,2) NOT NULL,
    refund_amt numeric(8,2) DEFAULT 0 NOT NULL,
    processing_fee_amt numeric(8,2) DEFAULT 0 NOT NULL,
    net_amt numeric(8,2) NOT NULL,
    payment_method_cd character(2) NOT NULL,
    stop_reason_cd character varying(8) NOT NULL,
    is_billable boolean NOT NULL,
    batch_id integer NOT NULL
);


--
-- Name: TABLE fact_session; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON TABLE mart.fact_session IS 'One row per charging session. Restated nightly for last 35 days.';


--
-- Name: fact_session_bak_202411; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_session_bak_202411 (
    session_key bigint,
    cpms_session_id character varying(20),
    charger_key integer,
    site_key integer,
    driver_key integer,
    start_date_key integer,
    start_ts timestamp without time zone,
    end_ts timestamp without time zone,
    plug_minutes integer,
    energy_kwh numeric(8,3),
    total_amt numeric(8,2),
    promo_cd character varying(12),
    payment_method_cd character(2)
);


--
-- Name: TABLE fact_session_bak_202411; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON TABLE mart.fact_session_bak_202411 IS 'copy before Nov 2024 rebuild - AL';


--
-- Name: fact_session_session_key_seq; Type: SEQUENCE; Schema: mart; Owner: -
--

ALTER TABLE mart.fact_session ALTER COLUMN session_key ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mart.fact_session_session_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: fact_utility_bill; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_utility_bill (
    bill_key integer NOT NULL,
    utility_acct_key integer NOT NULL,
    period_start_date_key integer NOT NULL,
    period_end_date_key integer NOT NULL,
    bill_date_key integer NOT NULL,
    billed_kwh numeric(10,1) NOT NULL,
    peak_kw numeric(7,2),
    energy_charge_amt numeric(10,2) NOT NULL,
    demand_charge_amt numeric(10,2) NOT NULL,
    other_charge_amt numeric(10,2) NOT NULL,
    total_amt numeric(10,2) NOT NULL,
    bill_doc_ref character varying(40) NOT NULL,
    entered_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN fact_utility_bill.peak_kw; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.fact_utility_bill.peak_kw IS 'Billed demand. Null when the bill does not show one';


--
-- Name: COLUMN fact_utility_bill.other_charge_amt; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.fact_utility_bill.other_charge_amt IS 'Fixed charges, taxes, surcharges, credits (net)';


--
-- Name: fact_utility_bill_bill_key_seq; Type: SEQUENCE; Schema: mart; Owner: -
--

ALTER TABLE mart.fact_utility_bill ALTER COLUMN bill_key ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mart.fact_utility_bill_bill_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: v_site_current; Type: VIEW; Schema: mart; Owner: -
--

CREATE VIEW mart.v_site_current AS
 SELECT site_key,
    site_cd,
    site_name,
    host_key,
    street_addr,
    city,
    zip,
    utility_cd,
    access_type_cd,
    go_live_date,
    eff_from,
    eff_to,
    is_current,
    updated_ts
   FROM mart.dim_site
  WHERE is_current;


--
-- Name: bridge_site_utility bridge_site_utility_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.bridge_site_utility
    ADD CONSTRAINT bridge_site_utility_pkey PRIMARY KEY (site_cd, utility_acct_key);


--
-- Name: dim_date dim_date_cal_date_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_date
    ADD CONSTRAINT dim_date_cal_date_key UNIQUE (cal_date);


--
-- Name: dim_date dim_date_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_date
    ADD CONSTRAINT dim_date_pkey PRIMARY KEY (date_key);


--
-- Name: dim_driver dim_driver_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_driver
    ADD CONSTRAINT dim_driver_pkey PRIMARY KEY (driver_key);


--
-- Name: dim_fault_code dim_fault_code_fault_cd_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_fault_code
    ADD CONSTRAINT dim_fault_code_fault_cd_key UNIQUE (fault_cd);


--
-- Name: dim_fault_code dim_fault_code_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_fault_code
    ADD CONSTRAINT dim_fault_code_pkey PRIMARY KEY (fault_key);


--
-- Name: dim_host_agreement dim_host_agreement_agreement_no_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host_agreement
    ADD CONSTRAINT dim_host_agreement_agreement_no_key UNIQUE (agreement_no);


--
-- Name: dim_host_agreement dim_host_agreement_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host_agreement
    ADD CONSTRAINT dim_host_agreement_pkey PRIMARY KEY (agreement_key);


--
-- Name: dim_host dim_host_host_no_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host
    ADD CONSTRAINT dim_host_host_no_key UNIQUE (host_no);


--
-- Name: dim_host dim_host_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host
    ADD CONSTRAINT dim_host_pkey PRIMARY KEY (host_key);


--
-- Name: dim_port dim_port_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_port
    ADD CONSTRAINT dim_port_pkey PRIMARY KEY (port_key);


--
-- Name: dim_port dim_port_port_id_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_port
    ADD CONSTRAINT dim_port_port_id_key UNIQUE (port_id);


--
-- Name: dim_price_plan dim_price_plan_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_price_plan
    ADD CONSTRAINT dim_price_plan_pkey PRIMARY KEY (price_plan_key);


--
-- Name: dim_site dim_site_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_site
    ADD CONSTRAINT dim_site_pkey PRIMARY KEY (site_key);


--
-- Name: dim_utility_account dim_utility_account_meter_no_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_utility_account
    ADD CONSTRAINT dim_utility_account_meter_no_key UNIQUE (meter_no);


--
-- Name: dim_utility_account dim_utility_account_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_utility_account
    ADD CONSTRAINT dim_utility_account_pkey PRIMARY KEY (utility_acct_key);


--
-- Name: etl_batch etl_batch_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.etl_batch
    ADD CONSTRAINT etl_batch_pkey PRIMARY KEY (batch_id);


--
-- Name: fact_fault_event fact_fault_event_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fact_fault_event_pkey PRIMARY KEY (fault_event_key);


--
-- Name: fact_host_statement fact_host_statement_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fact_host_statement_pkey PRIMARY KEY (statement_key);


--
-- Name: fact_host_statement fact_host_statement_statement_no_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fact_host_statement_statement_no_key UNIQUE (statement_no);


--
-- Name: fact_port_day fact_port_day_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_port_day
    ADD CONSTRAINT fact_port_day_pkey PRIMARY KEY (date_key, port_key);


--
-- Name: fact_session fact_session_cpms_session_id_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fact_session_cpms_session_id_key UNIQUE (cpms_session_id);


--
-- Name: fact_session fact_session_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fact_session_pkey PRIMARY KEY (session_key);


--
-- Name: fact_utility_bill fact_utility_bill_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fact_utility_bill_pkey PRIMARY KEY (bill_key);


--
-- Name: fact_utility_bill uq_bill_period; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT uq_bill_period UNIQUE (utility_acct_key, period_end_date_key);


--
-- Name: dim_price_plan uq_plan_version; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_price_plan
    ADD CONSTRAINT uq_plan_version UNIQUE (plan_cd, eff_from);


--
-- Name: dim_site uq_site_version; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_site
    ADD CONSTRAINT uq_site_version UNIQUE (site_cd, eff_from);


--
-- Name: ix_session_end_date; Type: INDEX; Schema: mart; Owner: -
--

CREATE INDEX ix_session_end_date ON mart.fact_session USING btree (end_date_key);


--
-- Name: ix_session_port; Type: INDEX; Schema: mart; Owner: -
--

CREATE INDEX ix_session_port ON mart.fact_session USING btree (port_key);


--
-- Name: ix_session_start_date; Type: INDEX; Schema: mart; Owner: -
--

CREATE INDEX ix_session_start_date ON mart.fact_session USING btree (start_date_key);


--
-- Name: dim_host_agreement fk_agreement_host; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host_agreement
    ADD CONSTRAINT fk_agreement_host FOREIGN KEY (host_key) REFERENCES mart.dim_host(host_key);


--
-- Name: dim_host_agreement fk_agreement_prior; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host_agreement
    ADD CONSTRAINT fk_agreement_prior FOREIGN KEY (prior_agreement_key) REFERENCES mart.dim_host_agreement(agreement_key);


--
-- Name: fact_utility_bill fk_bill_acct; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fk_bill_acct FOREIGN KEY (utility_acct_key) REFERENCES mart.dim_utility_account(utility_acct_key);


--
-- Name: fact_utility_bill fk_bill_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fk_bill_date FOREIGN KEY (bill_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_utility_bill fk_bill_period_end; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fk_bill_period_end FOREIGN KEY (period_end_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_utility_bill fk_bill_period_start; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fk_bill_period_start FOREIGN KEY (period_start_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: bridge_site_utility fk_bridge_acct; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.bridge_site_utility
    ADD CONSTRAINT fk_bridge_acct FOREIGN KEY (utility_acct_key) REFERENCES mart.dim_utility_account(utility_acct_key);


--
-- Name: fact_fault_event fk_fault_cleared_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_cleared_date FOREIGN KEY (cleared_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_fault_event fk_fault_code; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_code FOREIGN KEY (fault_key) REFERENCES mart.dim_fault_code(fault_key);


--
-- Name: fact_fault_event fk_fault_opened_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_opened_date FOREIGN KEY (opened_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_fault_event fk_fault_port; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_port FOREIGN KEY (port_key) REFERENCES mart.dim_port(port_key);


--
-- Name: fact_fault_event fk_fault_site; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_site FOREIGN KEY (site_key) REFERENCES mart.dim_site(site_key);


--
-- Name: fact_session fk_session_driver; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_driver FOREIGN KEY (driver_key) REFERENCES mart.dim_driver(driver_key);


--
-- Name: fact_session fk_session_end_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_end_date FOREIGN KEY (end_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_session fk_session_plan; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_plan FOREIGN KEY (price_plan_key) REFERENCES mart.dim_price_plan(price_plan_key);


--
-- Name: fact_session fk_session_port; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_port FOREIGN KEY (port_key) REFERENCES mart.dim_port(port_key);


--
-- Name: fact_session fk_session_site; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_site FOREIGN KEY (site_key) REFERENCES mart.dim_site(site_key);


--
-- Name: fact_session fk_session_start_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_start_date FOREIGN KEY (start_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: dim_site fk_site_host; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_site
    ADD CONSTRAINT fk_site_host FOREIGN KEY (host_key) REFERENCES mart.dim_host(host_key);


--
-- Name: fact_host_statement fk_stmt_agreement; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fk_stmt_agreement FOREIGN KEY (agreement_key) REFERENCES mart.dim_host_agreement(agreement_key);


--
-- Name: fact_host_statement fk_stmt_host; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fk_stmt_host FOREIGN KEY (host_key) REFERENCES mart.dim_host(host_key);


--
-- Name: fact_host_statement fk_stmt_month; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fk_stmt_month FOREIGN KEY (month_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_host_statement fk_stmt_site; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fk_stmt_site FOREIGN KEY (site_key) REFERENCES mart.dim_site(site_key);


--
-- PostgreSQL database dump complete
--


