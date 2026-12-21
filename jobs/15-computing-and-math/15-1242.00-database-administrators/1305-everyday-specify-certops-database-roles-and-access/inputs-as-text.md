# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-07\_database\_access\_standard.docx

[Open the file](inputs/DS-07_database_access_standard.docx) · Word document, 40 KB

| Owner                                   | Approved by                   | Revision                                                                         |
|-----------------------------------------|-------------------------------|----------------------------------------------------------------------------------|
| **Tamika Webb, Manager, Data Services** | Lars Estrada, General Counsel | 4, June 24, 2025. Adds restricted sets and the PostgreSQL 16 membership options. |

#### 1. Scope

All production PostgreSQL databases on the pgprod clusters. Our desktop clients sign on to the database as the person using them, so what the database allows is what that person can do. A segment is a schema. Each segment has one owner, who decides who may use it and at what level.

#### 2. How access is built

Three layers, always in this order: a login is a member of one or more job roles, a job role is a member of access roles, and access roles hold the privileges. No privilege is granted straight to a login. A job role holds only CONNECT on the database and EXECUTE on the functions that job runs. Positions with the same access may share one job role. Job roles and access roles are NOLOGIN. Only access roles that some job role uses are created.

| Role                               | Name                                                                                                                             |
|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **Access role, whole segment**     | \<database\>\_\<segment\>\_\<level\>, for example ams_member_read                                                                |
| **Access role, part of a segment** | \<database\>\_\<segment\>\_\<set\>\_\<level\>. The set is a restricted set, or a short name the DBA picks for a group of tables. |
| **Job role**                       | \<database\>\_job\_\<short name\>. Every service account has a job role of its own.                                              |
| **Levels**                         | read, contrib, maint                                                                                                             |

#### 3. Levels

| Owner asks for                | Level   | Privileges                                                                                                              |
|-------------------------------|---------|-------------------------------------------------------------------------------------------------------------------------|
| **Look up**                   | read    | USAGE on the schema. SELECT on the tables and views in scope.                                                           |
| **Enter and correct**         | contrib | read, plus INSERT and UPDATE on the tables in scope and USAGE on the sequences that number them.                        |
| **Enter, correct and remove** | maint   | contrib, plus DELETE.                                                                                                   |
| **Run**                       | (none)  | EXECUTE on the named function, granted to the job role. The job role needs USAGE on that schema through an access role. |

TRUNCATE, REFERENCES, TRIGGER and CREATE are not given to any access role.

#### 4. Restricted sets

A segment owner can name columns or whole tables as a restricted set. The set has its own access roles, and every other access role in that segment leaves it out, including roles for part of a segment. Where a set is made of columns, the other roles are granted the remaining columns of that table by name. A contrib role on a set of columns carries SELECT, INSERT and UPDATE on those columns only.

#### 5. Logins

Staff logins are e plus the employee number, contractor logins are c plus the contract number. Both come from the HR position feed.

- Attributes: LOGIN, INHERIT, NOSUPERUSER, NOCREATEDB, NOCREATEROLE, NOREPLICATION. DBAs do administration under their separate a-prefixed accounts, which this standard does not cover.

- Connection limit: 5 for staff, 3 for contractors. Service accounts as agreed with the owner.

- Anyone with an end date on the feed, staff or contract, gets VALID UNTIL through the end of that day, Eastern time.

- Sign-on is by SCRAM password. Scripts never contain a password. The help desk sets each one through the vault after the login exists.

- A login that already exists on the cluster is brought to these settings. Its memberships for other databases are left alone.

| Feed status       | What to do                                                                                                                                                                           |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Active**        | Login and job roles.                                                                                                                                                                 |
| **Pending start** | Start date on or before go-live: the same as Active. Later than go-live: list it in the specification with its job role and start date. It is created on the start date, not before. |
| **Leave**         | Job roles as usual, with the login set to NOLOGIN until the person returns.                                                                                                          |
| **Separated**     | No access. HR offboarding removes what is already on the cluster.                                                                                                                    |

#### 6. Owner role, DBAs and developers

- All objects belong to \<database\>\_owner, which is NOLOGIN.

