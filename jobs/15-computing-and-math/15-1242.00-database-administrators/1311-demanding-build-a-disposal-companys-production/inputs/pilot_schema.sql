--
-- PostgreSQL database dump
--

\restrict lpHbwSGWYFRW6Q68XjOxFgublva6spR9Z50jBlmb5q4NKhDf0joNWo57BXsaBMZ

-- Dumped from database version 13.22
-- Dumped by pg_dump version 13.22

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

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: alarm_event; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.alarm_event (
    alarm_id bigint NOT NULL,
    tag_id integer NOT NULL,
    reading_id bigint NOT NULL,
    raised_at timestamp without time zone NOT NULL,
    cleared_at timestamp without time zone,
    severity smallint NOT NULL,
    acked_by character varying(30),
    note text
);


ALTER TABLE public.alarm_event OWNER TO bist_owner;

--
-- Name: alarm_event_alarm_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.alarm_event_alarm_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.alarm_event_alarm_id_seq OWNER TO bist_owner;

--
-- Name: alarm_event_alarm_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.alarm_event_alarm_id_seq OWNED BY public.alarm_event.alarm_id;


--
-- Name: customer; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.customer (
    customer_id integer NOT NULL,
    name character varying(80) NOT NULL,
    terms_days smallint DEFAULT 30 NOT NULL,
    rate_per_bbl numeric(7,4) NOT NULL,
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE public.customer OWNER TO bist_owner;

--
-- Name: customer_customer_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.customer_customer_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.customer_customer_id_seq OWNER TO bist_owner;

--
-- Name: customer_customer_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.customer_customer_id_seq OWNED BY public.customer.customer_id;


--
-- Name: dispatch_queue; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.dispatch_queue (
    queue_id bigint NOT NULL,
    ticket_id bigint NOT NULL,
    site_code character varying(6) NOT NULL,
    bay smallint,
    status character varying(12) NOT NULL,
    heartbeat_at timestamp without time zone DEFAULT now() NOT NULL,
    payload jsonb
);


ALTER TABLE public.dispatch_queue OWNER TO bist_owner;

--
-- Name: dispatch_queue_queue_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.dispatch_queue_queue_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.dispatch_queue_queue_id_seq OWNER TO bist_owner;

--
-- Name: dispatch_queue_queue_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.dispatch_queue_queue_id_seq OWNED BY public.dispatch_queue.queue_id;


--
-- Name: driver; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.driver (
    driver_id integer NOT NULL,
    hauler_id integer NOT NULL,
    full_name character varying(60) NOT NULL,
    phone character varying(20),
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE public.driver OWNER TO bist_owner;

--
-- Name: driver_driver_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.driver_driver_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.driver_driver_id_seq OWNER TO bist_owner;

--
-- Name: driver_driver_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.driver_driver_id_seq OWNED BY public.driver.driver_id;


--
-- Name: hauler; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.hauler (
    hauler_id integer NOT NULL,
    name character varying(80) NOT NULL,
    permit_no character varying(20),
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE public.hauler OWNER TO bist_owner;

--
-- Name: hauler_hauler_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.hauler_hauler_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.hauler_hauler_id_seq OWNER TO bist_owner;

--
-- Name: hauler_hauler_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.hauler_hauler_id_seq OWNED BY public.hauler.hauler_id;


--
-- Name: invoice; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.invoice (
    invoice_id integer NOT NULL,
    invoice_no character varying(16) NOT NULL,
    customer_id integer NOT NULL,
    period_start date NOT NULL,
    period_end date NOT NULL,
    issued_on date,
    total numeric(12,2) DEFAULT 0 NOT NULL
);


ALTER TABLE public.invoice OWNER TO bist_owner;

--
-- Name: invoice_invoice_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.invoice_invoice_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.invoice_invoice_id_seq OWNER TO bist_owner;

--
-- Name: invoice_invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.invoice_invoice_id_seq OWNED BY public.invoice.invoice_id;


--
-- Name: invoice_line; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.invoice_line (
    invoice_id integer NOT NULL,
    ticket_id bigint NOT NULL,
    bbl numeric(8,2) NOT NULL,
    rate numeric(7,4) NOT NULL,
    amount numeric(12,2) NOT NULL
);


ALTER TABLE public.invoice_line OWNER TO bist_owner;

--
-- Name: run_ticket; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.run_ticket (
    ticket_id bigint NOT NULL,
    ticket_no character varying(16) NOT NULL,
    customer_id integer NOT NULL,
    site_code character varying(6) NOT NULL,
    driver_id integer NOT NULL,
    lease_name character varying(60),
    gauge_open_in numeric(6,2),
    gauge_close_in numeric(6,2),
    net_bbl numeric(8,2),
    arrived_at timestamp without time zone NOT NULL,
    unloaded_at timestamp without time zone,
    status character varying(12) DEFAULT 'open'::character varying NOT NULL,
    created_at timestamp without time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.run_ticket OWNER TO bist_owner;

--
-- Name: run_ticket_ticket_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.run_ticket_ticket_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.run_ticket_ticket_id_seq OWNER TO bist_owner;

--
-- Name: run_ticket_ticket_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.run_ticket_ticket_id_seq OWNED BY public.run_ticket.ticket_id;


--
-- Name: tag; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.tag (
    tag_id integer NOT NULL,
    site_code character varying(6) NOT NULL,
    point_code character varying(16) NOT NULL,
    description character varying(80) NOT NULL,
    units character varying(8) NOT NULL,
    scan_s smallint NOT NULL,
    status character varying(10) DEFAULT 'active'::character varying NOT NULL
);


ALTER TABLE public.tag OWNER TO bist_owner;

--
-- Name: telemetry_reading; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.telemetry_reading (
    reading_id bigint NOT NULL,
    tag_id integer NOT NULL,
    reading_ts timestamp without time zone NOT NULL,
    quality smallint NOT NULL,
    value double precision,
    gateway_seq bigint NOT NULL,
    is_backfill boolean DEFAULT false NOT NULL,
    received_at timestamp without time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.telemetry_reading OWNER TO bist_owner;

--
-- Name: telemetry_reading_reading_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.telemetry_reading_reading_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.telemetry_reading_reading_id_seq OWNER TO bist_owner;

--
-- Name: telemetry_reading_reading_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.telemetry_reading_reading_id_seq OWNED BY public.telemetry_reading.reading_id;


--
-- Name: ticket_photo; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.ticket_photo (
    photo_id bigint NOT NULL,
    ticket_id bigint NOT NULL,
    taken_at timestamp without time zone NOT NULL,
    kind character varying(10) NOT NULL,
    jpeg bytea NOT NULL
);


ALTER TABLE public.ticket_photo OWNER TO bist_owner;

--
-- Name: ticket_photo_photo_id_seq; Type: SEQUENCE; Schema: public; Owner: bist_owner
--

CREATE SEQUENCE public.ticket_photo_photo_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.ticket_photo_photo_id_seq OWNER TO bist_owner;

--
-- Name: ticket_photo_photo_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bist_owner
--

ALTER SEQUENCE public.ticket_photo_photo_id_seq OWNED BY public.ticket_photo.photo_id;


--
-- Name: well_site; Type: TABLE; Schema: public; Owner: bist_owner
--

CREATE TABLE public.well_site (
    site_code character varying(6) NOT NULL,
    site_name character varying(60) NOT NULL,
    parish character varying(20) NOT NULL,
    gateway_ip inet,
    status character varying(10) DEFAULT 'active'::character varying NOT NULL
);


ALTER TABLE public.well_site OWNER TO bist_owner;

--
-- Name: alarm_event alarm_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.alarm_event ALTER COLUMN alarm_id SET DEFAULT nextval('public.alarm_event_alarm_id_seq'::regclass);


--
-- Name: customer customer_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.customer ALTER COLUMN customer_id SET DEFAULT nextval('public.customer_customer_id_seq'::regclass);


--
-- Name: dispatch_queue queue_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.dispatch_queue ALTER COLUMN queue_id SET DEFAULT nextval('public.dispatch_queue_queue_id_seq'::regclass);


--
-- Name: driver driver_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.driver ALTER COLUMN driver_id SET DEFAULT nextval('public.driver_driver_id_seq'::regclass);


--
-- Name: hauler hauler_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.hauler ALTER COLUMN hauler_id SET DEFAULT nextval('public.hauler_hauler_id_seq'::regclass);


--
-- Name: invoice invoice_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice ALTER COLUMN invoice_id SET DEFAULT nextval('public.invoice_invoice_id_seq'::regclass);


--
-- Name: run_ticket ticket_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket ALTER COLUMN ticket_id SET DEFAULT nextval('public.run_ticket_ticket_id_seq'::regclass);


--
-- Name: telemetry_reading reading_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.telemetry_reading ALTER COLUMN reading_id SET DEFAULT nextval('public.telemetry_reading_reading_id_seq'::regclass);


--
-- Name: ticket_photo photo_id; Type: DEFAULT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.ticket_photo ALTER COLUMN photo_id SET DEFAULT nextval('public.ticket_photo_photo_id_seq'::regclass);


--
-- Name: alarm_event alarm_event_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.alarm_event
    ADD CONSTRAINT alarm_event_pkey PRIMARY KEY (alarm_id);


--
-- Name: customer customer_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.customer
    ADD CONSTRAINT customer_pkey PRIMARY KEY (customer_id);


--
-- Name: dispatch_queue dispatch_queue_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.dispatch_queue
    ADD CONSTRAINT dispatch_queue_pkey PRIMARY KEY (queue_id);


--
-- Name: driver driver_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.driver
    ADD CONSTRAINT driver_pkey PRIMARY KEY (driver_id);


--
-- Name: hauler hauler_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.hauler
    ADD CONSTRAINT hauler_pkey PRIMARY KEY (hauler_id);


--
-- Name: invoice invoice_invoice_no_key; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_invoice_no_key UNIQUE (invoice_no);


--
-- Name: invoice_line invoice_line_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice_line
    ADD CONSTRAINT invoice_line_pkey PRIMARY KEY (invoice_id, ticket_id);


--
-- Name: invoice invoice_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_pkey PRIMARY KEY (invoice_id);


--
-- Name: run_ticket run_ticket_no_key; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_no_key UNIQUE (ticket_no);


--
-- Name: run_ticket run_ticket_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_pkey PRIMARY KEY (ticket_id);


--
-- Name: tag tag_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.tag
    ADD CONSTRAINT tag_pkey PRIMARY KEY (tag_id);


--
-- Name: telemetry_reading telemetry_reading_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.telemetry_reading
    ADD CONSTRAINT telemetry_reading_pkey PRIMARY KEY (reading_id);


--
-- Name: telemetry_reading telemetry_reading_tag_ts_key; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.telemetry_reading
    ADD CONSTRAINT telemetry_reading_tag_ts_key UNIQUE (tag_id, reading_ts);


--
-- Name: ticket_photo ticket_photo_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.ticket_photo
    ADD CONSTRAINT ticket_photo_pkey PRIMARY KEY (photo_id);


--
-- Name: well_site well_site_pkey; Type: CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.well_site
    ADD CONSTRAINT well_site_pkey PRIMARY KEY (site_code);


--
-- Name: ix_alarm_open; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_alarm_open ON public.alarm_event USING btree (severity, raised_at) WHERE (cleared_at IS NULL);


--
-- Name: ix_dispatch_heartbeat; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_dispatch_heartbeat ON public.dispatch_queue USING btree (heartbeat_at);


--
-- Name: ix_dispatch_status; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_dispatch_status ON public.dispatch_queue USING btree (status, site_code);


--
-- Name: ix_photo_ticket; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_photo_ticket ON public.ticket_photo USING btree (ticket_id);


--
-- Name: ix_telemetry_reading_ts; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_telemetry_reading_ts ON public.telemetry_reading USING btree (reading_ts);


--
-- Name: ix_telemetry_tag; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_telemetry_tag ON public.telemetry_reading USING btree (tag_id);


--
-- Name: ix_ticket_customer; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_ticket_customer ON public.run_ticket USING btree (customer_id, arrived_at);


--
-- Name: ix_ticket_site_arrived; Type: INDEX; Schema: public; Owner: bist_owner
--

CREATE INDEX ix_ticket_site_arrived ON public.run_ticket USING btree (site_code, arrived_at);


--
-- Name: alarm_event alarm_event_tag_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.alarm_event
    ADD CONSTRAINT alarm_event_tag_id_fkey FOREIGN KEY (tag_id) REFERENCES public.tag(tag_id);


--
-- Name: dispatch_queue dispatch_queue_site_code_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.dispatch_queue
    ADD CONSTRAINT dispatch_queue_site_code_fkey FOREIGN KEY (site_code) REFERENCES public.well_site(site_code);


--
-- Name: dispatch_queue dispatch_queue_ticket_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.dispatch_queue
    ADD CONSTRAINT dispatch_queue_ticket_id_fkey FOREIGN KEY (ticket_id) REFERENCES public.run_ticket(ticket_id);


--
-- Name: driver driver_hauler_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.driver
    ADD CONSTRAINT driver_hauler_id_fkey FOREIGN KEY (hauler_id) REFERENCES public.hauler(hauler_id);


--
-- Name: invoice invoice_customer_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES public.customer(customer_id);


--
-- Name: invoice_line invoice_line_invoice_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice_line
    ADD CONSTRAINT invoice_line_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES public.invoice(invoice_id);


--
-- Name: invoice_line invoice_line_ticket_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.invoice_line
    ADD CONSTRAINT invoice_line_ticket_id_fkey FOREIGN KEY (ticket_id) REFERENCES public.run_ticket(ticket_id);


--
-- Name: run_ticket run_ticket_customer_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_customer_id_fkey FOREIGN KEY (customer_id) REFERENCES public.customer(customer_id);


--
-- Name: run_ticket run_ticket_driver_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_driver_id_fkey FOREIGN KEY (driver_id) REFERENCES public.driver(driver_id);


--
-- Name: run_ticket run_ticket_site_code_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.run_ticket
    ADD CONSTRAINT run_ticket_site_code_fkey FOREIGN KEY (site_code) REFERENCES public.well_site(site_code);


--
-- Name: tag tag_site_code_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.tag
    ADD CONSTRAINT tag_site_code_fkey FOREIGN KEY (site_code) REFERENCES public.well_site(site_code);


--
-- Name: ticket_photo ticket_photo_ticket_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: bist_owner
--

ALTER TABLE ONLY public.ticket_photo
    ADD CONSTRAINT ticket_photo_ticket_id_fkey FOREIGN KEY (ticket_id) REFERENCES public.run_ticket(ticket_id);


--
-- PostgreSQL database dump complete
--

\unrestrict lpHbwSGWYFRW6Q68XjOxFgublva6spR9Z50jBlmb5q4NKhDf0joNWo57BXsaBMZ

