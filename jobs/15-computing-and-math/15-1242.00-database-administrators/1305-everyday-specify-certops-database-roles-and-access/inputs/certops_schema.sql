--
-- PostgreSQL database dump
--

-- Dumped from database version 16.11 (Ubuntu 16.11-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.11 (Ubuntu 16.11-0ubuntu0.24.04.1)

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
-- Name: audit; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA audit;

ALTER SCHEMA audit OWNER TO certops_owner;

--
-- Name: SCHEMA audit; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA audit IS 'Change and sign-on logs, written by trigger only. Owner: Data Services';

--
-- Name: candidate; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA candidate;

ALTER SCHEMA candidate OWNER TO certops_owner;

--
-- Name: SCHEMA candidate; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA candidate IS 'People who apply, sit or hold a credential. Owner: Candidate Services';

--
-- Name: conduct; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA conduct;

ALTER SCHEMA conduct OWNER TO certops_owner;

--
-- Name: SCHEMA conduct; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA conduct IS 'Complaints, cases and sanctions. Owner: Legal and Professional Conduct';

--
-- Name: credential; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA credential;

ALTER SCHEMA credential OWNER TO certops_owner;

--
-- Name: SCHEMA credential; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA credential IS 'Certificates, renewals and CE. Owner: Credentialing';

--
-- Name: eligibility; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA eligibility;

ALTER SCHEMA eligibility OWNER TO certops_owner;

--
-- Name: SCHEMA eligibility; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA eligibility IS 'Applications and eligibility decisions. Owner: Eligibility';

--
-- Name: finance; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA finance;

ALTER SCHEMA finance OWNER TO certops_owner;

--
-- Name: SCHEMA finance; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA finance IS 'Fees, invoices, payments and GL batches. Owner: Finance';

--
-- Name: itembank; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA itembank;

ALTER SCHEMA itembank OWNER TO certops_owner;

--
-- Name: SCHEMA itembank; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA itembank IS 'Exam items, keys and forms. Owner: Exam Development';

--
-- Name: ref; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA ref;

ALTER SCHEMA ref OWNER TO certops_owner;

--
-- Name: SCHEMA ref; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA ref IS 'Lookup codes. Owner: Data Services';

--
-- Name: reporting; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA reporting;

ALTER SCHEMA reporting OWNER TO certops_owner;

--
-- Name: SCHEMA reporting; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA reporting IS 'Summary views, no person-level rows. Owner: Data Services';

--
-- Name: scoring; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA scoring;

ALTER SCHEMA scoring OWNER TO certops_owner;

--
-- Name: SCHEMA scoring; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA scoring IS 'Equating, cut scores and results. Owner: Psychometrics';

--
-- Name: testing; Type: SCHEMA; Schema: -; Owner: certops_owner
--

CREATE SCHEMA testing;

ALTER SCHEMA testing OWNER TO certops_owner;

--
-- Name: SCHEMA testing; Type: COMMENT; Schema: -; Owner: certops_owner
--

COMMENT ON SCHEMA testing IS 'Appointments, sessions and responses. Owner: Test Administration';

--
-- Name: log_change(); Type: FUNCTION; Schema: audit; Owner: certops_owner
--

CREATE FUNCTION audit.log_change() RETURNS trigger
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'audit', 'pg_temp'
    AS $$
DECLARE r jsonb;
BEGIN
  r := CASE WHEN TG_OP = 'DELETE' THEN to_jsonb(OLD) ELSE to_jsonb(NEW) END;
  INSERT INTO audit.change_log (changed_by, table_name, operation, row_key)
  VALUES (session_user, TG_TABLE_SCHEMA || '.' || TG_TABLE_NAME, left(TG_OP, 1), r ->> TG_ARGV[0]);
  RETURN NULL;
END $$;

ALTER FUNCTION audit.log_change() OWNER TO certops_owner;

--
-- Name: apply_status(); Type: FUNCTION; Schema: credential; Owner: certops_owner
--

CREATE FUNCTION credential.apply_status() RETURNS trigger
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'credential', 'pg_temp'
    AS $$
BEGIN
  UPDATE credential.certificate SET status_code = NEW.new_status WHERE certificate_id = NEW.certificate_id; RETURN NULL;
END $$;

ALTER FUNCTION credential.apply_status() OWNER TO certops_owner;

--
-- Name: issue_certificate(bigint, character varying); Type: FUNCTION; Schema: credential; Owner: certops_owner
--

CREATE FUNCTION credential.issue_certificate(p_person_id bigint, p_credential_code character varying) RETURNS bigint
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'credential', 'pg_temp'
    AS $$
DECLARE v_no bigint;
BEGIN
  INSERT INTO credential.certificate (person_id, credential_code, issued_on, expires_on)
  SELECT p_person_id, c.credential_code, current_date, (current_date + make_interval(months => c.term_months))::date
    FROM ref.credential_type c WHERE c.credential_code = p_credential_code
  RETURNING certificate_no INTO v_no; RETURN v_no;
END $$;

ALTER FUNCTION credential.issue_certificate(p_person_id bigint, p_credential_code character varying) OWNER TO certops_owner;

--
-- Name: FUNCTION issue_certificate(p_person_id bigint, p_credential_code character varying); Type: COMMENT; Schema: credential; Owner: certops_owner
--

COMMENT ON FUNCTION credential.issue_certificate(p_person_id bigint, p_credential_code character varying) IS 'Issues a certificate after a released pass.';

--
-- Name: post_gl_batch(date); Type: FUNCTION; Schema: finance; Owner: certops_owner
--

CREATE FUNCTION finance.post_gl_batch(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'finance', 'pg_temp'
    AS $$
DECLARE v_id bigint;
BEGIN
  INSERT INTO finance.gl_batch (batch_date, posted_by, total)
  SELECT p_batch_date, session_user, coalesce(sum(amount), 0) FROM finance.payment WHERE paid_on = p_batch_date RETURNING batch_id INTO v_id;
  INSERT INTO finance.gl_line (batch_id, line_no, gl_account, credit)
  SELECT v_id, row_number() OVER (ORDER BY f.gl_account), f.gl_account, sum(p.amount)
    FROM finance.payment p JOIN finance.invoice i USING (invoice_id) JOIN finance.fee_schedule f USING (fee_code)
   WHERE p.paid_on = p_batch_date GROUP BY f.gl_account;
  INSERT INTO finance.gl_line (batch_id, line_no, gl_account, debit)
  SELECT v_id, 0, '1010-00', total FROM finance.gl_batch WHERE batch_id = v_id;
  RETURN v_id;
END $$;

ALTER FUNCTION finance.post_gl_batch(p_batch_date date) OWNER TO certops_owner;

--
-- Name: FUNCTION post_gl_batch(p_batch_date date); Type: COMMENT; Schema: finance; Owner: certops_owner
--

COMMENT ON FUNCTION finance.post_gl_batch(p_batch_date date) IS 'Builds and posts the daily batch for the general ledger';

--
-- Name: refresh_marts(); Type: FUNCTION; Schema: reporting; Owner: certops_owner
--

CREATE FUNCTION reporting.refresh_marts() RETURNS void
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'reporting', 'pg_temp'
    AS $$
BEGIN
  REFRESH MATERIALIZED VIEW reporting.mv_exam_pass_rate; REFRESH MATERIALIZED VIEW reporting.mv_renewal_forecast;
  INSERT INTO reporting.refresh_log (refreshed_by) VALUES (session_user);
END $$;

ALTER FUNCTION reporting.refresh_marts() OWNER TO certops_owner;

--
-- Name: release_scores(character varying); Type: FUNCTION; Schema: scoring; Owner: certops_owner
--

CREATE FUNCTION scoring.release_scores(p_form_label character varying) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'scoring', 'pg_temp'
    AS $$
DECLARE n int;
BEGIN
  UPDATE scoring.score_result r SET released_at = now() FROM testing.exam_session s
   WHERE s.session_id = r.session_id AND s.form_label = p_form_label AND r.released_at IS NULL
     AND NOT EXISTS (SELECT 1 FROM scoring.score_hold h WHERE h.session_id = r.session_id AND h.lifted_on IS NULL);
  GET DIAGNOSTICS n = ROW_COUNT; RETURN n;
END $$;

ALTER FUNCTION scoring.release_scores(p_form_label character varying) OWNER TO certops_owner;

--
-- Name: FUNCTION release_scores(p_form_label character varying); Type: COMMENT; Schema: scoring; Owner: certops_owner
--

COMMENT ON FUNCTION scoring.release_scores(p_form_label character varying) IS 'Makes results visible to candidates in the portal. Skips sessions on hold.';

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: change_log; Type: TABLE; Schema: audit; Owner: certops_owner
--

CREATE TABLE audit.change_log (
    change_id bigint NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    changed_by name NOT NULL,
    table_name text NOT NULL,
    operation character(1) NOT NULL,
    row_key text
);

ALTER TABLE audit.change_log OWNER TO certops_owner;

--
-- Name: change_log_change_id_seq; Type: SEQUENCE; Schema: audit; Owner: certops_owner
--

ALTER TABLE audit.change_log ALTER COLUMN change_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME audit.change_log_change_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: export_log; Type: TABLE; Schema: audit; Owner: certops_owner
--

CREATE TABLE audit.export_log (
    export_id bigint NOT NULL,
    login_name name NOT NULL,
    exported_at timestamp with time zone NOT NULL,
    object_name text NOT NULL,
    row_count bigint
);

ALTER TABLE audit.export_log OWNER TO certops_owner;

--
-- Name: export_log_export_id_seq; Type: SEQUENCE; Schema: audit; Owner: certops_owner
--

ALTER TABLE audit.export_log ALTER COLUMN export_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME audit.export_log_export_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: login_event; Type: TABLE; Schema: audit; Owner: certops_owner
--

CREATE TABLE audit.login_event (
    event_id bigint NOT NULL,
    login_name name NOT NULL,
    event_at timestamp with time zone NOT NULL,
    client_addr inet,
    outcome character varying(10) NOT NULL
);

ALTER TABLE audit.login_event OWNER TO certops_owner;

--
-- Name: login_event_event_id_seq; Type: SEQUENCE; Schema: audit; Owner: certops_owner
--

ALTER TABLE audit.login_event ALTER COLUMN event_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME audit.login_event_event_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: accommodation_document; Type: TABLE; Schema: candidate; Owner: certops_owner
--

CREATE TABLE candidate.accommodation_document (
    document_id bigint NOT NULL,
    request_id bigint NOT NULL,
    provider_name text,
    received_on date NOT NULL,
    scan_ref text NOT NULL
);

ALTER TABLE candidate.accommodation_document OWNER TO certops_owner;

--
-- Name: accommodation_document_document_id_seq; Type: SEQUENCE; Schema: candidate; Owner: certops_owner
--

ALTER TABLE candidate.accommodation_document ALTER COLUMN document_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME candidate.accommodation_document_document_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: accommodation_request; Type: TABLE; Schema: candidate; Owner: certops_owner
--

CREATE TABLE candidate.accommodation_request (
    request_id bigint NOT NULL,
    person_id bigint NOT NULL,
    condition_summary text NOT NULL,
    adjustment_requested text NOT NULL,
    decision character varying(12),
    decided_on date,
    extra_minutes integer,
    separate_room boolean DEFAULT false NOT NULL
);

ALTER TABLE candidate.accommodation_request OWNER TO certops_owner;

--
-- Name: accommodation_request_request_id_seq; Type: SEQUENCE; Schema: candidate; Owner: certops_owner
--

ALTER TABLE candidate.accommodation_request ALTER COLUMN request_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME candidate.accommodation_request_request_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: address; Type: TABLE; Schema: candidate; Owner: certops_owner
--

CREATE TABLE candidate.address (
    address_id bigint NOT NULL,
    person_id bigint NOT NULL,
    address_type character varying(8) DEFAULT 'HOME'::character varying NOT NULL,
    line1 text NOT NULL,
    line2 text,
    city text NOT NULL,
    region_code character(5),
    postal_code character varying(12),
    is_current boolean DEFAULT true NOT NULL
);

ALTER TABLE candidate.address OWNER TO certops_owner;

--
-- Name: address_address_id_seq; Type: SEQUENCE; Schema: candidate; Owner: certops_owner
--

ALTER TABLE candidate.address ALTER COLUMN address_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME candidate.address_address_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: candidate_no_seq; Type: SEQUENCE; Schema: candidate; Owner: certops_owner
--

CREATE SEQUENCE candidate.candidate_no_seq
    START WITH 200000
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE candidate.candidate_no_seq OWNER TO certops_owner;

--
-- Name: contact_log; Type: TABLE; Schema: candidate; Owner: certops_owner
--

CREATE TABLE candidate.contact_log (
    contact_id bigint NOT NULL,
    person_id bigint NOT NULL,
    contact_at timestamp with time zone DEFAULT now() NOT NULL,
    channel character varying(8) NOT NULL,
    subject text NOT NULL,
    note text,
    taken_by name DEFAULT SESSION_USER NOT NULL
);

ALTER TABLE candidate.contact_log OWNER TO certops_owner;

--
-- Name: contact_log_contact_id_seq; Type: SEQUENCE; Schema: candidate; Owner: certops_owner
--

ALTER TABLE candidate.contact_log ALTER COLUMN contact_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME candidate.contact_log_contact_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: identity_document; Type: TABLE; Schema: candidate; Owner: certops_owner
--

CREATE TABLE candidate.identity_document (
    document_id bigint NOT NULL,
    person_id bigint NOT NULL,
    document_type character varying(12) NOT NULL,
    document_number text NOT NULL,
    issuing_region character(5),
    expires_on date,
    scan_ref text
);

ALTER TABLE candidate.identity_document OWNER TO certops_owner;

--
-- Name: identity_document_document_id_seq; Type: SEQUENCE; Schema: candidate; Owner: certops_owner
--

ALTER TABLE candidate.identity_document ALTER COLUMN document_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME candidate.identity_document_document_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: name_change; Type: TABLE; Schema: candidate; Owner: certops_owner
--

CREATE TABLE candidate.name_change (
    name_change_id bigint NOT NULL,
    person_id bigint NOT NULL,
    old_last_name text NOT NULL,
    new_last_name text NOT NULL,
    old_first_name text,
    new_first_name text,
    reason_code character varying(12),
    effective_on date NOT NULL
);

ALTER TABLE candidate.name_change OWNER TO certops_owner;

--
-- Name: name_change_name_change_id_seq; Type: SEQUENCE; Schema: candidate; Owner: certops_owner
--

ALTER TABLE candidate.name_change ALTER COLUMN name_change_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME candidate.name_change_name_change_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: person; Type: TABLE; Schema: candidate; Owner: certops_owner
--

CREATE TABLE candidate.person (
    person_id bigint NOT NULL,
    candidate_no character varying(10) DEFAULT ('C'::text || nextval('candidate.candidate_no_seq'::regclass)),
    last_name text NOT NULL,
    first_name text NOT NULL,
    middle_name text,
    email text NOT NULL,
    phone character varying(24),
    date_of_birth date,
    ssn_last4 character(4),
    employer_name text,
    portal_user_id uuid,
    status_code character varying(12) DEFAULT 'ACTIVE'::character varying NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);

ALTER TABLE candidate.person OWNER TO certops_owner;

--
-- Name: COLUMN person.date_of_birth; Type: COMMENT; Schema: candidate; Owner: certops_owner
--

COMMENT ON COLUMN candidate.person.date_of_birth IS 'Captured by the portal with the first application';

--
-- Name: COLUMN person.ssn_last4; Type: COMMENT; Schema: candidate; Owner: certops_owner
--

COMMENT ON COLUMN candidate.person.ssn_last4 IS 'Captured by the portal with the first application';

--
-- Name: person_person_id_seq; Type: SEQUENCE; Schema: candidate; Owner: certops_owner
--

ALTER TABLE candidate.person ALTER COLUMN person_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME candidate.person_person_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: case_no_seq; Type: SEQUENCE; Schema: conduct; Owner: certops_owner
--

CREATE SEQUENCE conduct.case_no_seq
    START WITH 1180
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE conduct.case_no_seq OWNER TO certops_owner;

--
-- Name: case_file; Type: TABLE; Schema: conduct; Owner: certops_owner
--

CREATE TABLE conduct.case_file (
    case_id bigint NOT NULL,
    case_no bigint DEFAULT nextval('conduct.case_no_seq'::regclass) NOT NULL,
    complaint_id bigint NOT NULL,
    investigator name NOT NULL,
    opened_on date NOT NULL,
    closed_on date,
    finding character varying(12)
);

ALTER TABLE conduct.case_file OWNER TO certops_owner;

--
-- Name: case_file_case_id_seq; Type: SEQUENCE; Schema: conduct; Owner: certops_owner
--

ALTER TABLE conduct.case_file ALTER COLUMN case_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME conduct.case_file_case_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: case_note; Type: TABLE; Schema: conduct; Owner: certops_owner
--

CREATE TABLE conduct.case_note (
    note_id bigint NOT NULL,
    case_id bigint NOT NULL,
    written_by name DEFAULT SESSION_USER NOT NULL,
    written_at timestamp with time zone DEFAULT now() NOT NULL,
    note text NOT NULL
);

ALTER TABLE conduct.case_note OWNER TO certops_owner;

--
-- Name: case_note_note_id_seq; Type: SEQUENCE; Schema: conduct; Owner: certops_owner
--

ALTER TABLE conduct.case_note ALTER COLUMN note_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME conduct.case_note_note_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: complaint_no_seq; Type: SEQUENCE; Schema: conduct; Owner: certops_owner
--

CREATE SEQUENCE conduct.complaint_no_seq
    START WITH 2601
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE conduct.complaint_no_seq OWNER TO certops_owner;

--
-- Name: complaint; Type: TABLE; Schema: conduct; Owner: certops_owner
--

CREATE TABLE conduct.complaint (
    complaint_id bigint NOT NULL,
    complaint_no bigint DEFAULT nextval('conduct.complaint_no_seq'::regclass) NOT NULL,
    about_person_id bigint,
    source character varying(12) NOT NULL,
    received_on date NOT NULL,
    allegation text NOT NULL,
    status_code character varying(12) DEFAULT 'NEW'::character varying NOT NULL
);

ALTER TABLE conduct.complaint OWNER TO certops_owner;

--
-- Name: complaint_complaint_id_seq; Type: SEQUENCE; Schema: conduct; Owner: certops_owner
--

ALTER TABLE conduct.complaint ALTER COLUMN complaint_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME conduct.complaint_complaint_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: counsel_note; Type: TABLE; Schema: conduct; Owner: certops_owner
--

CREATE TABLE conduct.counsel_note (
    counsel_note_id bigint NOT NULL,
    case_id bigint NOT NULL,
    written_at timestamp with time zone DEFAULT now() NOT NULL,
    advice text NOT NULL
);

ALTER TABLE conduct.counsel_note OWNER TO certops_owner;

--
-- Name: TABLE counsel_note; Type: COMMENT; Schema: conduct; Owner: certops_owner
--

COMMENT ON TABLE conduct.counsel_note IS 'Attorney-client privileged';

--
-- Name: counsel_note_counsel_note_id_seq; Type: SEQUENCE; Schema: conduct; Owner: certops_owner
--

ALTER TABLE conduct.counsel_note ALTER COLUMN counsel_note_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME conduct.counsel_note_counsel_note_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: panel_assignment; Type: TABLE; Schema: conduct; Owner: certops_owner
--

CREATE TABLE conduct.panel_assignment (
    assignment_id bigint NOT NULL,
    case_id bigint NOT NULL,
    panelist_name text NOT NULL,
    hearing_on date,
    recused boolean DEFAULT false NOT NULL
);

ALTER TABLE conduct.panel_assignment OWNER TO certops_owner;

--
-- Name: panel_assignment_assignment_id_seq; Type: SEQUENCE; Schema: conduct; Owner: certops_owner
--

ALTER TABLE conduct.panel_assignment ALTER COLUMN assignment_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME conduct.panel_assignment_assignment_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: sanction; Type: TABLE; Schema: conduct; Owner: certops_owner
--

CREATE TABLE conduct.sanction (
    sanction_id bigint NOT NULL,
    case_id bigint NOT NULL,
    certificate_id bigint,
    sanction_type character varying(12) NOT NULL,
    starts_on date NOT NULL,
    ends_on date,
    published boolean DEFAULT false NOT NULL
);

ALTER TABLE conduct.sanction OWNER TO certops_owner;

--
-- Name: sanction_sanction_id_seq; Type: SEQUENCE; Schema: conduct; Owner: certops_owner
--

ALTER TABLE conduct.sanction ALTER COLUMN sanction_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME conduct.sanction_sanction_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: ce_credit; Type: TABLE; Schema: credential; Owner: certops_owner
--

CREATE TABLE credential.ce_credit (
    credit_id bigint NOT NULL,
    renewal_id bigint NOT NULL,
    provider_name text NOT NULL,
    activity_title text NOT NULL,
    hours numeric(5,1) NOT NULL,
    completed_on date NOT NULL,
    accepted boolean
);

ALTER TABLE credential.ce_credit OWNER TO certops_owner;

--
-- Name: ce_credit_credit_id_seq; Type: SEQUENCE; Schema: credential; Owner: certops_owner
--

ALTER TABLE credential.ce_credit ALTER COLUMN credit_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME credential.ce_credit_credit_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: certificate_no_seq; Type: SEQUENCE; Schema: credential; Owner: certops_owner
--

CREATE SEQUENCE credential.certificate_no_seq
    START WITH 88000
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE credential.certificate_no_seq OWNER TO certops_owner;

--
-- Name: certificate; Type: TABLE; Schema: credential; Owner: certops_owner
--

CREATE TABLE credential.certificate (
    certificate_id bigint NOT NULL,
    certificate_no bigint DEFAULT nextval('credential.certificate_no_seq'::regclass) NOT NULL,
    person_id bigint NOT NULL,
    credential_code character varying(8) NOT NULL,
    issued_on date NOT NULL,
    expires_on date NOT NULL,
    status_code character varying(12) DEFAULT 'ACTIVE'::character varying NOT NULL
);

ALTER TABLE credential.certificate OWNER TO certops_owner;

--
-- Name: certificate_certificate_id_seq; Type: SEQUENCE; Schema: credential; Owner: certops_owner
--

ALTER TABLE credential.certificate ALTER COLUMN certificate_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME credential.certificate_certificate_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: credential_type; Type: TABLE; Schema: ref; Owner: certops_owner
--

CREATE TABLE ref.credential_type (
    credential_code character varying(8) NOT NULL,
    title text NOT NULL,
    term_months integer NOT NULL,
    ce_hours_required numeric(5,1) NOT NULL
);

ALTER TABLE ref.credential_type OWNER TO certops_owner;

--
-- Name: public_registry; Type: VIEW; Schema: credential; Owner: certops_owner
--

CREATE VIEW credential.public_registry AS
 SELECT c.certificate_no,
    p.last_name,
    p.first_name,
    t.title AS credential,
    c.status_code,
    c.issued_on,
    c.expires_on
   FROM ((credential.certificate c
     JOIN candidate.person p USING (person_id))
     JOIN ref.credential_type t USING (credential_code));

ALTER VIEW credential.public_registry OWNER TO certops_owner;

--
-- Name: VIEW public_registry; Type: COMMENT; Schema: credential; Owner: certops_owner
--

COMMENT ON VIEW credential.public_registry IS 'Feeds the Verify a Credential page on the website';

--
-- Name: renewal; Type: TABLE; Schema: credential; Owner: certops_owner
--

CREATE TABLE credential.renewal (
    renewal_id bigint NOT NULL,
    certificate_id bigint NOT NULL,
    cycle_ends date NOT NULL,
    submitted_on date,
    fee_invoice_no bigint,
    status_code character varying(12) DEFAULT 'OPEN'::character varying NOT NULL
);

ALTER TABLE credential.renewal OWNER TO certops_owner;

--
-- Name: renewal_renewal_id_seq; Type: SEQUENCE; Schema: credential; Owner: certops_owner
--

ALTER TABLE credential.renewal ALTER COLUMN renewal_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME credential.renewal_renewal_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: status_history; Type: TABLE; Schema: credential; Owner: certops_owner
--

CREATE TABLE credential.status_history (
    history_id bigint NOT NULL,
    certificate_id bigint NOT NULL,
    new_status character varying(12) NOT NULL,
    reason_code character varying(12),
    effective_on date NOT NULL,
    entered_by name DEFAULT SESSION_USER NOT NULL
);

ALTER TABLE credential.status_history OWNER TO certops_owner;

--
-- Name: status_history_history_id_seq; Type: SEQUENCE; Schema: credential; Owner: certops_owner
--

ALTER TABLE credential.status_history ALTER COLUMN history_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME credential.status_history_history_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: application_no_seq; Type: SEQUENCE; Schema: eligibility; Owner: certops_owner
--

CREATE SEQUENCE eligibility.application_no_seq
    START WITH 2600001
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE eligibility.application_no_seq OWNER TO certops_owner;

--
-- Name: application; Type: TABLE; Schema: eligibility; Owner: certops_owner
--

CREATE TABLE eligibility.application (
    application_id bigint NOT NULL,
    application_no bigint DEFAULT nextval('eligibility.application_no_seq'::regclass) NOT NULL,
    person_id bigint NOT NULL,
    credential_code character varying(8) NOT NULL,
    route character varying(12) NOT NULL,
    submitted_at timestamp with time zone,
    status_code character varying(12) DEFAULT 'DRAFT'::character varying NOT NULL
);

ALTER TABLE eligibility.application OWNER TO certops_owner;

--
-- Name: application_application_id_seq; Type: SEQUENCE; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE eligibility.application ALTER COLUMN application_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME eligibility.application_application_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: audit_selection; Type: TABLE; Schema: eligibility; Owner: certops_owner
--

CREATE TABLE eligibility.audit_selection (
    selection_id bigint NOT NULL,
    application_id bigint NOT NULL,
    selected_on date NOT NULL,
    documents_due date,
    outcome character varying(12)
);

ALTER TABLE eligibility.audit_selection OWNER TO certops_owner;

--
-- Name: audit_selection_selection_id_seq; Type: SEQUENCE; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE eligibility.audit_selection ALTER COLUMN selection_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME eligibility.audit_selection_selection_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: education_record; Type: TABLE; Schema: eligibility; Owner: certops_owner
--

CREATE TABLE eligibility.education_record (
    education_id bigint NOT NULL,
    application_id bigint NOT NULL,
    school_name text NOT NULL,
    program_name text,
    completed_on date,
    verified boolean DEFAULT false NOT NULL
);

ALTER TABLE eligibility.education_record OWNER TO certops_owner;

--
-- Name: education_record_education_id_seq; Type: SEQUENCE; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE eligibility.education_record ALTER COLUMN education_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME eligibility.education_record_education_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: eligibility_review; Type: TABLE; Schema: eligibility; Owner: certops_owner
--

CREATE TABLE eligibility.eligibility_review (
    review_id bigint NOT NULL,
    application_id bigint NOT NULL,
    reviewer name DEFAULT SESSION_USER NOT NULL,
    decision character varying(12),
    reason_code character varying(12),
    reviewed_at timestamp with time zone,
    note text
);

ALTER TABLE eligibility.eligibility_review OWNER TO certops_owner;

--
-- Name: eligibility_review_review_id_seq; Type: SEQUENCE; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE eligibility.eligibility_review ALTER COLUMN review_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME eligibility.eligibility_review_review_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: exam_authorization; Type: TABLE; Schema: eligibility; Owner: certops_owner
--

CREATE TABLE eligibility.exam_authorization (
    authorization_id bigint NOT NULL,
    application_id bigint NOT NULL,
    exam_code character varying(8) NOT NULL,
    window_opens date NOT NULL,
    window_closes date NOT NULL,
    attempts_allowed integer DEFAULT 1 NOT NULL
);

ALTER TABLE eligibility.exam_authorization OWNER TO certops_owner;

--
-- Name: exam_authorization_authorization_id_seq; Type: SEQUENCE; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE eligibility.exam_authorization ALTER COLUMN authorization_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME eligibility.exam_authorization_authorization_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: work_experience; Type: TABLE; Schema: eligibility; Owner: certops_owner
--

CREATE TABLE eligibility.work_experience (
    experience_id bigint NOT NULL,
    application_id bigint NOT NULL,
    facility_name text NOT NULL,
    supervisor_name text,
    hours_claimed integer NOT NULL,
    hours_accepted integer
);

ALTER TABLE eligibility.work_experience OWNER TO certops_owner;

--
-- Name: work_experience_experience_id_seq; Type: SEQUENCE; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE eligibility.work_experience ALTER COLUMN experience_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME eligibility.work_experience_experience_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: fee_schedule; Type: TABLE; Schema: finance; Owner: certops_owner
--

CREATE TABLE finance.fee_schedule (
    fee_code character varying(10) NOT NULL,
    description text NOT NULL,
    amount numeric(9,2) NOT NULL,
    gl_account character varying(12) NOT NULL,
    effective_on date NOT NULL
);

ALTER TABLE finance.fee_schedule OWNER TO certops_owner;

--
-- Name: gl_batch; Type: TABLE; Schema: finance; Owner: certops_owner
--

CREATE TABLE finance.gl_batch (
    batch_id bigint NOT NULL,
    batch_date date NOT NULL,
    posted_by name NOT NULL,
    posted_at timestamp with time zone DEFAULT now() NOT NULL,
    total numeric(11,2) NOT NULL
);

ALTER TABLE finance.gl_batch OWNER TO certops_owner;

--
-- Name: gl_batch_batch_id_seq; Type: SEQUENCE; Schema: finance; Owner: certops_owner
--

ALTER TABLE finance.gl_batch ALTER COLUMN batch_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME finance.gl_batch_batch_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: gl_line; Type: TABLE; Schema: finance; Owner: certops_owner
--

CREATE TABLE finance.gl_line (
    batch_id bigint NOT NULL,
    line_no integer NOT NULL,
    gl_account character varying(12) NOT NULL,
    debit numeric(11,2) DEFAULT 0 NOT NULL,
    credit numeric(11,2) DEFAULT 0 NOT NULL
);

ALTER TABLE finance.gl_line OWNER TO certops_owner;

--
-- Name: invoice_no_seq; Type: SEQUENCE; Schema: finance; Owner: certops_owner
--

CREATE SEQUENCE finance.invoice_no_seq
    START WITH 510000
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE finance.invoice_no_seq OWNER TO certops_owner;

--
-- Name: invoice; Type: TABLE; Schema: finance; Owner: certops_owner
--

CREATE TABLE finance.invoice (
    invoice_id bigint NOT NULL,
    invoice_no bigint DEFAULT nextval('finance.invoice_no_seq'::regclass) NOT NULL,
    person_id bigint NOT NULL,
    fee_code character varying(10) NOT NULL,
    amount numeric(9,2) NOT NULL,
    invoiced_on date NOT NULL,
    status_code character varying(12) DEFAULT 'OPEN'::character varying NOT NULL
);

ALTER TABLE finance.invoice OWNER TO certops_owner;

--
-- Name: invoice_invoice_id_seq; Type: SEQUENCE; Schema: finance; Owner: certops_owner
--

ALTER TABLE finance.invoice ALTER COLUMN invoice_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME finance.invoice_invoice_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: receipt_no_seq; Type: SEQUENCE; Schema: finance; Owner: certops_owner
--

CREATE SEQUENCE finance.receipt_no_seq
    START WITH 730000
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE finance.receipt_no_seq OWNER TO certops_owner;

--
-- Name: payment; Type: TABLE; Schema: finance; Owner: certops_owner
--

CREATE TABLE finance.payment (
    payment_id bigint NOT NULL,
    receipt_no bigint DEFAULT nextval('finance.receipt_no_seq'::regclass) NOT NULL,
    invoice_id bigint NOT NULL,
    paid_on date NOT NULL,
    method character varying(8) NOT NULL,
    amount numeric(9,2) NOT NULL,
    processor_token text,
    bank_last4 character(4)
);

ALTER TABLE finance.payment OWNER TO certops_owner;

--
-- Name: payment_payment_id_seq; Type: SEQUENCE; Schema: finance; Owner: certops_owner
--

ALTER TABLE finance.payment ALTER COLUMN payment_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME finance.payment_payment_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: refund_no_seq; Type: SEQUENCE; Schema: finance; Owner: certops_owner
--

CREATE SEQUENCE finance.refund_no_seq
    START WITH 9400
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE finance.refund_no_seq OWNER TO certops_owner;

--
-- Name: refund; Type: TABLE; Schema: finance; Owner: certops_owner
--

CREATE TABLE finance.refund (
    refund_id bigint NOT NULL,
    refund_no bigint DEFAULT nextval('finance.refund_no_seq'::regclass) NOT NULL,
    payment_id bigint NOT NULL,
    amount numeric(9,2) NOT NULL,
    reason_code character varying(12),
    refunded_on date NOT NULL
);

ALTER TABLE finance.refund OWNER TO certops_owner;

--
-- Name: refund_refund_id_seq; Type: SEQUENCE; Schema: finance; Owner: certops_owner
--

ALTER TABLE finance.refund ALTER COLUMN refund_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME finance.refund_refund_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: blueprint; Type: TABLE; Schema: itembank; Owner: certops_owner
--

CREATE TABLE itembank.blueprint (
    blueprint_id bigint NOT NULL,
    exam_code character varying(8) NOT NULL,
    domain_code character varying(6) NOT NULL,
    domain_title text NOT NULL,
    weight_pct numeric(5,2) NOT NULL,
    effective_on date NOT NULL
);

ALTER TABLE itembank.blueprint OWNER TO certops_owner;

--
-- Name: blueprint_blueprint_id_seq; Type: SEQUENCE; Schema: itembank; Owner: certops_owner
--

ALTER TABLE itembank.blueprint ALTER COLUMN blueprint_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME itembank.blueprint_blueprint_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: form; Type: TABLE; Schema: itembank; Owner: certops_owner
--

CREATE TABLE itembank.form (
    form_id bigint NOT NULL,
    exam_code character varying(8) NOT NULL,
    form_label character varying(12) NOT NULL,
    published_on date,
    retired_on date
);

ALTER TABLE itembank.form OWNER TO certops_owner;

--
-- Name: form_form_id_seq; Type: SEQUENCE; Schema: itembank; Owner: certops_owner
--

ALTER TABLE itembank.form ALTER COLUMN form_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME itembank.form_form_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: form_item; Type: TABLE; Schema: itembank; Owner: certops_owner
--

CREATE TABLE itembank.form_item (
    form_id bigint NOT NULL,
    "position" integer NOT NULL,
    item_id bigint NOT NULL,
    is_scored boolean DEFAULT true NOT NULL
);

ALTER TABLE itembank.form_item OWNER TO certops_owner;

--
-- Name: item_no_seq; Type: SEQUENCE; Schema: itembank; Owner: certops_owner
--

CREATE SEQUENCE itembank.item_no_seq
    START WITH 14500
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE itembank.item_no_seq OWNER TO certops_owner;

--
-- Name: item; Type: TABLE; Schema: itembank; Owner: certops_owner
--

CREATE TABLE itembank.item (
    item_id bigint NOT NULL,
    item_no bigint DEFAULT nextval('itembank.item_no_seq'::regclass) NOT NULL,
    blueprint_id bigint NOT NULL,
    reference_id bigint,
    stem text NOT NULL,
    key_rationale text,
    status_code character varying(12) DEFAULT 'DRAFT'::character varying NOT NULL,
    exposure_count integer DEFAULT 0 NOT NULL
);

ALTER TABLE itembank.item OWNER TO certops_owner;

--
-- Name: item_item_id_seq; Type: SEQUENCE; Schema: itembank; Owner: certops_owner
--

ALTER TABLE itembank.item ALTER COLUMN item_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME itembank.item_item_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: item_option; Type: TABLE; Schema: itembank; Owner: certops_owner
--

CREATE TABLE itembank.item_option (
    option_id bigint NOT NULL,
    item_id bigint NOT NULL,
    option_label character(1) NOT NULL,
    option_text text NOT NULL,
    is_key boolean DEFAULT false NOT NULL
);

ALTER TABLE itembank.item_option OWNER TO certops_owner;

--
-- Name: item_option_option_id_seq; Type: SEQUENCE; Schema: itembank; Owner: certops_owner
--

ALTER TABLE itembank.item_option ALTER COLUMN option_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME itembank.item_option_option_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: item_review; Type: TABLE; Schema: itembank; Owner: certops_owner
--

CREATE TABLE itembank.item_review (
    review_id bigint NOT NULL,
    item_id bigint NOT NULL,
    review_stage character varying(12) NOT NULL,
    reviewer name DEFAULT SESSION_USER NOT NULL,
    comment text,
    reviewed_on date DEFAULT CURRENT_DATE NOT NULL
);

ALTER TABLE itembank.item_review OWNER TO certops_owner;

--
-- Name: item_review_review_id_seq; Type: SEQUENCE; Schema: itembank; Owner: certops_owner
--

ALTER TABLE itembank.item_review ALTER COLUMN review_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME itembank.item_review_review_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: item_stat; Type: TABLE; Schema: itembank; Owner: certops_owner
--

CREATE TABLE itembank.item_stat (
    stat_id bigint NOT NULL,
    item_id bigint NOT NULL,
    window_label character varying(12) NOT NULL,
    n_seen integer NOT NULL,
    p_value numeric(4,3),
    point_biserial numeric(4,3),
    irt_b numeric(6,3)
);

ALTER TABLE itembank.item_stat OWNER TO certops_owner;

--
-- Name: item_stat_stat_id_seq; Type: SEQUENCE; Schema: itembank; Owner: certops_owner
--

ALTER TABLE itembank.item_stat ALTER COLUMN stat_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME itembank.item_stat_stat_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: reference_source; Type: TABLE; Schema: itembank; Owner: certops_owner
--

CREATE TABLE itembank.reference_source (
    reference_id bigint NOT NULL,
    citation text NOT NULL,
    edition text,
    retired boolean DEFAULT false NOT NULL
);

ALTER TABLE itembank.reference_source OWNER TO certops_owner;

--
-- Name: reference_source_reference_id_seq; Type: SEQUENCE; Schema: itembank; Owner: certops_owner
--

ALTER TABLE itembank.reference_source ALTER COLUMN reference_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME itembank.reference_source_reference_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: country_region; Type: TABLE; Schema: ref; Owner: certops_owner
--

CREATE TABLE ref.country_region (
    region_code character(5) NOT NULL,
    country_name text NOT NULL,
    region_name text
);

ALTER TABLE ref.country_region OWNER TO certops_owner;

--
-- Name: exam_type; Type: TABLE; Schema: ref; Owner: certops_owner
--

CREATE TABLE ref.exam_type (
    exam_code character varying(8) NOT NULL,
    credential_code character varying(8) NOT NULL,
    title text NOT NULL,
    minutes_allowed integer NOT NULL
);

ALTER TABLE ref.exam_type OWNER TO certops_owner;

--
-- Name: reason_code; Type: TABLE; Schema: ref; Owner: certops_owner
--

CREATE TABLE ref.reason_code (
    reason_code character varying(12) NOT NULL,
    domain character varying(20) NOT NULL,
    label text NOT NULL
);

ALTER TABLE ref.reason_code OWNER TO certops_owner;

--
-- Name: status_code; Type: TABLE; Schema: ref; Owner: certops_owner
--

CREATE TABLE ref.status_code (
    domain character varying(20) NOT NULL,
    status_code character varying(12) NOT NULL,
    label text NOT NULL,
    is_active boolean DEFAULT true NOT NULL
);

ALTER TABLE ref.status_code OWNER TO certops_owner;

--
-- Name: score_result; Type: TABLE; Schema: scoring; Owner: certops_owner
--

CREATE TABLE scoring.score_result (
    result_id bigint NOT NULL,
    session_id bigint NOT NULL,
    person_id bigint NOT NULL,
    raw_score integer NOT NULL,
    scaled_score integer NOT NULL,
    passed boolean NOT NULL,
    released_at timestamp with time zone
);

ALTER TABLE scoring.score_result OWNER TO certops_owner;

--
-- Name: exam_session; Type: TABLE; Schema: testing; Owner: certops_owner
--

CREATE TABLE testing.exam_session (
    session_id bigint NOT NULL,
    appointment_id bigint NOT NULL,
    form_label character varying(12) NOT NULL,
    checked_in_at timestamp with time zone,
    ended_at timestamp with time zone,
    proctor_ref text
);

ALTER TABLE testing.exam_session OWNER TO certops_owner;

--
-- Name: mv_exam_pass_rate; Type: MATERIALIZED VIEW; Schema: reporting; Owner: certops_owner
--

CREATE MATERIALIZED VIEW reporting.mv_exam_pass_rate AS
 SELECT s.form_label,
    (date_trunc('month'::text, s.ended_at))::date AS month,
    count(*) AS sat,
    count(*) FILTER (WHERE r.passed) AS passed
   FROM (scoring.score_result r
     JOIN testing.exam_session s USING (session_id))
  WHERE (r.released_at IS NOT NULL)
  GROUP BY s.form_label, ((date_trunc('month'::text, s.ended_at))::date)
  WITH NO DATA;

ALTER MATERIALIZED VIEW reporting.mv_exam_pass_rate OWNER TO certops_owner;

--
-- Name: mv_renewal_forecast; Type: MATERIALIZED VIEW; Schema: reporting; Owner: certops_owner
--

CREATE MATERIALIZED VIEW reporting.mv_renewal_forecast AS
 SELECT (date_trunc('month'::text, (cycle_ends)::timestamp with time zone))::date AS cycle_month,
    status_code,
    count(*) AS renewals
   FROM credential.renewal
  GROUP BY ((date_trunc('month'::text, (cycle_ends)::timestamp with time zone))::date), status_code
  WITH NO DATA;

ALTER MATERIALIZED VIEW reporting.mv_renewal_forecast OWNER TO certops_owner;

--
-- Name: refresh_log; Type: TABLE; Schema: reporting; Owner: certops_owner
--

CREATE TABLE reporting.refresh_log (
    refresh_id bigint NOT NULL,
    refreshed_at timestamp with time zone DEFAULT now() NOT NULL,
    refreshed_by name NOT NULL
);

ALTER TABLE reporting.refresh_log OWNER TO certops_owner;

--
-- Name: refresh_log_refresh_id_seq; Type: SEQUENCE; Schema: reporting; Owner: certops_owner
--

ALTER TABLE reporting.refresh_log ALTER COLUMN refresh_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME reporting.refresh_log_refresh_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: v_application_volume; Type: VIEW; Schema: reporting; Owner: certops_owner
--

CREATE VIEW reporting.v_application_volume AS
 SELECT (date_trunc('month'::text, submitted_at))::date AS month,
    credential_code,
    route,
    count(*) AS applications
   FROM eligibility.application
  WHERE (submitted_at IS NOT NULL)
  GROUP BY ((date_trunc('month'::text, submitted_at))::date), credential_code, route;

ALTER VIEW reporting.v_application_volume OWNER TO certops_owner;

--
-- Name: appointment; Type: TABLE; Schema: testing; Owner: certops_owner
--

CREATE TABLE testing.appointment (
    appointment_id bigint NOT NULL,
    authorization_id bigint NOT NULL,
    center_id bigint NOT NULL,
    starts_at timestamp with time zone NOT NULL,
    minutes_allowed integer NOT NULL,
    status_code character varying(12) DEFAULT 'BOOKED'::character varying NOT NULL,
    vendor_confirmation character varying(20)
);

ALTER TABLE testing.appointment OWNER TO certops_owner;

--
-- Name: test_center; Type: TABLE; Schema: testing; Owner: certops_owner
--

CREATE TABLE testing.test_center (
    center_id bigint NOT NULL,
    center_code character varying(8) NOT NULL,
    center_name text NOT NULL,
    city text NOT NULL,
    region_code character(5),
    seats integer NOT NULL,
    separate_rooms integer DEFAULT 0 NOT NULL
);

ALTER TABLE testing.test_center OWNER TO certops_owner;

--
-- Name: v_center_use; Type: VIEW; Schema: reporting; Owner: certops_owner
--

CREATE VIEW reporting.v_center_use AS
 SELECT c.center_code,
    (date_trunc('month'::text, a.starts_at))::date AS month,
    count(*) AS booked
   FROM (testing.appointment a
     JOIN testing.test_center c USING (center_id))
  GROUP BY c.center_code, ((date_trunc('month'::text, a.starts_at))::date);

ALTER VIEW reporting.v_center_use OWNER TO certops_owner;

--
-- Name: v_revenue_month; Type: VIEW; Schema: reporting; Owner: certops_owner
--

CREATE VIEW reporting.v_revenue_month AS
 SELECT (date_trunc('month'::text, (p.paid_on)::timestamp with time zone))::date AS month,
    i.fee_code,
    sum(p.amount) AS collected
   FROM (finance.payment p
     JOIN finance.invoice i USING (invoice_id))
  GROUP BY ((date_trunc('month'::text, (p.paid_on)::timestamp with time zone))::date), i.fee_code;

ALTER VIEW reporting.v_revenue_month OWNER TO certops_owner;

--
-- Name: cut_score; Type: TABLE; Schema: scoring; Owner: certops_owner
--

CREATE TABLE scoring.cut_score (
    cut_id bigint NOT NULL,
    exam_code character varying(8) NOT NULL,
    form_label character varying(12) NOT NULL,
    raw_cut integer NOT NULL,
    scaled_cut integer DEFAULT 500 NOT NULL,
    approved_on date
);

ALTER TABLE scoring.cut_score OWNER TO certops_owner;

--
-- Name: cut_score_cut_id_seq; Type: SEQUENCE; Schema: scoring; Owner: certops_owner
--

ALTER TABLE scoring.cut_score ALTER COLUMN cut_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME scoring.cut_score_cut_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: equating_run; Type: TABLE; Schema: scoring; Owner: certops_owner
--

CREATE TABLE scoring.equating_run (
    run_id bigint NOT NULL,
    form_label character varying(12) NOT NULL,
    base_form_label character varying(12) NOT NULL,
    method character varying(20) NOT NULL,
    run_on date NOT NULL,
    accepted boolean DEFAULT false NOT NULL
);

ALTER TABLE scoring.equating_run OWNER TO certops_owner;

--
-- Name: equating_run_run_id_seq; Type: SEQUENCE; Schema: scoring; Owner: certops_owner
--

ALTER TABLE scoring.equating_run ALTER COLUMN run_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME scoring.equating_run_run_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: form_analysis; Type: TABLE; Schema: scoring; Owner: certops_owner
--

CREATE TABLE scoring.form_analysis (
    analysis_id bigint NOT NULL,
    form_label character varying(12) NOT NULL,
    window_label character varying(12) NOT NULL,
    n_candidates integer NOT NULL,
    alpha numeric(4,3),
    sem numeric(6,3),
    pass_rate numeric(5,2)
);

ALTER TABLE scoring.form_analysis OWNER TO certops_owner;

--
-- Name: form_analysis_analysis_id_seq; Type: SEQUENCE; Schema: scoring; Owner: certops_owner
--

ALTER TABLE scoring.form_analysis ALTER COLUMN analysis_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME scoring.form_analysis_analysis_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: score_hold; Type: TABLE; Schema: scoring; Owner: certops_owner
--

CREATE TABLE scoring.score_hold (
    hold_id bigint NOT NULL,
    session_id bigint NOT NULL,
    reason_code character varying(12),
    placed_by name DEFAULT SESSION_USER NOT NULL,
    placed_on date DEFAULT CURRENT_DATE NOT NULL,
    lifted_on date
);

ALTER TABLE scoring.score_hold OWNER TO certops_owner;

--
-- Name: score_hold_hold_id_seq; Type: SEQUENCE; Schema: scoring; Owner: certops_owner
--

ALTER TABLE scoring.score_hold ALTER COLUMN hold_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME scoring.score_hold_hold_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: score_result_result_id_seq; Type: SEQUENCE; Schema: scoring; Owner: certops_owner
--

ALTER TABLE scoring.score_result ALTER COLUMN result_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME scoring.score_result_result_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: appointment_appointment_id_seq; Type: SEQUENCE; Schema: testing; Owner: certops_owner
--

ALTER TABLE testing.appointment ALTER COLUMN appointment_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME testing.appointment_appointment_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: exam_session_session_id_seq; Type: SEQUENCE; Schema: testing; Owner: certops_owner
--

ALTER TABLE testing.exam_session ALTER COLUMN session_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME testing.exam_session_session_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: irregularity_no_seq; Type: SEQUENCE; Schema: testing; Owner: certops_owner
--

CREATE SEQUENCE testing.irregularity_no_seq
    START WITH 3100
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;

ALTER SEQUENCE testing.irregularity_no_seq OWNER TO certops_owner;

--
-- Name: irregularity; Type: TABLE; Schema: testing; Owner: certops_owner
--

CREATE TABLE testing.irregularity (
    irregularity_id bigint NOT NULL,
    irregularity_no bigint DEFAULT nextval('testing.irregularity_no_seq'::regclass) NOT NULL,
    session_id bigint NOT NULL,
    category character varying(12) NOT NULL,
    narrative text NOT NULL,
    reported_on date NOT NULL,
    outcome character varying(12)
);

ALTER TABLE testing.irregularity OWNER TO certops_owner;

--
-- Name: irregularity_irregularity_id_seq; Type: SEQUENCE; Schema: testing; Owner: certops_owner
--

ALTER TABLE testing.irregularity ALTER COLUMN irregularity_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME testing.irregularity_irregularity_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: response; Type: TABLE; Schema: testing; Owner: certops_owner
--

CREATE TABLE testing.response (
    session_id bigint NOT NULL,
    "position" integer NOT NULL,
    option_label character(1),
    seconds_spent integer
);

ALTER TABLE testing.response OWNER TO certops_owner;

--
-- Name: test_center_center_id_seq; Type: SEQUENCE; Schema: testing; Owner: certops_owner
--

ALTER TABLE testing.test_center ALTER COLUMN center_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME testing.test_center_center_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: vendor_load; Type: TABLE; Schema: testing; Owner: certops_owner
--

CREATE TABLE testing.vendor_load (
    load_id bigint NOT NULL,
    file_name text NOT NULL,
    loaded_at timestamp with time zone DEFAULT now() NOT NULL,
    rows_read integer,
    rows_rejected integer
);

ALTER TABLE testing.vendor_load OWNER TO certops_owner;

--
-- Name: vendor_load_load_id_seq; Type: SEQUENCE; Schema: testing; Owner: certops_owner
--

ALTER TABLE testing.vendor_load ALTER COLUMN load_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME testing.vendor_load_load_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);

--
-- Name: change_log change_log_pkey; Type: CONSTRAINT; Schema: audit; Owner: certops_owner
--

ALTER TABLE ONLY audit.change_log
    ADD CONSTRAINT change_log_pkey PRIMARY KEY (change_id);

--
-- Name: export_log export_log_pkey; Type: CONSTRAINT; Schema: audit; Owner: certops_owner
--

ALTER TABLE ONLY audit.export_log
    ADD CONSTRAINT export_log_pkey PRIMARY KEY (export_id);

--
-- Name: login_event login_event_pkey; Type: CONSTRAINT; Schema: audit; Owner: certops_owner
--

ALTER TABLE ONLY audit.login_event
    ADD CONSTRAINT login_event_pkey PRIMARY KEY (event_id);

--
-- Name: accommodation_document accommodation_document_pkey; Type: CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.accommodation_document
    ADD CONSTRAINT accommodation_document_pkey PRIMARY KEY (document_id);

--
-- Name: accommodation_request accommodation_request_pkey; Type: CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.accommodation_request
    ADD CONSTRAINT accommodation_request_pkey PRIMARY KEY (request_id);

--
-- Name: address address_pkey; Type: CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.address
    ADD CONSTRAINT address_pkey PRIMARY KEY (address_id);

--
-- Name: contact_log contact_log_pkey; Type: CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.contact_log
    ADD CONSTRAINT contact_log_pkey PRIMARY KEY (contact_id);

--
-- Name: identity_document identity_document_pkey; Type: CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.identity_document
    ADD CONSTRAINT identity_document_pkey PRIMARY KEY (document_id);

--
-- Name: name_change name_change_pkey; Type: CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.name_change
    ADD CONSTRAINT name_change_pkey PRIMARY KEY (name_change_id);

--
-- Name: person person_candidate_no_key; Type: CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.person
    ADD CONSTRAINT person_candidate_no_key UNIQUE (candidate_no);

--
-- Name: person person_pkey; Type: CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.person
    ADD CONSTRAINT person_pkey PRIMARY KEY (person_id);

--
-- Name: case_file case_file_case_no_key; Type: CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.case_file
    ADD CONSTRAINT case_file_case_no_key UNIQUE (case_no);

--
-- Name: case_file case_file_pkey; Type: CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.case_file
    ADD CONSTRAINT case_file_pkey PRIMARY KEY (case_id);

--
-- Name: case_note case_note_pkey; Type: CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.case_note
    ADD CONSTRAINT case_note_pkey PRIMARY KEY (note_id);

--
-- Name: complaint complaint_complaint_no_key; Type: CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.complaint
    ADD CONSTRAINT complaint_complaint_no_key UNIQUE (complaint_no);

--
-- Name: complaint complaint_pkey; Type: CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.complaint
    ADD CONSTRAINT complaint_pkey PRIMARY KEY (complaint_id);

--
-- Name: counsel_note counsel_note_pkey; Type: CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.counsel_note
    ADD CONSTRAINT counsel_note_pkey PRIMARY KEY (counsel_note_id);

--
-- Name: panel_assignment panel_assignment_pkey; Type: CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.panel_assignment
    ADD CONSTRAINT panel_assignment_pkey PRIMARY KEY (assignment_id);

--
-- Name: sanction sanction_pkey; Type: CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.sanction
    ADD CONSTRAINT sanction_pkey PRIMARY KEY (sanction_id);

--
-- Name: ce_credit ce_credit_pkey; Type: CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.ce_credit
    ADD CONSTRAINT ce_credit_pkey PRIMARY KEY (credit_id);

--
-- Name: certificate certificate_certificate_no_key; Type: CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.certificate
    ADD CONSTRAINT certificate_certificate_no_key UNIQUE (certificate_no);

--
-- Name: certificate certificate_pkey; Type: CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.certificate
    ADD CONSTRAINT certificate_pkey PRIMARY KEY (certificate_id);

--
-- Name: renewal renewal_pkey; Type: CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.renewal
    ADD CONSTRAINT renewal_pkey PRIMARY KEY (renewal_id);

--
-- Name: status_history status_history_pkey; Type: CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.status_history
    ADD CONSTRAINT status_history_pkey PRIMARY KEY (history_id);

--
-- Name: application application_application_no_key; Type: CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.application
    ADD CONSTRAINT application_application_no_key UNIQUE (application_no);

--
-- Name: application application_pkey; Type: CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.application
    ADD CONSTRAINT application_pkey PRIMARY KEY (application_id);

--
-- Name: audit_selection audit_selection_pkey; Type: CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.audit_selection
    ADD CONSTRAINT audit_selection_pkey PRIMARY KEY (selection_id);

--
-- Name: education_record education_record_pkey; Type: CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.education_record
    ADD CONSTRAINT education_record_pkey PRIMARY KEY (education_id);

--
-- Name: eligibility_review eligibility_review_pkey; Type: CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.eligibility_review
    ADD CONSTRAINT eligibility_review_pkey PRIMARY KEY (review_id);

--
-- Name: exam_authorization exam_authorization_pkey; Type: CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.exam_authorization
    ADD CONSTRAINT exam_authorization_pkey PRIMARY KEY (authorization_id);

--
-- Name: work_experience work_experience_pkey; Type: CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.work_experience
    ADD CONSTRAINT work_experience_pkey PRIMARY KEY (experience_id);

--
-- Name: fee_schedule fee_schedule_pkey; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.fee_schedule
    ADD CONSTRAINT fee_schedule_pkey PRIMARY KEY (fee_code);

--
-- Name: gl_batch gl_batch_batch_date_key; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.gl_batch
    ADD CONSTRAINT gl_batch_batch_date_key UNIQUE (batch_date);

--
-- Name: gl_batch gl_batch_pkey; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.gl_batch
    ADD CONSTRAINT gl_batch_pkey PRIMARY KEY (batch_id);

--
-- Name: gl_line gl_line_pkey; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.gl_line
    ADD CONSTRAINT gl_line_pkey PRIMARY KEY (batch_id, line_no);

--
-- Name: invoice invoice_invoice_no_key; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.invoice
    ADD CONSTRAINT invoice_invoice_no_key UNIQUE (invoice_no);

--
-- Name: invoice invoice_pkey; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.invoice
    ADD CONSTRAINT invoice_pkey PRIMARY KEY (invoice_id);

--
-- Name: payment payment_pkey; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.payment
    ADD CONSTRAINT payment_pkey PRIMARY KEY (payment_id);

--
-- Name: payment payment_receipt_no_key; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.payment
    ADD CONSTRAINT payment_receipt_no_key UNIQUE (receipt_no);

--
-- Name: refund refund_pkey; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.refund
    ADD CONSTRAINT refund_pkey PRIMARY KEY (refund_id);

--
-- Name: refund refund_refund_no_key; Type: CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.refund
    ADD CONSTRAINT refund_refund_no_key UNIQUE (refund_no);

--
-- Name: blueprint blueprint_pkey; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.blueprint
    ADD CONSTRAINT blueprint_pkey PRIMARY KEY (blueprint_id);

--
-- Name: form form_form_label_key; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.form
    ADD CONSTRAINT form_form_label_key UNIQUE (form_label);

--
-- Name: form_item form_item_pkey; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.form_item
    ADD CONSTRAINT form_item_pkey PRIMARY KEY (form_id, "position");

--
-- Name: form form_pkey; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.form
    ADD CONSTRAINT form_pkey PRIMARY KEY (form_id);

--
-- Name: item item_item_no_key; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item
    ADD CONSTRAINT item_item_no_key UNIQUE (item_no);

--
-- Name: item_option item_option_item_id_option_label_key; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item_option
    ADD CONSTRAINT item_option_item_id_option_label_key UNIQUE (item_id, option_label);

--
-- Name: item_option item_option_pkey; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item_option
    ADD CONSTRAINT item_option_pkey PRIMARY KEY (option_id);

--
-- Name: item item_pkey; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item
    ADD CONSTRAINT item_pkey PRIMARY KEY (item_id);

--
-- Name: item_review item_review_pkey; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item_review
    ADD CONSTRAINT item_review_pkey PRIMARY KEY (review_id);

--
-- Name: item_stat item_stat_pkey; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item_stat
    ADD CONSTRAINT item_stat_pkey PRIMARY KEY (stat_id);

--
-- Name: reference_source reference_source_pkey; Type: CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.reference_source
    ADD CONSTRAINT reference_source_pkey PRIMARY KEY (reference_id);

--
-- Name: country_region country_region_pkey; Type: CONSTRAINT; Schema: ref; Owner: certops_owner
--

ALTER TABLE ONLY ref.country_region
    ADD CONSTRAINT country_region_pkey PRIMARY KEY (region_code);

--
-- Name: credential_type credential_type_pkey; Type: CONSTRAINT; Schema: ref; Owner: certops_owner
--

ALTER TABLE ONLY ref.credential_type
    ADD CONSTRAINT credential_type_pkey PRIMARY KEY (credential_code);

--
-- Name: exam_type exam_type_pkey; Type: CONSTRAINT; Schema: ref; Owner: certops_owner
--

ALTER TABLE ONLY ref.exam_type
    ADD CONSTRAINT exam_type_pkey PRIMARY KEY (exam_code);

--
-- Name: reason_code reason_code_pkey; Type: CONSTRAINT; Schema: ref; Owner: certops_owner
--

ALTER TABLE ONLY ref.reason_code
    ADD CONSTRAINT reason_code_pkey PRIMARY KEY (reason_code);

--
-- Name: status_code status_code_pkey; Type: CONSTRAINT; Schema: ref; Owner: certops_owner
--

ALTER TABLE ONLY ref.status_code
    ADD CONSTRAINT status_code_pkey PRIMARY KEY (domain, status_code);

--
-- Name: refresh_log refresh_log_pkey; Type: CONSTRAINT; Schema: reporting; Owner: certops_owner
--

ALTER TABLE ONLY reporting.refresh_log
    ADD CONSTRAINT refresh_log_pkey PRIMARY KEY (refresh_id);

--
-- Name: cut_score cut_score_pkey; Type: CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.cut_score
    ADD CONSTRAINT cut_score_pkey PRIMARY KEY (cut_id);

--
-- Name: equating_run equating_run_pkey; Type: CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.equating_run
    ADD CONSTRAINT equating_run_pkey PRIMARY KEY (run_id);

--
-- Name: form_analysis form_analysis_pkey; Type: CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.form_analysis
    ADD CONSTRAINT form_analysis_pkey PRIMARY KEY (analysis_id);

--
-- Name: score_hold score_hold_pkey; Type: CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.score_hold
    ADD CONSTRAINT score_hold_pkey PRIMARY KEY (hold_id);

--
-- Name: score_result score_result_pkey; Type: CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.score_result
    ADD CONSTRAINT score_result_pkey PRIMARY KEY (result_id);

--
-- Name: score_result score_result_session_id_key; Type: CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.score_result
    ADD CONSTRAINT score_result_session_id_key UNIQUE (session_id);

--
-- Name: appointment appointment_pkey; Type: CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.appointment
    ADD CONSTRAINT appointment_pkey PRIMARY KEY (appointment_id);

--
-- Name: exam_session exam_session_pkey; Type: CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.exam_session
    ADD CONSTRAINT exam_session_pkey PRIMARY KEY (session_id);

--
-- Name: irregularity irregularity_irregularity_no_key; Type: CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.irregularity
    ADD CONSTRAINT irregularity_irregularity_no_key UNIQUE (irregularity_no);

--
-- Name: irregularity irregularity_pkey; Type: CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.irregularity
    ADD CONSTRAINT irregularity_pkey PRIMARY KEY (irregularity_id);

--
-- Name: response response_pkey; Type: CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.response
    ADD CONSTRAINT response_pkey PRIMARY KEY (session_id, "position");

--
-- Name: test_center test_center_center_code_key; Type: CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.test_center
    ADD CONSTRAINT test_center_center_code_key UNIQUE (center_code);

--
-- Name: test_center test_center_pkey; Type: CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.test_center
    ADD CONSTRAINT test_center_pkey PRIMARY KEY (center_id);

--
-- Name: vendor_load vendor_load_pkey; Type: CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.vendor_load
    ADD CONSTRAINT vendor_load_pkey PRIMARY KEY (load_id);

--
-- Name: ix_change_log_at; Type: INDEX; Schema: audit; Owner: certops_owner
--

CREATE INDEX ix_change_log_at ON audit.change_log USING btree (changed_at);

--
-- Name: ix_person_name; Type: INDEX; Schema: candidate; Owner: certops_owner
--

CREATE INDEX ix_person_name ON candidate.person USING btree (last_name, first_name);

--
-- Name: ix_application_person; Type: INDEX; Schema: eligibility; Owner: certops_owner
--

CREATE INDEX ix_application_person ON eligibility.application USING btree (person_id);

--
-- Name: ix_invoice_person; Type: INDEX; Schema: finance; Owner: certops_owner
--

CREATE INDEX ix_invoice_person ON finance.invoice USING btree (person_id);

--
-- Name: ix_result_person; Type: INDEX; Schema: scoring; Owner: certops_owner
--

CREATE INDEX ix_result_person ON scoring.score_result USING btree (person_id);

--
-- Name: ix_appointment_start; Type: INDEX; Schema: testing; Owner: certops_owner
--

CREATE INDEX ix_appointment_start ON testing.appointment USING btree (starts_at);

--
-- Name: accommodation_request trg_log; Type: TRIGGER; Schema: candidate; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON candidate.accommodation_request FOR EACH ROW EXECUTE FUNCTION audit.log_change('request_id');

--
-- Name: identity_document trg_log; Type: TRIGGER; Schema: candidate; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON candidate.identity_document FOR EACH ROW EXECUTE FUNCTION audit.log_change('document_id');

--
-- Name: person trg_log; Type: TRIGGER; Schema: candidate; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON candidate.person FOR EACH ROW EXECUTE FUNCTION audit.log_change('person_id');

--
-- Name: sanction trg_log; Type: TRIGGER; Schema: conduct; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON conduct.sanction FOR EACH ROW EXECUTE FUNCTION audit.log_change('sanction_id');

--
-- Name: status_history trg_apply_status; Type: TRIGGER; Schema: credential; Owner: certops_owner
--

CREATE TRIGGER trg_apply_status AFTER INSERT ON credential.status_history FOR EACH ROW EXECUTE FUNCTION credential.apply_status();

--
-- Name: certificate trg_log; Type: TRIGGER; Schema: credential; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON credential.certificate FOR EACH ROW EXECUTE FUNCTION audit.log_change('certificate_id');

--
-- Name: eligibility_review trg_log; Type: TRIGGER; Schema: eligibility; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON eligibility.eligibility_review FOR EACH ROW EXECUTE FUNCTION audit.log_change('review_id');

--
-- Name: payment trg_log; Type: TRIGGER; Schema: finance; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON finance.payment FOR EACH ROW EXECUTE FUNCTION audit.log_change('payment_id');

--
-- Name: refund trg_log; Type: TRIGGER; Schema: finance; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON finance.refund FOR EACH ROW EXECUTE FUNCTION audit.log_change('refund_id');

--
-- Name: item trg_log; Type: TRIGGER; Schema: itembank; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON itembank.item FOR EACH ROW EXECUTE FUNCTION audit.log_change('item_id');

--
-- Name: item_option trg_log; Type: TRIGGER; Schema: itembank; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON itembank.item_option FOR EACH ROW EXECUTE FUNCTION audit.log_change('option_id');

--
-- Name: score_result trg_log; Type: TRIGGER; Schema: scoring; Owner: certops_owner
--

CREATE TRIGGER trg_log AFTER INSERT OR DELETE OR UPDATE ON scoring.score_result FOR EACH ROW EXECUTE FUNCTION audit.log_change('result_id');

--
-- Name: accommodation_document accommodation_document_request_id_fkey; Type: FK CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.accommodation_document
    ADD CONSTRAINT accommodation_document_request_id_fkey FOREIGN KEY (request_id) REFERENCES candidate.accommodation_request(request_id);

--
-- Name: accommodation_request accommodation_request_person_id_fkey; Type: FK CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.accommodation_request
    ADD CONSTRAINT accommodation_request_person_id_fkey FOREIGN KEY (person_id) REFERENCES candidate.person(person_id);

--
-- Name: address address_person_id_fkey; Type: FK CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.address
    ADD CONSTRAINT address_person_id_fkey FOREIGN KEY (person_id) REFERENCES candidate.person(person_id);

--
-- Name: address address_region_code_fkey; Type: FK CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.address
    ADD CONSTRAINT address_region_code_fkey FOREIGN KEY (region_code) REFERENCES ref.country_region(region_code);

--
-- Name: contact_log contact_log_person_id_fkey; Type: FK CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.contact_log
    ADD CONSTRAINT contact_log_person_id_fkey FOREIGN KEY (person_id) REFERENCES candidate.person(person_id);

--
-- Name: identity_document identity_document_person_id_fkey; Type: FK CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.identity_document
    ADD CONSTRAINT identity_document_person_id_fkey FOREIGN KEY (person_id) REFERENCES candidate.person(person_id);

--
-- Name: name_change name_change_person_id_fkey; Type: FK CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.name_change
    ADD CONSTRAINT name_change_person_id_fkey FOREIGN KEY (person_id) REFERENCES candidate.person(person_id);

--
-- Name: name_change name_change_reason_code_fkey; Type: FK CONSTRAINT; Schema: candidate; Owner: certops_owner
--

ALTER TABLE ONLY candidate.name_change
    ADD CONSTRAINT name_change_reason_code_fkey FOREIGN KEY (reason_code) REFERENCES ref.reason_code(reason_code);

--
-- Name: case_file case_file_complaint_id_fkey; Type: FK CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.case_file
    ADD CONSTRAINT case_file_complaint_id_fkey FOREIGN KEY (complaint_id) REFERENCES conduct.complaint(complaint_id);

--
-- Name: case_note case_note_case_id_fkey; Type: FK CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.case_note
    ADD CONSTRAINT case_note_case_id_fkey FOREIGN KEY (case_id) REFERENCES conduct.case_file(case_id);

--
-- Name: complaint complaint_about_person_id_fkey; Type: FK CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.complaint
    ADD CONSTRAINT complaint_about_person_id_fkey FOREIGN KEY (about_person_id) REFERENCES candidate.person(person_id);

--
-- Name: counsel_note counsel_note_case_id_fkey; Type: FK CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.counsel_note
    ADD CONSTRAINT counsel_note_case_id_fkey FOREIGN KEY (case_id) REFERENCES conduct.case_file(case_id);

--
-- Name: panel_assignment panel_assignment_case_id_fkey; Type: FK CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.panel_assignment
    ADD CONSTRAINT panel_assignment_case_id_fkey FOREIGN KEY (case_id) REFERENCES conduct.case_file(case_id);

--
-- Name: sanction sanction_case_id_fkey; Type: FK CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.sanction
    ADD CONSTRAINT sanction_case_id_fkey FOREIGN KEY (case_id) REFERENCES conduct.case_file(case_id);

--
-- Name: sanction sanction_certificate_id_fkey; Type: FK CONSTRAINT; Schema: conduct; Owner: certops_owner
--

ALTER TABLE ONLY conduct.sanction
    ADD CONSTRAINT sanction_certificate_id_fkey FOREIGN KEY (certificate_id) REFERENCES credential.certificate(certificate_id);

--
-- Name: ce_credit ce_credit_renewal_id_fkey; Type: FK CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.ce_credit
    ADD CONSTRAINT ce_credit_renewal_id_fkey FOREIGN KEY (renewal_id) REFERENCES credential.renewal(renewal_id);

--
-- Name: certificate certificate_credential_code_fkey; Type: FK CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.certificate
    ADD CONSTRAINT certificate_credential_code_fkey FOREIGN KEY (credential_code) REFERENCES ref.credential_type(credential_code);

--
-- Name: certificate certificate_person_id_fkey; Type: FK CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.certificate
    ADD CONSTRAINT certificate_person_id_fkey FOREIGN KEY (person_id) REFERENCES candidate.person(person_id);

--
-- Name: renewal renewal_certificate_id_fkey; Type: FK CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.renewal
    ADD CONSTRAINT renewal_certificate_id_fkey FOREIGN KEY (certificate_id) REFERENCES credential.certificate(certificate_id);

--
-- Name: status_history status_history_certificate_id_fkey; Type: FK CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.status_history
    ADD CONSTRAINT status_history_certificate_id_fkey FOREIGN KEY (certificate_id) REFERENCES credential.certificate(certificate_id);

--
-- Name: status_history status_history_reason_code_fkey; Type: FK CONSTRAINT; Schema: credential; Owner: certops_owner
--

ALTER TABLE ONLY credential.status_history
    ADD CONSTRAINT status_history_reason_code_fkey FOREIGN KEY (reason_code) REFERENCES ref.reason_code(reason_code);

--
-- Name: application application_credential_code_fkey; Type: FK CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.application
    ADD CONSTRAINT application_credential_code_fkey FOREIGN KEY (credential_code) REFERENCES ref.credential_type(credential_code);

--
-- Name: application application_person_id_fkey; Type: FK CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.application
    ADD CONSTRAINT application_person_id_fkey FOREIGN KEY (person_id) REFERENCES candidate.person(person_id);

--
-- Name: audit_selection audit_selection_application_id_fkey; Type: FK CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.audit_selection
    ADD CONSTRAINT audit_selection_application_id_fkey FOREIGN KEY (application_id) REFERENCES eligibility.application(application_id);

--
-- Name: education_record education_record_application_id_fkey; Type: FK CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.education_record
    ADD CONSTRAINT education_record_application_id_fkey FOREIGN KEY (application_id) REFERENCES eligibility.application(application_id);

--
-- Name: eligibility_review eligibility_review_application_id_fkey; Type: FK CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.eligibility_review
    ADD CONSTRAINT eligibility_review_application_id_fkey FOREIGN KEY (application_id) REFERENCES eligibility.application(application_id);

--
-- Name: eligibility_review eligibility_review_reason_code_fkey; Type: FK CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.eligibility_review
    ADD CONSTRAINT eligibility_review_reason_code_fkey FOREIGN KEY (reason_code) REFERENCES ref.reason_code(reason_code);

--
-- Name: exam_authorization exam_authorization_application_id_fkey; Type: FK CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.exam_authorization
    ADD CONSTRAINT exam_authorization_application_id_fkey FOREIGN KEY (application_id) REFERENCES eligibility.application(application_id);

--
-- Name: exam_authorization exam_authorization_exam_code_fkey; Type: FK CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.exam_authorization
    ADD CONSTRAINT exam_authorization_exam_code_fkey FOREIGN KEY (exam_code) REFERENCES ref.exam_type(exam_code);

--
-- Name: work_experience work_experience_application_id_fkey; Type: FK CONSTRAINT; Schema: eligibility; Owner: certops_owner
--

ALTER TABLE ONLY eligibility.work_experience
    ADD CONSTRAINT work_experience_application_id_fkey FOREIGN KEY (application_id) REFERENCES eligibility.application(application_id);

--
-- Name: gl_line gl_line_batch_id_fkey; Type: FK CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.gl_line
    ADD CONSTRAINT gl_line_batch_id_fkey FOREIGN KEY (batch_id) REFERENCES finance.gl_batch(batch_id);

--
-- Name: invoice invoice_fee_code_fkey; Type: FK CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.invoice
    ADD CONSTRAINT invoice_fee_code_fkey FOREIGN KEY (fee_code) REFERENCES finance.fee_schedule(fee_code);

--
-- Name: invoice invoice_person_id_fkey; Type: FK CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.invoice
    ADD CONSTRAINT invoice_person_id_fkey FOREIGN KEY (person_id) REFERENCES candidate.person(person_id);

--
-- Name: payment payment_invoice_id_fkey; Type: FK CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.payment
    ADD CONSTRAINT payment_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES finance.invoice(invoice_id);

--
-- Name: refund refund_payment_id_fkey; Type: FK CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.refund
    ADD CONSTRAINT refund_payment_id_fkey FOREIGN KEY (payment_id) REFERENCES finance.payment(payment_id);

--
-- Name: refund refund_reason_code_fkey; Type: FK CONSTRAINT; Schema: finance; Owner: certops_owner
--

ALTER TABLE ONLY finance.refund
    ADD CONSTRAINT refund_reason_code_fkey FOREIGN KEY (reason_code) REFERENCES ref.reason_code(reason_code);

--
-- Name: blueprint blueprint_exam_code_fkey; Type: FK CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.blueprint
    ADD CONSTRAINT blueprint_exam_code_fkey FOREIGN KEY (exam_code) REFERENCES ref.exam_type(exam_code);

--
-- Name: form form_exam_code_fkey; Type: FK CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.form
    ADD CONSTRAINT form_exam_code_fkey FOREIGN KEY (exam_code) REFERENCES ref.exam_type(exam_code);

--
-- Name: form_item form_item_form_id_fkey; Type: FK CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.form_item
    ADD CONSTRAINT form_item_form_id_fkey FOREIGN KEY (form_id) REFERENCES itembank.form(form_id);

--
-- Name: form_item form_item_item_id_fkey; Type: FK CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.form_item
    ADD CONSTRAINT form_item_item_id_fkey FOREIGN KEY (item_id) REFERENCES itembank.item(item_id);

--
-- Name: item item_blueprint_id_fkey; Type: FK CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item
    ADD CONSTRAINT item_blueprint_id_fkey FOREIGN KEY (blueprint_id) REFERENCES itembank.blueprint(blueprint_id);

--
-- Name: item_option item_option_item_id_fkey; Type: FK CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item_option
    ADD CONSTRAINT item_option_item_id_fkey FOREIGN KEY (item_id) REFERENCES itembank.item(item_id);

--
-- Name: item item_reference_id_fkey; Type: FK CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item
    ADD CONSTRAINT item_reference_id_fkey FOREIGN KEY (reference_id) REFERENCES itembank.reference_source(reference_id);

--
-- Name: item_review item_review_item_id_fkey; Type: FK CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item_review
    ADD CONSTRAINT item_review_item_id_fkey FOREIGN KEY (item_id) REFERENCES itembank.item(item_id);

--
-- Name: item_stat item_stat_item_id_fkey; Type: FK CONSTRAINT; Schema: itembank; Owner: certops_owner
--

ALTER TABLE ONLY itembank.item_stat
    ADD CONSTRAINT item_stat_item_id_fkey FOREIGN KEY (item_id) REFERENCES itembank.item(item_id);

--
-- Name: exam_type exam_type_credential_code_fkey; Type: FK CONSTRAINT; Schema: ref; Owner: certops_owner
--

ALTER TABLE ONLY ref.exam_type
    ADD CONSTRAINT exam_type_credential_code_fkey FOREIGN KEY (credential_code) REFERENCES ref.credential_type(credential_code);

--
-- Name: cut_score cut_score_exam_code_fkey; Type: FK CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.cut_score
    ADD CONSTRAINT cut_score_exam_code_fkey FOREIGN KEY (exam_code) REFERENCES ref.exam_type(exam_code);

--
-- Name: score_hold score_hold_reason_code_fkey; Type: FK CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.score_hold
    ADD CONSTRAINT score_hold_reason_code_fkey FOREIGN KEY (reason_code) REFERENCES ref.reason_code(reason_code);

--
-- Name: score_hold score_hold_session_id_fkey; Type: FK CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.score_hold
    ADD CONSTRAINT score_hold_session_id_fkey FOREIGN KEY (session_id) REFERENCES testing.exam_session(session_id);

--
-- Name: score_result score_result_person_id_fkey; Type: FK CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.score_result
    ADD CONSTRAINT score_result_person_id_fkey FOREIGN KEY (person_id) REFERENCES candidate.person(person_id);

--
-- Name: score_result score_result_session_id_fkey; Type: FK CONSTRAINT; Schema: scoring; Owner: certops_owner
--

ALTER TABLE ONLY scoring.score_result
    ADD CONSTRAINT score_result_session_id_fkey FOREIGN KEY (session_id) REFERENCES testing.exam_session(session_id);

--
-- Name: appointment appointment_authorization_id_fkey; Type: FK CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.appointment
    ADD CONSTRAINT appointment_authorization_id_fkey FOREIGN KEY (authorization_id) REFERENCES eligibility.exam_authorization(authorization_id);

--
-- Name: appointment appointment_center_id_fkey; Type: FK CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.appointment
    ADD CONSTRAINT appointment_center_id_fkey FOREIGN KEY (center_id) REFERENCES testing.test_center(center_id);

--
-- Name: exam_session exam_session_appointment_id_fkey; Type: FK CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.exam_session
    ADD CONSTRAINT exam_session_appointment_id_fkey FOREIGN KEY (appointment_id) REFERENCES testing.appointment(appointment_id);

--
-- Name: irregularity irregularity_session_id_fkey; Type: FK CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.irregularity
    ADD CONSTRAINT irregularity_session_id_fkey FOREIGN KEY (session_id) REFERENCES testing.exam_session(session_id);

--
-- Name: response response_session_id_fkey; Type: FK CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.response
    ADD CONSTRAINT response_session_id_fkey FOREIGN KEY (session_id) REFERENCES testing.exam_session(session_id);

--
-- Name: test_center test_center_region_code_fkey; Type: FK CONSTRAINT; Schema: testing; Owner: certops_owner
--

ALTER TABLE ONLY testing.test_center
    ADD CONSTRAINT test_center_region_code_fkey FOREIGN KEY (region_code) REFERENCES ref.country_region(region_code);

--
-- PostgreSQL database dump complete
--