- The DBA job role is a member of the owner role WITH INHERIT FALSE, SET TRUE. A DBA has to SET ROLE to change an object.

- Application developers have no standing access to production.

#### 7. PUBLIC, functions and new objects

- PUBLIC holds nothing in the database: no CONNECT or TEMPORARY, nothing on schema public, no EXECUTE on our functions.

- Tables, views and sequences the owner role creates later pick up the whole-segment levels without another grant. Functions it creates later are closed to PUBLIC.

#### 8. Duties kept apart

No one person may hold both sides of any of these at contrib or maint:

- Invoices or payments, and refunds.

- Item keys, and scoring.

- Eligibility, and scoring.

#### 9. Access specification

Filed for each database as a workbook and kept with the script that carries it out. It covers:

- every segment with its owner, and every restricted set;

- every access role, what it holds and on which tables or columns;

- job roles against segments and sets, with the level in each;

- every login on the feed with its job roles and login settings, or the reason it has none;

- service accounts;

- the result of the section 8 check.

## certops\_access\_requests.xlsx

[Open the file](inputs/certops_access_requests.xlsx) · Excel workbook, 13 KB

**Sheet: Segment requests**

| CertOps access requests by segment owner |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One line per request. Positions are titles on the HR feed. Collected January 9 to 16, 2026. |   |   |   |   |   |   |   |
| Line | Segment | Segment owner | Submitted | Position(s) | Level | Scope | Owner comment |
| 1 | candidate | Ashley Perez (e1012) | 2026-01-12 | Candidate Services Representative | Enter and correct | Whole segment | Phones and email all day. They log contacts and fix addresses. |
| 2 | candidate | Ashley Perez (e1012) | 2026-01-12 | Candidate Services Supervisor | Enter, correct and remove | Whole segment | Merges duplicate records, so she has to be able to remove. |
| 3 | candidate | Ashley Perez (e1012) | 2026-01-12 | Candidate Services Supervisor | Enter and correct | Restricted set: identity | DOB and ID corrections come to her only. |
| 4 | candidate | Ashley Perez (e1012) | 2026-01-12 | Director, Candidate Services | Look up | Whole segment |   |
| 5 | candidate | Ashley Perez (e1012) | 2026-01-12 | Accommodations Coordinator | Enter and correct | Whole segment | Logs her own contacts. |
| 6 | candidate | Ashley Perez (e1012) | 2026-01-12 | Accommodations Coordinator | Enter, correct and remove | Restricted set: accommodation | This is her queue. Nobody else in my group sees it. |
| 7 | candidate | Ashley Perez (e1012) | 2026-01-12 | Eligibility Reviewer; Lead Eligibility Reviewer; Eligibility Manager | Look up | Whole segment |   |
| 8 | candidate | Ashley Perez (e1012) | 2026-01-12 | Eligibility Reviewer; Lead Eligibility Reviewer; Eligibility Manager | Look up | Restricted set: identity | They match ID to the application. |
| 9 | candidate | Ashley Perez (e1012) | 2026-01-12 | Test Administration Coordinator; Test Administration Manager | Look up | Whole segment |   |
| 10 | candidate | Ashley Perez (e1012) | 2026-01-12 | Test Administration Coordinator; Test Administration Manager | Look up | Restricted set: accommodation | They arrange the room and the extra time. |
| 11 | candidate | Ashley Perez (e1012) | 2026-01-12 | Test Security Analyst | Look up | Whole segment |   |
| 12 | candidate | Ashley Perez (e1012) | 2026-01-12 | Test Security Analyst | Look up | Restricted set: identity | Impersonation checks. |
| 13 | candidate | Ashley Perez (e1012) | 2026-01-12 | Credentialing Specialist; Credentialing Manager | Look up | Whole segment |   |
| 14 | candidate | Ashley Perez (e1012) | 2026-01-12 | Credentialing Specialist; Credentialing Manager | Enter and correct | Tables: name\_change | Name changes arrive with renewals. Other corrections go through my reps. |
| 15 | candidate | Ashley Perez (e1012) | 2026-01-12 | Accounts Receivable Specialist; Staff Accountant | Look up | Tables: person, address | For invoices and refund checks. |
| 16 | candidate | Ashley Perez (e1012) | 2026-01-12 | Conduct Investigator | Look up | Whole segment |   |
| 17 | candidate | Ashley Perez (e1012) | 2026-01-12 | Conduct Investigator | Look up | Restricted set: identity |   |
| 18 | eligibility | Curtis Holmes (e1031) | 2026-01-13 | Eligibility Reviewer | Enter and correct | Whole segment |   |
| 19 | eligibility | Curtis Holmes (e1031) | 2026-01-13 | Lead Eligibility Reviewer; Eligibility Manager | Enter, correct and remove | Whole segment | I cover for the lead, so the same for both of us. |
| 20 | eligibility | Curtis Holmes (e1031) | 2026-01-13 | Candidate Services Representative; Candidate Services Supervisor; Accommodations Coordinator | Look up | Whole segment | Callers ask where their application is. |
| 21 | eligibility | Curtis Holmes (e1031) | 2026-01-13 | Test Administration Coordinator; Test Administration Manager | Look up | Tables: exam\_authorization | Testing windows. |
| 22 | eligibility | Curtis Holmes (e1031) | 2026-01-13 | Credentialing Specialist; Credentialing Manager | Look up | Whole segment |   |
| 23 | eligibility | Curtis Holmes (e1031) | 2026-01-13 | Conduct Investigator | Look up | Whole segment | Falsified hours cases. |
| 24 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Test Development Specialist | Enter and correct | Whole segment |   |
| 25 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Test Development Specialist | Enter and correct | Restricted set: keys |   |
| 26 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Item Bank Administrator | Enter, correct and remove | Whole segment |   |
| 27 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Item Bank Administrator | Enter and correct | Restricted set: keys |   |
| 28 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Copy Editor | Enter and correct | Whole segment | Edits stems and options, leaves review comments. No keys. |
| 29 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Director, Exam Development | Look up | Whole segment |   |
| 30 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Director, Exam Development | Look up | Restricted set: keys |   |
| 31 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Lead Psychometrician; Psychometrician; Contract Psychometrician | Look up | Whole segment |   |
| 32 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Lead Psychometrician; Psychometrician; Contract Psychometrician | Look up | Restricted set: keys | Contractor included. They all key-check. |
| 33 | itembank | Vikram Moretti (e1019) | 2026-01-12 | Lead Psychometrician; Psychometrician | Enter and correct | Tables: item\_stat | They load the statistics after each window. Nobody outside my group and Psychometrics gets into the item bank. |
| 34 | testing | Sergio Romero (e1027) | 2026-01-14 | Test Administration Coordinator | Enter and correct | Whole segment |   |
| 35 | testing | Sergio Romero (e1027) | 2026-01-14 | Test Administration Manager | Enter, correct and remove | Whole segment |   |
| 36 | testing | Sergio Romero (e1027) | 2026-01-14 | Test Security Analyst | Look up | Whole segment |   |
| 37 | testing | Sergio Romero (e1027) | 2026-01-14 | Test Security Analyst | Enter and correct | Tables: irregularity | She writes these up. |
| 38 | testing | Sergio Romero (e1027) | 2026-01-14 | Lead Psychometrician; Psychometrician; Contract Psychometrician | Look up | Whole segment | Response strings for scoring. |
| 39 | testing | Sergio Romero (e1027) | 2026-01-14 | Candidate Services Representative; Candidate Services Supervisor | Look up | Tables: test\_center, appointment |   |
| 40 | testing | Sergio Romero (e1027) | 2026-01-14 | Accommodations Coordinator | Enter and correct | Tables: test\_center, appointment | Books the non-standard seats herself and keeps the separate room counts current. |
| 41 | testing | Sergio Romero (e1027) | 2026-01-14 | Conduct Investigator | Look up | Tables: irregularity |   |
| 42 | scoring | Dmitri Smith (e1045) | 2026-01-09 | Psychometrician | Enter and correct | Whole segment |   |
| 43 | scoring | Dmitri Smith (e1045) | 2026-01-09 | Contract Psychometrician | Look up | Whole segment | Looks only. Her output comes to me and I load it. |
| 44 | scoring | Dmitri Smith (e1045) | 2026-01-09 | Lead Psychometrician | Enter, correct and remove | Whole segment |   |
| 45 | scoring | Dmitri Smith (e1045) | 2026-01-09 | Lead Psychometrician | Run | Function: release\_scores | Me only. |
| 46 | scoring | Dmitri Smith (e1045) | 2026-01-09 | Test Security Analyst | Look up | Whole segment |   |
| 47 | scoring | Dmitri Smith (e1045) | 2026-01-09 | Test Security Analyst | Enter and correct | Tables: score\_hold | Places and lifts holds. |
| 48 | scoring | Dmitri Smith (e1045) | 2026-01-09 | Candidate Services Representative; Candidate Services Supervisor; Credentialing Specialist; Credentialing Manager | Look up | Tables: score\_result |   |
| 49 | scoring | Dmitri Smith (e1045) | 2026-01-09 | Test Development Specialist; Item Bank Administrator; Director, Exam Development | Look up | Tables: form\_analysis |   |
| 50 | credential | Christina Soto (e1052) | 2026-01-13 | Credentialing Specialist | Enter and correct | Whole segment |   |
| 51 | credential | Christina Soto (e1052) | 2026-01-13 | Credentialing Manager | Enter, correct and remove | Whole segment |   |
| 52 | credential | Christina Soto (e1052) | 2026-01-13 | Credentialing Specialist; Credentialing Manager | Run | Function: issue\_certificate |   |
| 53 | credential | Christina Soto (e1052) | 2026-01-13 | Candidate Services Representative; Candidate Services Supervisor | Look up | Whole segment |   |
| 54 | credential | Christina Soto (e1052) | 2026-01-13 | Conduct Investigator | Look up | Whole segment |   |
| 55 | credential | Christina Soto (e1052) | 2026-01-13 | Conduct Investigator | Enter and correct | Tables: status\_history | They add the line when a sanction takes effect. The certificate updates from that. |
| 56 | credential | Christina Soto (e1052) | 2026-01-13 | Accounts Receivable Specialist; Staff Accountant | Look up | Tables: renewal | Matches the renewal fee to the renewal. |
| 57 | finance | Matthew Garrett (e1038) | 2026-01-15 | Accounts Receivable Specialist | Look up | Whole segment |   |

