--
-- Box Springs Utility Data Services, Inc.
-- Production schema baseline, release 26.0, database bsuds_prod, schema billing
-- Taken 2026-01-09 by R. Esposito with pg_dump --schema-only --schema=billing (PostgreSQL 16)
-- Group roles are listed first so that the file loads into an empty database.
--

DO $$
DECLARE
    v_role text;
BEGIN
    FOREACH v_role IN ARRAY ARRAY['db_owner', 'app_rw', 'app_ro', 'report_ro'] LOOP
        IF NOT EXISTS (SELECT 1 FROM pg_catalog.pg_roles WHERE rolname = v_role) THEN
            EXECUTE format('CREATE ROLE %I NOLOGIN NOSUPERUSER NOBYPASSRLS', v_role);
        END IF;
    END LOOP;
END;
$$;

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
-- Name: billing; Type: SCHEMA; Schema: -; Owner: db_owner
--

CREATE SCHEMA billing;


ALTER SCHEMA billing OWNER TO db_owner;

--
-- Name: SCHEMA billing; Type: COMMENT; Schema: -; Owner: db_owner
--

COMMENT ON SCHEMA billing IS 'Utility billing: customers, connections, accounts and charges.';


--
-- Name: get_charge_rate(bigint, character varying, date); Type: FUNCTION; Schema: billing; Owner: db_owner
--

CREATE FUNCTION billing.get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date) RETURNS numeric
    LANGUAGE sql STABLE
    AS $$
    SELECT r.rate_amt
      FROM billing.tenant_charge_rate AS r
     WHERE r.tenant_id = p_tenant_id
       AND r.charge_type_code = p_charge_type_code
       AND r.effective_date <= p_as_of_date
       AND (r.end_date IS NULL OR r.end_date >= p_as_of_date)
     ORDER BY r.effective_date DESC
     LIMIT 1;
$$;


ALTER FUNCTION billing.get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date) OWNER TO db_owner;

--
-- Name: FUNCTION get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date); Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON FUNCTION billing.get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date) IS 'Returns the client''s rate for a charge type on a date, or null where the client has no rate in effect.';


--
-- Name: set_audit_columns(); Type: FUNCTION; Schema: billing; Owner: db_owner
--

CREATE FUNCTION billing.set_audit_columns() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    NEW.updated_at := now();
    NEW.updated_by := coalesce(nullif(current_setting('app.user_name', true), ''), session_user);
    IF TG_OP = 'INSERT' THEN
        NEW.created_at := NEW.updated_at;
        NEW.created_by := NEW.updated_by;
    ELSE
        NEW.created_at := OLD.created_at;
        NEW.created_by := OLD.created_by;
    END IF;
    RETURN NEW;
END;
$$;


ALTER FUNCTION billing.set_audit_columns() OWNER TO db_owner;