… (23 more rows in the original file)

**Sheet: Restricted sets**

| Restricted sets |   |   |   |   |
|---|---|---|---|---|
| Left out of every other role. A position sees one only if its owner asked for it by name on the first tab. |   |   |   |   |
| Set | Segment | Segment owner | Columns and tables | Reason |
| identity | candidate | Ashley Perez | person.date\_of\_birth, person.ssn\_last4; identity\_document (whole table) | Identity theft exposure |
| accommodation | candidate | Ashley Perez | accommodation\_request, accommodation\_document (whole tables) | Disability and medical information |
| keys | itembank | Vikram Moretti | item.key\_rationale, item\_option.is\_key | Exam security |
| payment\_token | finance | Matthew Garrett | payment.processor\_token, payment.bank\_last4 | Payment processor agreement |
| counsel | conduct | Lars Estrada | counsel\_note (whole table) | Attorney-client privilege |

**Sheet: Service accounts**

| CertOps service accounts |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Agreed with the segment owners January 16, 2026. |   |   |   |   |   |   |
| Login | Used for | Connection limit | Segment | Level | Scope | Note |
| svc\_certops\_portal | Candidate portal and website forms | 60 | candidate | Enter and correct | Whole segment |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | candidate | Enter and correct | Restricted set: identity |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | candidate | Enter and correct | Restricted set: accommodation |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | eligibility | Enter, correct and remove | Whole segment |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | testing | Enter and correct | Tables: test\_center, appointment |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | scoring | Look up | Tables: score\_result |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | credential | Enter and correct | Whole segment |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | finance | Look up | Whole segment |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | finance | Enter and correct | Tables: invoice, payment |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | finance | Enter and correct | Restricted set: payment\_token |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | conduct | Enter and correct | Tables: complaint |   |
| svc\_certops\_portal | Candidate portal and website forms | 60 | ref | Look up | Whole segment |   |
| svc\_sched\_feed | Nightly appointment and session file from the test center vendor | 4 | testing | Enter and correct | Whole segment |   |
| svc\_sched\_feed | Nightly appointment and session file from the test center vendor | 4 | eligibility | Look up | Tables: exam\_authorization |   |
| svc\_sched\_feed | Nightly appointment and session file from the test center vendor | 4 | ref | Look up | Whole segment |   |
| svc\_gl\_export | Sends posted batches to the accounting system | 2 | finance | Look up | Tables: gl\_batch, gl\_line |   |
| svc\_registry\_web | Verify a Credential page | 10 | credential | Look up | Tables: public\_registry (view) |   |
| svc\_bi | Dashboard server | 10 | reporting | Look up | Whole segment |   |
| svc\_backup | pg\_dump, nightly | 2 | (none) | Connect only |   | On the cluster already with pg\_read\_all\_data, which covers the tables |

## certops\_schema.sql

[Open the file](inputs/certops_schema.sql) · SQL code, 87 KB

```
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

… (the rest is in the original file)
```

## hr\_position\_feed\_2026-01-16.csv

[Open the file](inputs/hr_position_feed_2026-01-16.csv) · CSV table, 5 KB

| login | position\_title | department | cost\_center | emp\_type | status | start\_date | end\_date | reports\_to | hr\_note |
|---|---|---|---|---|---|---|---|---|---|
| e1038 | Controller | Finance | 2100 | Reg FT | Active | 2016-08-01 |   | e1005 |   |
| e1089 | Payroll Specialist | Finance | 2100 | Reg FT | Active | 2019-02-11 |   | e1038 |   |
| e1101 | Staff Accountant | Finance | 2100 | Reg FT | Active | 2019-08-19 |   | e1038 |   |
| e1168 | Accounts Receivable Specialist | Finance | 2100 | Reg FT | Active | 2021-11-08 |   | e1038 |   |
| e1246 | Staff Accountant | Finance | 2100 | Reg FT | Active | 2023-12-04 |   | e1038 |   |
| e1274 | Accounts Receivable Specialist | Finance | 2100 | Reg FT | Active | 2025-04-21 |   | e1038 |   |
| c0231 | Conduct Investigator | Legal and Professional Conduct | 2300 | Contract | Active | 2025-10-01 | 2026-09-30 | e1023 |   |
| e1023 | General Counsel | Legal and Professional Conduct | 2300 | Reg FT | Active | 2015-06-08 |   | e1001 |   |
| e1155 | Conduct Investigator | Legal and Professional Conduct | 2300 | Reg FT | Active | 2021-06-21 |   | e1023 |   |
| e1180 | Compliance Analyst | Legal and Professional Conduct | 2300 | Reg FT | Active | 2022-04-04 |   | e1023 |   |
| e1222 | Conduct Paralegal | Legal and Professional Conduct | 2300 | Reg FT | Active | 2023-04-10 |   | e1023 |   |
| c0219 | Application Developer | Data Services | 2500 | Contract | Active | 2025-08-18 | 2026-03-31 | e1057 |   |
| e1057 | Manager, Data Services | Data Services | 2500 | Reg FT | Active | 2017-11-13 |   | e1005 |   |
| e1114 | Database Administrator | Data Services | 2500 | Reg FT | Active | 2019-12-02 |   | e1057 |   |
| e1149 | Reporting Analyst | Data Services | 2500 | Reg FT | Active | 2021-03-29 |   | e1057 |   |
| e1163 | Application Developer | Data Services | 2500 | Reg FT | Active | 2021-09-27 |   | e1057 |   |
| e1191 | Application Support Analyst | Data Services | 2500 | Reg FT | Active | 2022-07-25 |   | e1057 |   |
| e1206 | Help Desk Technician | Data Services | 2500 | Reg FT | Active | 2022-11-07 |   | e1057 |   |
| e1212 | Application Developer | Data Services | 2500 | Reg FT | Active | 2023-01-17 |   | e1057 |   |
| e1233 | Database Administrator | Data Services | 2500 | Reg FT | Active | 2023-07-17 |   | e1057 |   |
| e1249 | Reporting Analyst | Data Services | 2500 | Reg FT | Active | 2024-01-08 |   | e1057 |   |
| e1270 | Application Support Analyst | Data Services | 2500 | Reg FT | Active | 2025-01-06 |   | e1057 |   |
| e1283 | Help Desk Technician | Data Services | 2500 | Reg FT | Active | 2025-09-15 |   | e1057 |   |
| e1012 | Director, Candidate Services | Candidate Services | 4100 | Reg FT | Active | 2014-08-11 |   | e1003 |   |
| e1064 | Candidate Services Supervisor | Candidate Services | 4100 | Reg FT | Active | 2018-03-05 |   | e1012 |   |
| e1118 | Accommodations Coordinator | Candidate Services | 4100 | Reg FT | Leave | 2020-01-21 |   | e1012 | Returns 2026-03-09 |
| e1187 | Candidate Services Representative | Candidate Services | 4100 | Reg FT | Active | 2022-06-13 |   | e1064 |   |
| e1203 | Candidate Services Representative | Candidate Services | 4100 | Reg FT | Separated | 2022-10-03 | 2026-01-09 | e1064 |   |
| e1226 | Candidate Services Representative | Candidate Services | 4100 | Reg FT | Active | 2023-05-15 |   | e1064 |   |
| e1239 | Candidate Services Representative | Candidate Services | 4100 | Reg PT | Active | 2023-09-18 |   | e1064 | 24 hrs/wk |
| e1243 | Administrative Assistant | Candidate Services | 4100 | Reg FT | Active | 2023-10-30 |   | e1012 |   |
| e1251 | Candidate Services Representative | Candidate Services | 4100 | Reg FT | Active | 2024-02-05 |   | e1064 |   |
| e1268 | Candidate Services Representative | Candidate Services | 4100 | Reg FT | Active | 2024-11-12 |   | e1064 |   |
| e1277 | Candidate Services Representative | Candidate Services | 4100 | Reg FT | Active | 2025-06-02 |   | e1064 |   |
| e1291 | Candidate Services Representative | Candidate Services | 4100 | Reg FT | Pending start | 2026-02-17 |   | e1064 | Backfill for e1203 |
| e1031 | Eligibility Manager | Eligibility | 4200 | Reg FT | Active | 2016-04-18 |   | e1003 |   |
| e1096 | Lead Eligibility Reviewer | Eligibility | 4200 | Reg FT | Active | 2019-07-08 |   | e1031 |   |
| e1152 | Eligibility Reviewer | Eligibility | 4200 | Reg FT | Active | 2021-05-24 |   | e1096 |   |
| e1174 | Eligibility Reviewer | Eligibility | 4200 | Reg FT | Active | 2022-01-10 |   | e1096 |   |
| e1230 | Eligibility Reviewer | Eligibility | 4200 | Reg PT | Active | 2023-06-26 |   | e1096 | 20 hrs/wk |
| e1272 | Eligibility Reviewer | Eligibility | 4200 | Reg FT | Active | 2025-03-17 |   | e1096 |   |
| e1019 | Director, Exam Development | Exam Development | 4300 | Reg FT | Active | 2015-01-12 |   | e1003 |   |
| e1083 | Item Bank Administrator | Exam Development | 4300 | Reg FT | Active | 2018-11-26 |   | e1019 |   |
| e1107 | Test Development Specialist | Exam Development | 4300 | Reg FT | Active | 2019-09-30 |   | e1019 |   |
| e1160 | Test Development Specialist | Exam Development | 4300 | Reg FT | Active | 2021-08-16 | 2026-02-13 | e1019 | Resigned, last day per notice |
| e1209 | Copy Editor | Exam Development | 4300 | Reg PT | Active | 2022-12-05 |   | e1019 | 20 hrs/wk |
| e1215 | Test Development Specialist | Exam Development | 4300 | Reg FT | Active | 2023-02-06 |   | e1019 |   |
| e1236 | SME Program Coordinator | Exam Development | 4300 | Reg FT | Active | 2023-08-21 |   | e1019 |   |
| e1264 | Test Development Specialist | Exam Development | 4300 | Reg FT | Active | 2024-09-09 |   | e1019 |   |
| c0207 | Contract Psychometrician | Psychometrics | 4400 | Contract | Active | 2025-07-01 | 2026-06-30 | e1045 | Extended from 2025-12-31 |
| e1045 | Lead Psychometrician | Psychometrics | 4400 | Reg FT | Active | 2017-02-27 |   | e1003 |   |
| e1139 | Psychometrician | Psychometrics | 4400 | Reg FT | Active | 2020-10-05 |   | e1045 |   |
| e1256 | Psychometrician | Psychometrics | 4400 | Reg FT | Active | 2024-05-20 |   | e1045 |   |
| e1027 | Test Administration Manager | Test Administration | 4500 | Reg FT | Active | 2015-10-19 |   | e1003 |   |
| e1125 | Test Administration Coordinator | Test Administration | 4500 | Reg FT | Active | 2020-03-02 |   | e1027 |   |
| e1145 | Test Security Analyst | Test Administration | 4500 | Reg FT | Active | 2021-01-25 |   | e1027 |   |
| e1198 | Test Administration Coordinator | Test Administration | 4500 | Reg FT | Active | 2022-09-12 |   | e1027 |   |
| e1260 | Test Administration Coordinator | Test Administration | 4500 | Reg FT | Active | 2024-07-15 |   | e1027 |   |
| e1052 | Credentialing Manager | Credentialing | 4600 | Reg FT | Active | 2017-09-11 |   | e1003 |   |