--
-- Name: FUNCTION set_audit_columns(); Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON FUNCTION billing.set_audit_columns() IS 'Fills the four audit columns. Attached to every table by a BEFORE INSERT OR UPDATE trigger (AUD-01).';


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: account_charge; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.account_charge (
    account_charge_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    service_account_id bigint NOT NULL,
    charge_type_code character varying(10) NOT NULL,
    charge_date date NOT NULL,
    charge_amt numeric(12,2) NOT NULL,
    bill_id bigint,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.account_charge FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.account_charge OWNER TO db_owner;

--
-- Name: TABLE account_charge; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.account_charge IS 'Individual charge posted to a service account.';


--
-- Name: COLUMN account_charge.account_charge_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.account_charge_id IS 'Surrogate key.';


--
-- Name: COLUMN account_charge.service_account_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.service_account_id IS 'Account charged.';


--
-- Name: COLUMN account_charge.charge_type_code; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.charge_type_code IS 'Type of charge.';


--
-- Name: COLUMN account_charge.charge_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.charge_date IS 'Date the charge applies to.';


--
-- Name: COLUMN account_charge.charge_amt; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.charge_amt IS 'Amount in dollars. Credits are negative.';


--
-- Name: COLUMN account_charge.bill_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.bill_id IS 'Bill the charge appeared on. Null until billed.';


--
-- Name: account_charge_account_charge_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.account_charge ALTER COLUMN account_charge_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.account_charge_account_charge_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: bill; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.bill (
    bill_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    service_account_id bigint NOT NULL,
    bill_no character varying(15) NOT NULL,
    bill_date date NOT NULL,
    due_date date NOT NULL,
    total_amt numeric(12,2) NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.bill FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.bill OWNER TO db_owner;

--
-- Name: TABLE bill; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.bill IS 'Bill issued to a service account for a billing period.';


--
-- Name: COLUMN bill.bill_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.bill_id IS 'Surrogate key.';


--
-- Name: COLUMN bill.service_account_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.service_account_id IS 'Account billed.';


--
-- Name: COLUMN bill.bill_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.bill_no IS 'Bill number.';


--
-- Name: COLUMN bill.bill_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.bill_date IS 'Date of the bill.';


--
-- Name: COLUMN bill.due_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.due_date IS 'Date payment is due.';


--
-- Name: COLUMN bill.total_amt; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.total_amt IS 'Bill total as issued, stored under exception EX-2023-005.';


--
-- Name: bill_bill_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.bill ALTER COLUMN bill_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.bill_bill_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: charge_type; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.charge_type (
    charge_type_code character varying(10) NOT NULL,
    description character varying(80) NOT NULL,
    gl_account_no character varying(12) NOT NULL,
    is_penalty boolean DEFAULT false NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);


ALTER TABLE billing.charge_type OWNER TO db_owner;

--
-- Name: TABLE charge_type; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.charge_type IS 'Reference list of charge types common to all clients.';


--
-- Name: COLUMN charge_type.charge_type_code; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.charge_type.charge_type_code IS 'Charge type code.';


--
-- Name: COLUMN charge_type.description; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.charge_type.description IS 'Description printed on the bill.';


--
-- Name: COLUMN charge_type.gl_account_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.charge_type.gl_account_no IS 'Default general ledger account.';


--
-- Name: COLUMN charge_type.is_penalty; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.charge_type.is_penalty IS 'True for fees and penalties, which are excluded from rate studies.';


--
-- Name: customer; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.customer (
    customer_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    customer_no character varying(12) NOT NULL,
    customer_name character varying(120) NOT NULL,
    phone_no character varying(20),
    email character varying(254),
    mailing_address character varying(200) NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.customer FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.customer OWNER TO db_owner;

--
-- Name: TABLE customer; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.customer IS 'Person or organization responsible for one or more service accounts.';


--
-- Name: COLUMN customer.customer_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.customer_id IS 'Surrogate key.';


--
-- Name: COLUMN customer.customer_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.customer_no IS 'Customer number printed on the bill.';


--
-- Name: COLUMN customer.customer_name; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.customer_name IS '[PII] Name of the customer.';


--
-- Name: COLUMN customer.phone_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.phone_no IS '[PII] Daytime telephone number. Null where not given.';


--
-- Name: COLUMN customer.email; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.email IS '[PII] Email address. Null where the customer receives mail only.';


--
-- Name: COLUMN customer.mailing_address; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.mailing_address IS '[PII] Mailing address on one line.';


--
-- Name: customer_customer_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.customer ALTER COLUMN customer_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.customer_customer_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: route_tbl; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.route_tbl (
    route_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    route_no character varying(10) NOT NULL,
    description character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.route_tbl FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.route_tbl OWNER TO db_owner;

--
-- Name: TABLE route_tbl; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.route_tbl IS 'Meter reading route. Legacy name retained under exception EX-2023-002.';


--
-- Name: COLUMN route_tbl.route_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.route_tbl.route_id IS 'Surrogate key.';


--
-- Name: COLUMN route_tbl.route_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.route_tbl.route_no IS 'Route number as printed on the reading sheet.';


--
-- Name: COLUMN route_tbl.description; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.route_tbl.description IS 'Free description. Null where the client has not named the route.';


--
-- Name: service_account; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.service_account (
    service_account_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    account_no character varying(15) NOT NULL,
    customer_id bigint NOT NULL,
    service_connection_id bigint NOT NULL,
    account_status_code character varying(10) DEFAULT 'ACTIVE'::character varying NOT NULL,
    open_date date NOT NULL,
    close_date date,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    CONSTRAINT ck_service_account__account_status_code CHECK (((account_status_code)::text = ANY ((ARRAY['ACTIVE'::character varying, 'CLOSED'::character varying])::text[])))
);

ALTER TABLE ONLY billing.service_account FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.service_account OWNER TO db_owner;

--
-- Name: TABLE service_account; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.service_account IS 'Billing account joining a customer to a service connection for a period of occupancy.';


--
-- Name: COLUMN service_account.service_account_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.service_account_id IS 'Surrogate key.';


--
-- Name: COLUMN service_account.account_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.account_no IS 'Account number printed on the bill.';


--
-- Name: COLUMN service_account.customer_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.customer_id IS 'Customer responsible for the account.';


--
-- Name: COLUMN service_account.service_connection_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.service_connection_id IS 'Connection the account is billed for.';


--
-- Name: COLUMN service_account.account_status_code; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.account_status_code IS 'ACTIVE or CLOSED.';


--
-- Name: COLUMN service_account.open_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.open_date IS 'Date service began in the customer''s name.';


--
-- Name: COLUMN service_account.close_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.close_date IS 'Date service ended. Null while the account is open.';


--
-- Name: service_connection; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.service_connection (
    service_connection_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    connection_no character varying(15) NOT NULL,
    route_id bigint NOT NULL,
    service_address character varying(200) NOT NULL,
    size_in numeric(4,2) NOT NULL,
    is_active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.service_connection FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.service_connection OWNER TO db_owner;

--
-- Name: TABLE service_connection; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.service_connection IS 'Physical water service connection at a premises.';


--
-- Name: COLUMN service_connection.service_connection_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.service_connection_id IS 'Surrogate key.';


--
-- Name: COLUMN service_connection.connection_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.connection_no IS 'Connection number assigned by the client.';


--
-- Name: COLUMN service_connection.route_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.route_id IS 'Reading route the connection belongs to.';


--
-- Name: COLUMN service_connection.service_address; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.service_address IS 'Address of the premises served. Not personal information under SEC-05.';


--
-- Name: COLUMN service_connection.size_in; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.size_in IS 'Nominal size of the service line in inches.';


--
-- Name: COLUMN service_connection.is_active; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.is_active IS 'False once the service has been abandoned.';


--
-- Name: open_account_v; Type: VIEW; Schema: billing; Owner: db_owner
--

CREATE VIEW billing.open_account_v WITH (security_barrier='true') AS
 SELECT sa.tenant_id,
    sa.service_account_id,
    sa.account_no,
    sc.connection_no,
    sc.service_address,
    rt.route_no,
    sa.open_date
   FROM ((billing.service_account sa
     JOIN billing.service_connection sc ON (((sc.tenant_id = sa.tenant_id) AND (sc.service_connection_id = sa.service_connection_id))))
     JOIN billing.route_tbl rt ON (((rt.tenant_id = sc.tenant_id) AND (rt.route_id = sc.route_id))))
  WHERE ((sa.account_status_code)::text = 'ACTIVE'::text);


ALTER VIEW billing.open_account_v OWNER TO db_owner;

--
-- Name: VIEW open_account_v; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON VIEW billing.open_account_v IS 'Accounts currently open, with connection and route. No personal information.';


--
-- Name: route_tbl_route_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.route_tbl ALTER COLUMN route_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.route_tbl_route_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: service_account_service_account_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.service_account ALTER COLUMN service_account_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.service_account_service_account_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: service_connection_service_connection_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.service_connection ALTER COLUMN service_connection_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.service_connection_service_connection_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: tenant; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.tenant (
    tenant_id bigint NOT NULL,
    tenant_code character varying(10) NOT NULL,
    tenant_name character varying(120) NOT NULL,
    pws_no character varying(9) NOT NULL,
    is_active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);


ALTER TABLE billing.tenant OWNER TO db_owner;

--
-- Name: TABLE tenant; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.tenant IS 'Water company or district served by Box Springs. One row per client.';


--
-- Name: COLUMN tenant.tenant_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant.tenant_id IS 'Surrogate key.';


--
-- Name: COLUMN tenant.tenant_code; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant.tenant_code IS 'Short client code used on files and reports.';


--
-- Name: COLUMN tenant.tenant_name; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant.tenant_name IS 'Legal name of the water company or district.';


--
-- Name: COLUMN tenant.pws_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant.pws_no IS 'State public water system number, format CA9999999.';


--
-- Name: COLUMN tenant.is_active; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant.is_active IS 'False once the client contract has ended.';


--
-- Name: tenant_charge_rate; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.tenant_charge_rate (
    tenant_charge_rate_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    charge_type_code character varying(10) NOT NULL,
    rate_amt numeric(12,2) NOT NULL,
    effective_date date NOT NULL,
    end_date date,
    resolution_no character varying(20),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.tenant_charge_rate FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.tenant_charge_rate OWNER TO db_owner;

--
-- Name: TABLE tenant_charge_rate; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.tenant_charge_rate IS 'Amount each client charges for a charge type, by effective date. Loaded by Operations from board resolutions.';


--
-- Name: COLUMN tenant_charge_rate.tenant_charge_rate_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant_charge_rate.tenant_charge_rate_id IS 'Surrogate key.';


--
-- Name: COLUMN tenant_charge_rate.charge_type_code; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant_charge_rate.charge_type_code IS 'Charge type the rate applies to.';


--
-- Name: COLUMN tenant_charge_rate.rate_amt; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant_charge_rate.rate_amt IS 'Amount per occurrence in dollars.';


--
-- Name: COLUMN tenant_charge_rate.effective_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant_charge_rate.effective_date IS 'First date the rate applies.';


--
-- Name: COLUMN tenant_charge_rate.end_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant_charge_rate.end_date IS 'Last date the rate applies. Null for the current rate.';


--
-- Name: COLUMN tenant_charge_rate.resolution_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.tenant_charge_rate.resolution_no IS 'Board resolution. Null for rates loaded before 2021.';


--
-- Name: tenant_charge_rate_tenant_charge_rate_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.tenant_charge_rate ALTER COLUMN tenant_charge_rate_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.tenant_charge_rate_tenant_charge_rate_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: tenant_tenant_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.tenant ALTER COLUMN tenant_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.tenant_tenant_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: account_charge pk_account_charge; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.account_charge
    ADD CONSTRAINT pk_account_charge PRIMARY KEY (account_charge_id);


--
-- Name: bill pk_bill; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.bill
    ADD CONSTRAINT pk_bill PRIMARY KEY (bill_id);


--
-- Name: charge_type pk_charge_type; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.charge_type
    ADD CONSTRAINT pk_charge_type PRIMARY KEY (charge_type_code);


--
-- Name: customer pk_customer; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.customer
    ADD CONSTRAINT pk_customer PRIMARY KEY (customer_id);


--
-- Name: route_tbl pk_route_tbl; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.route_tbl
    ADD CONSTRAINT pk_route_tbl PRIMARY KEY (route_id);


--
-- Name: service_account pk_service_account; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_account
    ADD CONSTRAINT pk_service_account PRIMARY KEY (service_account_id);


--
-- Name: service_connection pk_service_connection; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_connection
    ADD CONSTRAINT pk_service_connection PRIMARY KEY (service_connection_id);


--
-- Name: tenant pk_tenant; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.tenant
    ADD CONSTRAINT pk_tenant PRIMARY KEY (tenant_id);


--
-- Name: tenant_charge_rate pk_tenant_charge_rate; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.tenant_charge_rate
    ADD CONSTRAINT pk_tenant_charge_rate PRIMARY KEY (tenant_charge_rate_id);


--
-- Name: bill uq_bill__bill_no; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.bill
    ADD CONSTRAINT uq_bill__bill_no UNIQUE (tenant_id, bill_no);


--
-- Name: bill uq_bill__tenant_key; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.bill
    ADD CONSTRAINT uq_bill__tenant_key UNIQUE (tenant_id, bill_id);


--
-- Name: customer uq_customer__customer_no; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.customer
    ADD CONSTRAINT uq_customer__customer_no UNIQUE (tenant_id, customer_no);


--
-- Name: customer uq_customer__tenant_key; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.customer
    ADD CONSTRAINT uq_customer__tenant_key UNIQUE (tenant_id, customer_id);


--
-- Name: route_tbl uq_route_tbl__route_no; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.route_tbl
    ADD CONSTRAINT uq_route_tbl__route_no UNIQUE (tenant_id, route_no);


--
-- Name: route_tbl uq_route_tbl__tenant_key; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.route_tbl
    ADD CONSTRAINT uq_route_tbl__tenant_key UNIQUE (tenant_id, route_id);


--
-- Name: service_account uq_service_account__account_no; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_account
    ADD CONSTRAINT uq_service_account__account_no UNIQUE (tenant_id, account_no);


--
-- Name: service_account uq_service_account__tenant_key; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_account
    ADD CONSTRAINT uq_service_account__tenant_key UNIQUE (tenant_id, service_account_id);


--
-- Name: service_connection uq_service_connection__connection_no; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_connection
    ADD CONSTRAINT uq_service_connection__connection_no UNIQUE (tenant_id, connection_no);


--
-- Name: service_connection uq_service_connection__tenant_key; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_connection
    ADD CONSTRAINT uq_service_connection__tenant_key UNIQUE (tenant_id, service_connection_id);


--
-- Name: tenant uq_tenant__tenant_code; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.tenant
    ADD CONSTRAINT uq_tenant__tenant_code UNIQUE (tenant_code);


--
-- Name: tenant_charge_rate uq_tenant_charge_rate__effective_date; Type: CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.tenant_charge_rate
    ADD CONSTRAINT uq_tenant_charge_rate__effective_date UNIQUE (tenant_id, charge_type_code, effective_date);


--
-- Name: ix_account_charge__bill_id; Type: INDEX; Schema: billing; Owner: db_owner
--

CREATE INDEX ix_account_charge__bill_id ON billing.account_charge USING btree (tenant_id, bill_id);


--
-- Name: ix_account_charge__charge_type_code; Type: INDEX; Schema: billing; Owner: db_owner
--

CREATE INDEX ix_account_charge__charge_type_code ON billing.account_charge USING btree (charge_type_code);


--
-- Name: ix_account_charge__service_account_id; Type: INDEX; Schema: billing; Owner: db_owner
--

CREATE INDEX ix_account_charge__service_account_id ON billing.account_charge USING btree (tenant_id, service_account_id, charge_date);


--
-- Name: ix_bill__service_account_id; Type: INDEX; Schema: billing; Owner: db_owner
--

CREATE INDEX ix_bill__service_account_id ON billing.bill USING btree (tenant_id, service_account_id, bill_date);


--
-- Name: ix_service_account__customer_id; Type: INDEX; Schema: billing; Owner: db_owner
--

CREATE INDEX ix_service_account__customer_id ON billing.service_account USING btree (tenant_id, customer_id);


--
-- Name: ix_service_account__service_connection_id; Type: INDEX; Schema: billing; Owner: db_owner
--

CREATE INDEX ix_service_account__service_connection_id ON billing.service_account USING btree (tenant_id, service_connection_id);


--
-- Name: ix_service_connection__route_id; Type: INDEX; Schema: billing; Owner: db_owner
--

CREATE INDEX ix_service_connection__route_id ON billing.service_connection USING btree (tenant_id, route_id);


--
-- Name: ix_tenant_charge_rate__charge_type_code; Type: INDEX; Schema: billing; Owner: db_owner
--

CREATE INDEX ix_tenant_charge_rate__charge_type_code ON billing.tenant_charge_rate USING btree (charge_type_code);


--
-- Name: uq_service_account__active_connection; Type: INDEX; Schema: billing; Owner: db_owner
--

CREATE UNIQUE INDEX uq_service_account__active_connection ON billing.service_account USING btree (tenant_id, service_connection_id) WHERE ((account_status_code)::text = 'ACTIVE'::text);


--
-- Name: account_charge trg_account_charge__audit; Type: TRIGGER; Schema: billing; Owner: db_owner
--

CREATE TRIGGER trg_account_charge__audit BEFORE INSERT OR UPDATE ON billing.account_charge FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();


--
-- Name: bill trg_bill__audit; Type: TRIGGER; Schema: billing; Owner: db_owner
--

CREATE TRIGGER trg_bill__audit BEFORE INSERT OR UPDATE ON billing.bill FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();


--
-- Name: charge_type trg_charge_type__audit; Type: TRIGGER; Schema: billing; Owner: db_owner
--

CREATE TRIGGER trg_charge_type__audit BEFORE INSERT OR UPDATE ON billing.charge_type FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();


--
-- Name: customer trg_customer__audit; Type: TRIGGER; Schema: billing; Owner: db_owner
--

CREATE TRIGGER trg_customer__audit BEFORE INSERT OR UPDATE ON billing.customer FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();


--
-- Name: route_tbl trg_route_tbl__audit; Type: TRIGGER; Schema: billing; Owner: db_owner
--

CREATE TRIGGER trg_route_tbl__audit BEFORE INSERT OR UPDATE ON billing.route_tbl FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();


--
-- Name: service_account trg_service_account__audit; Type: TRIGGER; Schema: billing; Owner: db_owner
--

CREATE TRIGGER trg_service_account__audit BEFORE INSERT OR UPDATE ON billing.service_account FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();


--
-- Name: service_connection trg_service_connection__audit; Type: TRIGGER; Schema: billing; Owner: db_owner
--

CREATE TRIGGER trg_service_connection__audit BEFORE INSERT OR UPDATE ON billing.service_connection FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();


--
-- Name: tenant trg_tenant__audit; Type: TRIGGER; Schema: billing; Owner: db_owner
--

CREATE TRIGGER trg_tenant__audit BEFORE INSERT OR UPDATE ON billing.tenant FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();


--
-- Name: tenant_charge_rate trg_tenant_charge_rate__audit; Type: TRIGGER; Schema: billing; Owner: db_owner
--

CREATE TRIGGER trg_tenant_charge_rate__audit BEFORE INSERT OR UPDATE ON billing.tenant_charge_rate FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();


--
-- Name: account_charge fk_account_charge__bill; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.account_charge
    ADD CONSTRAINT fk_account_charge__bill FOREIGN KEY (tenant_id, bill_id) REFERENCES billing.bill(tenant_id, bill_id);


--
-- Name: account_charge fk_account_charge__charge_type; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.account_charge
    ADD CONSTRAINT fk_account_charge__charge_type FOREIGN KEY (charge_type_code) REFERENCES billing.charge_type(charge_type_code);


--
-- Name: account_charge fk_account_charge__service_account; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.account_charge
    ADD CONSTRAINT fk_account_charge__service_account FOREIGN KEY (tenant_id, service_account_id) REFERENCES billing.service_account(tenant_id, service_account_id);


--
-- Name: account_charge fk_account_charge__tenant; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.account_charge
    ADD CONSTRAINT fk_account_charge__tenant FOREIGN KEY (tenant_id) REFERENCES billing.tenant(tenant_id);


--
-- Name: bill fk_bill__service_account; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.bill
    ADD CONSTRAINT fk_bill__service_account FOREIGN KEY (tenant_id, service_account_id) REFERENCES billing.service_account(tenant_id, service_account_id);


--
-- Name: bill fk_bill__tenant; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.bill
    ADD CONSTRAINT fk_bill__tenant FOREIGN KEY (tenant_id) REFERENCES billing.tenant(tenant_id);


--
-- Name: customer fk_customer__tenant; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.customer
    ADD CONSTRAINT fk_customer__tenant FOREIGN KEY (tenant_id) REFERENCES billing.tenant(tenant_id);


--
-- Name: route_tbl fk_route_tbl__tenant; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.route_tbl
    ADD CONSTRAINT fk_route_tbl__tenant FOREIGN KEY (tenant_id) REFERENCES billing.tenant(tenant_id);


--
-- Name: service_account fk_service_account__customer; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_account
    ADD CONSTRAINT fk_service_account__customer FOREIGN KEY (tenant_id, customer_id) REFERENCES billing.customer(tenant_id, customer_id);


--
-- Name: service_account fk_service_account__service_connection; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_account
    ADD CONSTRAINT fk_service_account__service_connection FOREIGN KEY (tenant_id, service_connection_id) REFERENCES billing.service_connection(tenant_id, service_connection_id);


--
-- Name: service_account fk_service_account__tenant; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_account
    ADD CONSTRAINT fk_service_account__tenant FOREIGN KEY (tenant_id) REFERENCES billing.tenant(tenant_id);


--
-- Name: service_connection fk_service_connection__route_tbl; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_connection
    ADD CONSTRAINT fk_service_connection__route_tbl FOREIGN KEY (tenant_id, route_id) REFERENCES billing.route_tbl(tenant_id, route_id);


--
-- Name: service_connection fk_service_connection__tenant; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.service_connection
    ADD CONSTRAINT fk_service_connection__tenant FOREIGN KEY (tenant_id) REFERENCES billing.tenant(tenant_id);


--
-- Name: tenant_charge_rate fk_tenant_charge_rate__charge_type; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.tenant_charge_rate
    ADD CONSTRAINT fk_tenant_charge_rate__charge_type FOREIGN KEY (charge_type_code) REFERENCES billing.charge_type(charge_type_code);


--
-- Name: tenant_charge_rate fk_tenant_charge_rate__tenant; Type: FK CONSTRAINT; Schema: billing; Owner: db_owner
--

ALTER TABLE ONLY billing.tenant_charge_rate
    ADD CONSTRAINT fk_tenant_charge_rate__tenant FOREIGN KEY (tenant_id) REFERENCES billing.tenant(tenant_id);


--
-- Name: account_charge; Type: ROW SECURITY; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.account_charge ENABLE ROW LEVEL SECURITY;

--
-- Name: bill; Type: ROW SECURITY; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.bill ENABLE ROW LEVEL SECURITY;

--
-- Name: customer; Type: ROW SECURITY; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.customer ENABLE ROW LEVEL SECURITY;

--
-- Name: route_tbl; Type: ROW SECURITY; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.route_tbl ENABLE ROW LEVEL SECURITY;

--
-- Name: service_account; Type: ROW SECURITY; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.service_account ENABLE ROW LEVEL SECURITY;

--
-- Name: service_connection; Type: ROW SECURITY; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.service_connection ENABLE ROW LEVEL SECURITY;

--
-- Name: tenant_charge_rate; Type: ROW SECURITY; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.tenant_charge_rate ENABLE ROW LEVEL SECURITY;

--
-- Name: account_charge tenant_isolation; Type: POLICY; Schema: billing; Owner: db_owner
--

CREATE POLICY tenant_isolation ON billing.account_charge USING ((tenant_id = (current_setting('app.tenant_id'::text))::bigint)) WITH CHECK ((tenant_id = (current_setting('app.tenant_id'::text))::bigint));


--
-- Name: bill tenant_isolation; Type: POLICY; Schema: billing; Owner: db_owner
--

CREATE POLICY tenant_isolation ON billing.bill USING ((tenant_id = (current_setting('app.tenant_id'::text))::bigint)) WITH CHECK ((tenant_id = (current_setting('app.tenant_id'::text))::bigint));


--
-- Name: customer tenant_isolation; Type: POLICY; Schema: billing; Owner: db_owner
--

CREATE POLICY tenant_isolation ON billing.customer USING ((tenant_id = (current_setting('app.tenant_id'::text))::bigint)) WITH CHECK ((tenant_id = (current_setting('app.tenant_id'::text))::bigint));


--
-- Name: route_tbl tenant_isolation; Type: POLICY; Schema: billing; Owner: db_owner
--

CREATE POLICY tenant_isolation ON billing.route_tbl USING ((tenant_id = (current_setting('app.tenant_id'::text))::bigint)) WITH CHECK ((tenant_id = (current_setting('app.tenant_id'::text))::bigint));


--
-- Name: service_account tenant_isolation; Type: POLICY; Schema: billing; Owner: db_owner
--

CREATE POLICY tenant_isolation ON billing.service_account USING ((tenant_id = (current_setting('app.tenant_id'::text))::bigint)) WITH CHECK ((tenant_id = (current_setting('app.tenant_id'::text))::bigint));


--
-- Name: service_connection tenant_isolation; Type: POLICY; Schema: billing; Owner: db_owner
--

CREATE POLICY tenant_isolation ON billing.service_connection USING ((tenant_id = (current_setting('app.tenant_id'::text))::bigint)) WITH CHECK ((tenant_id = (current_setting('app.tenant_id'::text))::bigint));


--
-- Name: tenant_charge_rate tenant_isolation; Type: POLICY; Schema: billing; Owner: db_owner
--

CREATE POLICY tenant_isolation ON billing.tenant_charge_rate USING ((tenant_id = (current_setting('app.tenant_id'::text))::bigint)) WITH CHECK ((tenant_id = (current_setting('app.tenant_id'::text))::bigint));


--
-- Name: SCHEMA billing; Type: ACL; Schema: -; Owner: db_owner
--

GRANT USAGE ON SCHEMA billing TO app_rw;
GRANT USAGE ON SCHEMA billing TO app_ro;
GRANT USAGE ON SCHEMA billing TO report_ro;


--
-- Name: FUNCTION get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date); Type: ACL; Schema: billing; Owner: db_owner
--

REVOKE ALL ON FUNCTION billing.get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date) FROM PUBLIC;
GRANT ALL ON FUNCTION billing.get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date) TO app_rw;
GRANT ALL ON FUNCTION billing.get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date) TO app_ro;


--
-- Name: FUNCTION set_audit_columns(); Type: ACL; Schema: billing; Owner: db_owner
--

REVOKE ALL ON FUNCTION billing.set_audit_columns() FROM PUBLIC;


--
-- Name: TABLE account_charge; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE billing.account_charge TO app_rw;
GRANT SELECT ON TABLE billing.account_charge TO app_ro;
GRANT SELECT ON TABLE billing.account_charge TO report_ro;


--
-- Name: TABLE bill; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE billing.bill TO app_rw;
GRANT SELECT ON TABLE billing.bill TO app_ro;
GRANT SELECT ON TABLE billing.bill TO report_ro;


--
-- Name: TABLE charge_type; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT ON TABLE billing.charge_type TO app_rw;
GRANT SELECT ON TABLE billing.charge_type TO app_ro;
GRANT SELECT ON TABLE billing.charge_type TO report_ro;


--
-- Name: TABLE customer; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE billing.customer TO app_rw;
GRANT SELECT ON TABLE billing.customer TO app_ro;


--
-- Name: TABLE route_tbl; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE billing.route_tbl TO app_rw;
GRANT SELECT ON TABLE billing.route_tbl TO app_ro;
GRANT SELECT ON TABLE billing.route_tbl TO report_ro;


--
-- Name: TABLE service_account; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE billing.service_account TO app_rw;
GRANT SELECT ON TABLE billing.service_account TO app_ro;
GRANT SELECT ON TABLE billing.service_account TO report_ro;


--
-- Name: TABLE service_connection; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE billing.service_connection TO app_rw;
GRANT SELECT ON TABLE billing.service_connection TO app_ro;
GRANT SELECT ON TABLE billing.service_connection TO report_ro;


--
-- Name: TABLE open_account_v; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT ON TABLE billing.open_account_v TO app_rw;
GRANT SELECT ON TABLE billing.open_account_v TO app_ro;
GRANT SELECT ON TABLE billing.open_account_v TO report_ro;


--
-- Name: TABLE tenant; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT ON TABLE billing.tenant TO app_rw;
GRANT SELECT ON TABLE billing.tenant TO app_ro;
GRANT SELECT ON TABLE billing.tenant TO report_ro;


--
-- Name: TABLE tenant_charge_rate; Type: ACL; Schema: billing; Owner: db_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE billing.tenant_charge_rate TO app_rw;
GRANT SELECT ON TABLE billing.tenant_charge_rate TO app_ro;
GRANT SELECT ON TABLE billing.tenant_charge_rate TO report_ro;


--
-- PostgreSQL database dump complete
--