… (3 more rows in the original file)

## pgprod02\_roles\_2026-01-20.csv

[Open the file](inputs/pgprod02_roles_2026-01-20.csv) · CSV table, 1 KB

| role\_name | can\_login | superuser | create\_db | create\_role | inherit | conn\_limit | valid\_until | member\_of |
|---|---|---|---|---|---|---|---|---|
| a1114 | t | t | t | t | t | -1 |   |   |
| a1233 | t | t | t | t | t | -1 |   |   |
| ams\_owner | f | f | f | f | t | -1 |   |   |
| ams\_read | f | f | f | f | t | -1 |   |   |
| ams\_write | f | f | f | f | t | -1 |   | ams\_read |
| c0207 | t | f | f | f | t | 3 | 2025-12-31 23:59:59-05 | lms\_read |
| certops\_owner | f | f | f | f | t | -1 |   |   |
| e1038 | t | f | f | f | t | -1 |   | ams\_read |
| e1045 | t | f | f | f | t | 5 |   | lms\_read |
| e1052 | t | f | f | f | t | -1 |   | lms\_read |
| e1057 | t | f | f | f | t | 5 |   | ams\_read lms\_read |
| e1064 | t | f | f | f | t | -1 |   | ams\_write |
| e1101 | t | f | f | f | t | -1 |   | ams\_read |
| e1114 | t | f | f | f | t | 5 |   | pg\_monitor |
| e1118 | t | f | f | f | t | 5 |   | ams\_write |
| e1131 | t | f | f | f | t | 5 |   | lms\_read |
| e1139 | t | f | f | f | t | 10 |   | lms\_read |
| e1149 | t | f | t | f | t | -1 |   | ams\_read lms\_read |
| e1163 | t | f | t | f | t | -1 |   | lms\_read |
| e1168 | t | f | f | f | t | 5 |   | ams\_write |
| e1180 | t | f | f | f | t | 5 |   | ams\_read lms\_read |
| e1191 | t | f | f | f | t | 5 |   | ams\_read |
| e1203 | t | f | f | f | t | 5 |   | ams\_write |
| e1212 | t | f | f | f | t | 5 |   | lms\_read |
| e1233 | t | f | f | f | t | 5 |   | pg\_monitor |
| e1246 | t | f | f | f | t | 5 |   | ams\_read |
| e1249 | t | f | f | f | t | 5 |   | ams\_read lms\_read |
| lms\_owner | f | f | f | f | t | -1 |   |   |
| lms\_read | f | f | f | f | t | -1 |   |   |
| postgres | t | t | t | t | t | -1 |   |   |
| svc\_ams\_app | t | f | f | f | t | 40 |   | ams\_write |
| svc\_backup | t | f | f | f | t | 2 |   | pg\_read\_all\_data |
| svc\_lms\_sync | t | f | f | f | t | 4 |   | lms\_read |
