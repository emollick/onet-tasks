# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DP-07\_masking\_register\_r3.1.xlsx

[Open the file](inputs/DP-07_masking_register_r3.1.xlsx) · Excel workbook, 21 KB

**Sheet: General**

| DP-07  Release Masking Register |   |
|---|---|
| Arizona Allied Crafts Benefit Trust, Fund Office, Phoenix |   |
| Revision | 3.1 |
| Approved | 8 December 2026, Julia Weber, Privacy and Compliance Officer |
| Database | fundoffice (PostgreSQL 16), schema public |
| Scope | Any copy of fundoffice that leaves the Fund Office. The recipient must have a signed business associate agreement. A masked copy is still handled as PHI under that agreement; masking here is for minimum necessary, not de-identification. |
| How to use | The Columns sheet gives one treatment code for every column. The Treatments sheet says what each code does. Null stays null under every treatment unless the treatment says otherwise. Where a table is not marked EMPTY, every row goes out. |
| As-of date | The date of the extract. Ages are in whole years on that date. |
| Person matching | 1. Records with the same SSN, dashes ignored, are the same person.<br>2. Where the SSN is blank, records under the same participant\_id with the same last name, first name and birth date are the same person.<br>The same person carries the same substitute name, SSN and birth date in every table. … |
| Household | A participant with that participant's dependents and beneficiaries. People in a household who share a surname in the source share a substitute surname. |
| Holding between releases | Substitutes for SSN, NAME, MEMNO, TAXID and BANKA stay the same for the same person, employer, provider or account from one release to the next. Birth dates and shifted dates may be redrawn each time. |
| Key material | No substitute may be recoverable from what is released. That rules out plain hashes, fixed offsets and anything else worked out from the real value without a secret. The key, seed or crosswalk stays on the utility host under /srv/dba/secure/dp07, which only the DBA account can read. It is never … |

**Sheet: Columns**

| Table | Column | Type | Null allowed | Class | Treatment | Note |
|---|---|---|---|---|---|---|
| app\_user | app\_user\_id | integer | no | Internal | KEEP |   |
| app\_user | username | varchar(30) | no | Confidential | USER |   |
| app\_user | full\_name | varchar(60) | no | Confidential | USER |   |
| app\_user | email | varchar(80) | no | Confidential | EMAIL |   |
| app\_user | role\_code | varchar(12) | no | Internal | KEEP |   |
| app\_user | password\_hash | varchar(100) | no | Restricted | PWD |   |
| app\_user | is\_active | boolean | no | Internal | KEEP |   |
| app\_user | last\_login | timestamp | yes | Internal | KEEP |   |
| beneficiary | beneficiary\_id | integer | no | Internal | KEEP |   |
| beneficiary | participant\_id | integer | no | Internal | KEEP |   |
| beneficiary | full\_name | varchar(80) | no | Restricted | NAME | Stored LAST, FIRST with a middle initial on some rows. Older designations may carry a maiden name; see Person matching. |
| beneficiary | relationship | char(3) | no | Internal | KEEP |   |
| beneficiary | ssn | varchar(11) | yes | Restricted | SSN | Dashed on rows from the 2014 conversion, undashed since. Keep each row as stored. |
| beneficiary | dob | date | yes | Restricted | DOB |   |
| beneficiary | share\_pct | numeric(5,2) | no | Internal | KEEP |   |
| beneficiary | designation\_date | date | no | Internal | KEEP |   |
| benefit\_plan | plan\_id | smallint | no | Public | KEEP |   |
| benefit\_plan | plan\_code | varchar(10) | no | Public | KEEP |   |
| benefit\_plan | plan\_name | varchar(60) | no | Public | KEEP |   |
| benefit\_plan | plan\_type | varchar(10) | no | Public | KEEP |   |
| benefit\_plan | effective\_date | date | no | Public | KEEP |   |
| call\_note | note\_id | integer | no | Internal | KEEP |   |
| call\_note | participant\_id | integer | no | Internal | KEEP |   |
| call\_note | app\_user\_id | integer | no | Internal | KEEP |   |
| call\_note | note\_ts | timestamp | no | Internal | KEEP |   |
| call\_note | channel | char(3) | no | Internal | KEEP |   |
| call\_note | topic | varchar(12) | no | Internal | KEEP |   |
| call\_note | note\_text | text | no | Restricted | REDACT | Free text typed by staff. |
| change\_log | change\_id | bigint | no | Internal | EMPTY |   |
| change\_log | table\_name | varchar(40) | no | Internal | EMPTY |   |
| change\_log | row\_id | integer | no | Internal | EMPTY |   |
| change\_log | column\_name | varchar(40) | no | Internal | EMPTY |   |
| change\_log | old\_value | text | yes | Restricted | EMPTY | Holds before and after values in clear |
| change\_log | new\_value | text | yes | Restricted | EMPTY |   |
| change\_log | changed\_by | varchar(40) | no | Internal | EMPTY |   |
| change\_log | changed\_at | timestamp | no | Internal | EMPTY |   |
| claim | claim\_id | integer | no | Internal | KEEP |   |
| claim | claim\_no | varchar(11) | no | Restricted | CLMNO |   |
| claim | participant\_id | integer | no | Internal | KEEP |   |
| claim | dependent\_id | integer | yes | Internal | KEEP |   |
| claim | provider\_id | integer | no | Internal | KEEP |   |
| claim | plan\_id | smallint | no | Internal | KEEP |   |
| claim | service\_date | date | no | Restricted | SHIFT |   |
| claim | received\_date | date | no | Restricted | SHIFT |   |
| claim | paid\_date | date | yes | Restricted | SHIFT | Null while pending |
| claim | dx\_code | varchar(8) | no | Restricted | DXSEN | ICD-10-CM |
| claim | proc\_code | varchar(5) | no | Confidential | KEEP |   |
| claim | billed | numeric(9,2) | no | Confidential | KEEP |   |
| claim | allowed | numeric(9,2) | no | Confidential | KEEP |   |
| claim | paid | numeric(9,2) | no | Confidential | KEEP |   |
| claim | claim\_status | char(2) | no | Internal | KEEP |   |
| dependent | dependent\_id | integer | no | Internal | KEEP |   |
| dependent | participant\_id | integer | no | Internal | KEEP |   |
| dependent | relationship | char(3) | no | Internal | KEEP |   |
| dependent | ssn | char(9) | yes | Restricted | SSN | A child of two members is listed under each parent |
| dependent | last\_name | varchar(40) | no | Restricted | NAME |   |
| dependent | first\_name | varchar(30) | no | Restricted | NAME |   |
| dependent | dob | date | no | Restricted | DOB |   |
| dependent | sex | char(1) | no | Confidential | KEEP |   |

… (76 more rows in the original file)

**Sheet: Treatments**

| Code | What is released |
|---|---|
| KEEP | Copy unchanged. |
| EMPTY | Keep the table. Release no rows. |
| SSN | Nine digits: first three 900 to 999, middle two 01 to 49, last four 0001 to 9999. Neither SSA nor IRS issues numbers in that block. One source number gives one substitute wherever it occurs. Two source numbers never share a substitute. Dashes as stored on the row. |
| NAME | Take names from the Names sheet. No name on that sheet occurs in production. Use the first-name list for the recorded sex. Where no record of the person has a sex, use either list. Middle initials are dropped: middle\_init null, and no initial in full\_name. Keep the order, punctuation and case of … |
| NAMEKEY | Rebuild from the substitute last and first names. |
| DOB | A different date that leaves the person's age on the as-of date unchanged. Anyone aged 90 or over gets 1936-06-30. |
| SHIFT | Move the date back by a whole number of days from 1 to 28. Draw the number separately for each participant\_id and use it for every SHIFT date under that participant\_id, including claims for dependents. |
| ADDR | Line 1: an invented house number and street. Line 2: null. |
| CITY | ANYTOWN |
| ZIP3 | First three digits of the real ZIP followed by 00. Where the first three digits are on the ZIP3 sheet, 00000. Always five digits. |
| PHONE | 602 555 followed by four random digits, in the column's stored format. |
| EMAIL | participant: member&lt;participant\_id&gt;@example.com<br>employer: employer&lt;employer\_id&gt;@example.com<br>app\_user: user&lt;app\_user\_id&gt;@example.com |
| MEMNO | AC- and six digits. Unique, and not a number in use in the source. |
| CLMNO | T26- and the claim\_id padded to seven digits. |
| TAXID | 00- and seven digits. Unique across employer and provider. Prefix 00 is never assigned. |
| BANKR | 123456780. It passes the ABA check digit and belongs to no bank. |
| BANKA | Random digits, same length as the source. No two source accounts share a substitute, and none equals a real account number in the source. |
| DXSEN | Codes F10 to F19 (any suffix), B20 and Z21 become R69. All other codes unchanged. |
| ORG | Contractor &lt;employer\_id&gt;, for example Contractor 101. |
| USER | username user&lt;app\_user\_id&gt;, full\_name User &lt;app\_user\_id&gt;. Service accounts the same. |
| PWD | A single exclamation mark. |
| PATH | Rebuild as /scans/&lt;yyyy&gt;/&lt;mm&gt;/&lt;SURNAME&gt;\_&lt;member\_no&gt;\_&lt;doc\_type&gt;\_&lt;doc\_id padded to six&gt;.pdf with the participant's substitute surname and member number. Year and month as in the source path. Surname in capitals, A to Z only. |
| REDACT | Replace each item below, as written in the note, with its tag and leave the rest of the note as typed.<br>\[NAME\] any person: members, family, attorneys, employer contacts, staff. First name alone counts.<br>\[SSN\] whole or last four.<br>\[MEMBER NO\]  \[CLAIM NO\]  \[PHONE\]  \[EMAIL\]<br>\[DATE\] any … |

**Sheet: ZIP3**

- ZIP3 areas with 20,000 people or fewer (HHS guidance, 2000 Census)
- 036
- 059
- 063
- 102
- 203
- 556
- 692
- 790
- 821
- 823
- 830
- 831
- 878
- 879
- 884
- 890
- 893

**Sheet: Names**

| Surname | First name (M) | First name (F) |
|---|---|---|
| ABERNATHY | ALASTAIR | ADELAIDE |
| ALDERSON | ALGERNON | AGATHA |
| APPLEGATE | AMBROSE | ALTHEA |
| ARMITAGE | AMOS | ANASTASIA |
| ASHCROFT | ANSEL | ARABELLA |
| ATWATER | ARCHIBALD | AUGUSTA |
| BAINBRIDGE | ASA | BEATRIX |
| BARROWCLOUGH | AUBREY | BERNICE |
| BASCOMBE | BARNABY | BLYTHE |
| BEAUMONT | BARTHOLOMEW | BRIDGET |
| BELLWETHER | BASIL | CALLIOPE |
| BIRDSALL | BENEDICT | CASSANDRA |
| BLACKTHORN | BERTRAM | CECILY |
| BLENKINSOP | CASPIAN | CHARLOTTE |
| BOLINGBROKE | CEDRIC | CLEMENTINE |
| BRADWELL | CLEMENT | CORDELIA |
| BRAITHWAITE | CORNELIUS | COSIMA |
| BRIARTON | CRISPIN | DAPHNE |
| BROCKLEHURST | CYRUS | DELPHINE |
| BROMLEY | DASHIELL | DOROTHEA |
| BUCKMASTER | DEXTER | EDITH |
| BURLINGAME | EDMUND | ELOISE |
| CALDECOTT | ELIAS | ESTELLE |
| CARMODY | ELLSWORTH | EUGENIA |
| CARRUTHERS | EMMETT | EUPHEMIA |
| CAVANAGH | EPHRAIM | FELICITY |
| CHADBOURNE | EZRA | FLORA |
| CHISHOLM | FERGUS | FRANCESCA |
| CLAYBORNE | FITZROY | GENEVIEVE |
| CLUTTERBUCK | FLETCHER | GERALDINE |
| COLDWATER | GIDEON | GWENDOLYN |
| COPPERFIELD | GILBERT | HARRIET |
| CORNWALLIS | GODFREY | HENRIETTA |
| CRABTREE | HAMISH | HERMIONE |
| CROMWELL | HORATIO | HONORIA |
| CULPEPPER | HUMPHREY | IMOGEN |
| DALRYMPLE | IGNATIUS | IOLANTHE |
| DARLINGTON | INGRAM | ISADORA |
| DEVEREAUX | JASPER | IVY |
| DINWIDDIE | JETHRO | JOSEPHINE |
| DRINKWATER | JULIAN | LAVINIA |
| DUCKWORTH | LAMBERT | LEONORA |
| EARNSHAW | LEANDER | LETTICE |
| EASTERBROOK | LEOPOLD | LILIAN |
| EGGLESTON | LLEWELLYN | LUCINDA |
| ELDERKIN | LUCIAN | MABEL |
| ELLSWORTH | LYSANDER | MARGUERITE |
| ENDICOTT | MAGNUS | MATILDA |
| FAIRWEATHER | MILES | MINERVA |
| FARNSWORTH | MONTAGUE | MIRABEL |
| FEATHERSTONE | MORTIMER | MYRTLE |
| FENWICK | NEVILLE | NERISSA |
| FIELDING | NORBERT | OCTAVIA |
| FITZWILLIAM | OBADIAH | OPHELIA |
| FOTHERGILL | OSWALD | OTTOLINE |
| FROBISHER | PERCIVAL | PENELOPE |
| GAINSBOROUGH | PHINEAS | PETRONELLA |
| GALBRAITH | QUENTIN | PHILIPPA |
| GATHERCOLE | REGINALD | PHOEBE |

… (106 more rows in the original file)

**Sheet: Revisions**

| Rev | Date | Change | By |
|---|---|---|---|
| 1.0 | 2023-03-14 | First issue. Covered participant and dependent only. | J. Weber |
| 2.0 | 2024-09-30 | Added claim, pension\_payee and document\_index. | J. Weber |
| 3.0 | 2026-11-16 | All 14 tables. Person matching and household rules added. Names sheet checked against production. | J. Weber, T. Jimenez |
| 3.1 | 2026-12-08 | change\_log set to EMPTY. Z21 added to DXSEN. | J. Weber |

## Goldberg\_2026-12-10\_test\_data\_request.eml

[Open the file](inputs/Goldberg_2026-12-10_test_data_request.eml) · email, 2 KB

```
From: Sara Goldberg <sgoldberg@ocotillobendsoftware.com>
To: Wanda Alexander <walexander@aacbtrust.org>
Cc: Timothy Jimenez <tjimenez@aacbtrust.org>
Date: Thu, 10 Dec 2026 14:37:08 -0700
Subject: Member portal test data: what we need from fundoffice

Wanda,

The BAA is countersigned and filed, so we are ready for the masked copy. Our test environment opens Monday, December 21.

Format
- One plain SQL file, UTF-8, named fundoffice_vendor_20261130.sql.
- We load it into an empty database on PostgreSQL 16.15 with: psql -X -v ON_ERROR_STOP=1 -f <file>. The first error stops the load.
- Our server has none of your roles. Please leave out owner and grant/revoke statements.
- Same schema as production: all 14 tables, the eligible-member view, the trigger, indexes and constraints. Please keep your internal ID values as they are, since our test scripts join on them.

What the portal tests rely on
- Sign-in uses member number, last four of SSN and date of birth.
- The household page lists a member with dependents and beneficiaries. A spouse who is also a member has to come up as the same person in both places.
- Age rules: dependents leave at 26, early retirement opens at 55, Medicare coordination starts at 65.
- The direct deposit page rejects any routing number that fails the ABA check digit.
- Claims history sorts by service date and shows days from receipt to payment.
- Staff search runs over the call notes, so we need readable text in that field.
- Document links are built from the path in document_index.

After this first load we would like a refresh in the first week of each month. Testers keep lists of members they work with, so a member should keep the same name, member number and SSN from one refresh to the next.

Your secure transfer folder is open. Nothing by email, please.

Sara Goldberg
Project Manager
Ocotillo Bend Software, Tempe
```

## MDR-1\_release\_record.docx

[Open the file](inputs/MDR-1_release_record.docx) · Word document, 38 KB

Arizona Allied Crafts Benefit Trust, Fund Office. One record for each masked copy that leaves the office. Required by DP-07. Form rev. 11/2026.

#### 1. Release

| Service request no.                      |     |
|------------------------------------------|-----|
| Recipient and purpose                    |     |
| Register revision applied                |     |
| As-of date                               |     |
| Source file name                         |     |
| Source file SHA-256                      |     |
| Release file name                        |     |
| Release file SHA-256                     |     |
| Script name and version                  |     |
| Location of key or crosswalk (path only) |     |
| Date prepared                            |     |

#### 2. Row counts

| **Table**          | **Source rows** | **Release rows** | **Difference** | **Reason for any difference** |
|--------------------|-----------------|------------------|----------------|-------------------------------|
| local_union        |                 |                  |                |                               |
| benefit_plan       |                 |                  |                |                               |
| app_user           |                 |                  |                |                               |
| employer           |                 |                  |                |                               |
| participant        |                 |                  |                |                               |
| dependent          |                 |                  |                |                               |
| beneficiary        |                 |                  |                |                               |
| pension_payee      |                 |                  |                |                               |
| hours_contribution |                 |                  |                |                               |
| provider           |                 |                  |                |                               |
| claim              |                 |                  |                |                               |
| call_note          |                 |                  |                |                               |
| document_index     |                 |                  |                |                               |
| change_log         |                 |                  |                |                               |

#### 3. Control totals

| **Total**                                                   | **Source** | **Release** |
|-------------------------------------------------------------|------------|-------------|
| hours_contribution.hours                                    |            |             |
| hours_contribution.amount                                   |            |             |
| claim.billed                                                |            |             |
| claim.allowed                                               |            |             |
| claim.paid                                                  |            |             |
| pension_payee.monthly_amount                                |            |             |
| beneficiary.share_pct                                       |            |             |
| Participants ACT / RET / COB / TRM / DEC                    |            |             |
| Distinct SSNs across participant, dependent and beneficiary |            |             |

#### 4. Checks on the release file

Run against the finished release file, not the working copy. Exceptions is the number of rows or values that fail.

| **No.** | **Check**                                                                                  | **Exceptions** | **How it was checked** |
|---------|--------------------------------------------------------------------------------------------|----------------|------------------------|
| 1       | Loads into an empty PostgreSQL 16 database with ON_ERROR_STOP on                           |                |                        |
| 2       | No owner or privilege statements                                                           |                |                        |
| 3       | No source SSN, member number, claim number, phone, email, tax ID or account number present |                |                        |
| 4       | SSN substitutes in the permitted block, one for one with source                            |                |                        |
| 5       | Same person carries the same name, SSN and birth date in every table                       |                |                        |
| 6       | Household surnames hold together                                                           |                |                        |
| 7       | Ages on the as-of date unchanged; 90 and over set to 1936-06-30                            |                |                        |
| 8       | SHIFT dates: one offset per participant, 1 to 28 days back                                 |                |                        |
| 9       | ZIP3 rule, including the listed areas                                                      |                |                        |
| 10      | Sensitive diagnosis codes replaced                                                         |                |                        |
| 11      | call_note text read after redaction                                                        |                |                        |
| 12      | document_index paths agree with participant                                                |                |                        |
| 13      | change_log empty                                                                           |                |                        |

#### 5. Notes

Exceptions accepted, or anything the reviewer needs to know. Write "none" if none.

| Notes |     |
|-------|-----|

#### 6. Sign-off

| **Role**                                    | **Name**    | **Signature** | **Date** |
|---------------------------------------------|-------------|---------------|----------|
| Prepared by, Database Administrator         |             |               |          |
| Reviewed by, Privacy and Compliance Officer | Julia Weber |               |          |

## fundoffice\_20261130.sql

[Open the file](inputs/fundoffice_20261130.sql) · SQL code, 1.2 MB

```
--
-- PostgreSQL database dump
--

\restrict cgRbRbG6ValZIsUHgrfH3e2qf9Q1wV4FSCzEzHC3vyToJVd3qX56atpPEeetvj5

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
-- Name: fn_log_participant_change(); Type: FUNCTION; Schema: public; Owner: fund_admin
--

CREATE FUNCTION public.fn_log_participant_change() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
DECLARE
  o jsonb := to_jsonb(OLD);
  n jsonb := to_jsonb(NEW);
  c text;
BEGIN
  FOREACH c IN ARRAY ARRAY['ssn','last_name','first_name','dob','address1','city','zip','home_phone','mobile_phone','email','elig_status'] LOOP
    IF o ->> c IS DISTINCT FROM n ->> c THEN
      INSERT INTO public.change_log (table_name, row_id, column_name, old_value, new_value, changed_by, changed_at)
      VALUES ('participant', NEW.participant_id, c, o ->> c, n ->> c, session_user, now());
    END IF;
  END LOOP;
  RETURN NEW;
END;
$$;


ALTER FUNCTION public.fn_log_participant_change() OWNER TO fund_admin;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: app_user; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.app_user (
    app_user_id integer NOT NULL,
    username character varying(30) NOT NULL,
    full_name character varying(60) NOT NULL,
    email character varying(80) NOT NULL,
    role_code character varying(12) NOT NULL,
    password_hash character varying(100) NOT NULL,
    is_active boolean NOT NULL,
    last_login timestamp(0) without time zone
);


ALTER TABLE public.app_user OWNER TO fund_admin;

--
-- Name: beneficiary; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.beneficiary (
    beneficiary_id integer NOT NULL,
    participant_id integer NOT NULL,
    full_name character varying(80) NOT NULL,
    relationship character(3) NOT NULL,
    ssn character varying(11),
    dob date,
    share_pct numeric(5,2) NOT NULL,
    designation_date date NOT NULL,
    CONSTRAINT ck_beneficiary_share CHECK (((share_pct > (0)::numeric) AND (share_pct <= (100)::numeric))),
    CONSTRAINT ck_beneficiary_ssn CHECK (((ssn)::text ~ '^([0-9]{9}|[0-9]{3}-[0-9]{2}-[0-9]{4})$'::text))
);


ALTER TABLE public.beneficiary OWNER TO fund_admin;

--
-- Name: COLUMN beneficiary.ssn; Type: COMMENT; Schema: public; Owner: fund_admin
--

COMMENT ON COLUMN public.beneficiary.ssn IS 'Dashed where loaded from the 2014 conversion, undashed since';


--
-- Name: benefit_plan; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.benefit_plan (
    plan_id smallint NOT NULL,
    plan_code character varying(10) NOT NULL,
    plan_name character varying(60) NOT NULL,
    plan_type character varying(10) NOT NULL,
    effective_date date NOT NULL
);


ALTER TABLE public.benefit_plan OWNER TO fund_admin;

--
-- Name: call_note; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.call_note (
    note_id integer NOT NULL,
    participant_id integer NOT NULL,
    app_user_id integer NOT NULL,
    note_ts timestamp(0) without time zone NOT NULL,
    channel character(3) NOT NULL,
    topic character varying(12) NOT NULL,
    note_text text NOT NULL
);


ALTER TABLE public.call_note OWNER TO fund_admin;

--
-- Name: change_log; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.change_log (
    change_id bigint NOT NULL,
    table_name character varying(40) NOT NULL,
    row_id integer NOT NULL,
    column_name character varying(40) NOT NULL,
    old_value text,
    new_value text,
    changed_by character varying(40) NOT NULL,
    changed_at timestamp(0) without time zone NOT NULL
);


ALTER TABLE public.change_log OWNER TO fund_admin;

--
-- Name: TABLE change_log; Type: COMMENT; Schema: public; Owner: fund_admin
--

COMMENT ON TABLE public.change_log IS 'Written by trg_participant_change. Do not edit by hand.';


--
-- Name: change_log_change_id_seq; Type: SEQUENCE; Schema: public; Owner: fund_admin
--

ALTER TABLE public.change_log ALTER COLUMN change_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.change_log_change_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: claim; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.claim (
    claim_id integer NOT NULL,
    claim_no character varying(11) NOT NULL,
    participant_id integer NOT NULL,
    dependent_id integer,
    provider_id integer NOT NULL,
    plan_id smallint NOT NULL,
    service_date date NOT NULL,
    received_date date NOT NULL,
    paid_date date,
    dx_code character varying(8) NOT NULL,
    proc_code character varying(5) NOT NULL,
    billed numeric(9,2) NOT NULL,
    allowed numeric(9,2) NOT NULL,
    paid numeric(9,2) NOT NULL,
    claim_status character(2) NOT NULL,
    CONSTRAINT ck_claim_dates CHECK (((received_date >= service_date) AND ((paid_date IS NULL) OR (paid_date >= received_date))))
);


ALTER TABLE public.claim OWNER TO fund_admin;

--
-- Name: dependent; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.dependent (
    dependent_id integer NOT NULL,
    participant_id integer NOT NULL,
    relationship character(3) NOT NULL,
    ssn character(9),
    last_name character varying(40) NOT NULL,
    first_name character varying(30) NOT NULL,
    dob date NOT NULL,
    sex character(1) NOT NULL,
    cov_start date NOT NULL,
    cov_end date,
    CONSTRAINT ck_dependent_rel CHECK ((relationship = ANY (ARRAY['SPS'::bpchar, 'CHD'::bpchar, 'DIS'::bpchar]))),
    CONSTRAINT ck_dependent_ssn CHECK ((ssn ~ '^[0-9]{9}$'::text))
);


ALTER TABLE public.dependent OWNER TO fund_admin;

--
-- Name: COLUMN dependent.relationship; Type: COMMENT; Schema: public; Owner: fund_admin
--

COMMENT ON COLUMN public.dependent.relationship IS 'SPS spouse, CHD child to 26, DIS disabled adult child';


--
-- Name: document_index; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.document_index (
    doc_id integer NOT NULL,
    participant_id integer NOT NULL,
    doc_type character varying(8) NOT NULL,
    file_path character varying(160) NOT NULL,
    scanned_on date NOT NULL,
    page_count smallint NOT NULL
);


ALTER TABLE public.document_index OWNER TO fund_admin;

--
-- Name: employer; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.employer (
    employer_id integer NOT NULL,
    employer_name character varying(80) NOT NULL,
    fein character varying(10) NOT NULL,
    contact_name character varying(60),
    contact_email character varying(80),
    contact_phone character varying(12),
    address1 character varying(60) NOT NULL,
    city character varying(30) NOT NULL,
    state character(2) NOT NULL,
    zip character varying(10) NOT NULL,
    cba_local_id smallint NOT NULL,
    status_code character(3) NOT NULL,
    last_report_month date,
    CONSTRAINT ck_employer_fein CHECK (((fein)::text ~ '^[0-9]{2}-[0-9]{7}$'::text)),
    CONSTRAINT ck_employer_status CHECK ((status_code = ANY (ARRAY['ACT'::bpchar, 'DLQ'::bpchar, 'INA'::bpchar])))
);


ALTER TABLE public.employer OWNER TO fund_admin;

--
-- Name: COLUMN employer.status_code; Type: COMMENT; Schema: public; Owner: fund_admin
--

COMMENT ON COLUMN public.employer.status_code IS 'ACT active, DLQ delinquent in contributions, INA inactive';


--
-- Name: hours_contribution; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.hours_contribution (
    contribution_id integer NOT NULL,
    participant_id integer NOT NULL,
    employer_id integer NOT NULL,
    work_month date NOT NULL,
    hours numeric(6,2) NOT NULL,
    rate numeric(6,3) NOT NULL,
    amount numeric(9,2) NOT NULL,
    received_date date NOT NULL
);


ALTER TABLE public.hours_contribution OWNER TO fund_admin;

--
-- Name: local_union; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.local_union (
    local_id smallint NOT NULL,
    local_no character varying(8) NOT NULL,
    trade character varying(40) NOT NULL,
    hall_city character varying(30) NOT NULL,
    contribution_rate numeric(6,3) NOT NULL
);


ALTER TABLE public.local_union OWNER TO fund_admin;

--
-- Name: participant; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.participant (
    participant_id integer NOT NULL,
    member_no character(9) NOT NULL,
    ssn character(9) NOT NULL,
    last_name character varying(40) NOT NULL,
    first_name character varying(30) NOT NULL,
    middle_init character(1),
    suffix character varying(4),
    name_key character varying(72) NOT NULL,
    dob date NOT NULL,
    sex character(1) NOT NULL,
    marital_status character(1) NOT NULL,
    address1 character varying(60) NOT NULL,
    address2 character varying(30),
    city character varying(30) NOT NULL,
    state character(2) NOT NULL,
    zip character varying(10) NOT NULL,
    home_phone character(10),
    mobile_phone character(10),
    email character varying(80),
    local_id smallint NOT NULL,
    initiation_date date NOT NULL,
    elig_status character(3) NOT NULL,
    date_of_death date,
    created_at timestamp(0) without time zone NOT NULL,
    updated_at timestamp(0) without time zone NOT NULL,
    CONSTRAINT ck_participant_dod CHECK (((elig_status = 'DEC'::bpchar) OR (date_of_death IS NULL))),
    CONSTRAINT ck_participant_elig CHECK ((elig_status = ANY (ARRAY['ACT'::bpchar, 'RET'::bpchar, 'COB'::bpchar, 'TRM'::bpchar, 'DEC'::bpchar]))),
    CONSTRAINT ck_participant_member_no CHECK ((member_no ~ '^AC-[0-9]{6}$'::text)),
    CONSTRAINT ck_participant_name_key CHECK (((name_key)::text = (((last_name)::text || ','::text) || (first_name)::text))),
    CONSTRAINT ck_participant_ssn CHECK ((ssn ~ '^[0-9]{9}$'::text)),
    CONSTRAINT ck_participant_zip CHECK (((zip)::text ~ '^[0-9]{5}(-[0-9]{4})?$'::text))
);


ALTER TABLE public.participant OWNER TO fund_admin;

--
-- Name: COLUMN participant.name_key; Type: COMMENT; Schema: public; Owner: fund_admin
--

COMMENT ON COLUMN public.participant.name_key IS 'Search key: LAST,FIRST';


--
-- Name: pension_payee; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.pension_payee (
    payee_id integer NOT NULL,
    participant_id integer NOT NULL,
    benefit_option character varying(6) NOT NULL,
    monthly_amount numeric(9,2) NOT NULL,
    effective_date date NOT NULL,
    pay_method character(3) NOT NULL,
    routing_no character(9),
    account_no character varying(17),
    account_type character(1),
    CONSTRAINT ck_payee_bank CHECK ((((pay_method = 'ACH'::bpchar) AND (routing_no IS NOT NULL) AND (account_no IS NOT NULL)) OR ((pay_method = 'CHK'::bpchar) AND (routing_no IS NULL) AND (account_no IS NULL))))
);


ALTER TABLE public.pension_payee OWNER TO fund_admin;

--
-- Name: provider; Type: TABLE; Schema: public; Owner: fund_admin
--

CREATE TABLE public.provider (
    provider_id integer NOT NULL,
    provider_name character varying(80) NOT NULL,
    npi character(10) NOT NULL,
    tin character varying(10) NOT NULL,
    specialty character varying(30) NOT NULL,
    city character varying(30) NOT NULL,
    state character(2) NOT NULL,
    in_network boolean NOT NULL
);


ALTER TABLE public.provider OWNER TO fund_admin;

--
-- Name: v_eligible_member; Type: VIEW; Schema: public; Owner: fund_admin
--

CREATE VIEW public.v_eligible_member AS
 SELECT p.participant_id,
    p.member_no,
    p.name_key,
    p.dob,
    p.elig_status,
    l.local_no,
    ( SELECT count(*) AS count
           FROM public.dependent d
          WHERE ((d.participant_id = p.participant_id) AND (d.cov_end IS NULL))) AS covered_dependents
   FROM (public.participant p
     JOIN public.local_union l USING (local_id))
  WHERE (p.elig_status = ANY (ARRAY['ACT'::bpchar, 'RET'::bpchar, 'COB'::bpchar]));


ALTER VIEW public.v_eligible_member OWNER TO fund_admin;

--
-- Data for Name: app_user; Type: TABLE DATA; Schema: public; Owner: fund_admin
--

COPY public.app_user (app_user_id, username, full_name, email, role_code, password_hash, is_active, last_login) FROM stdin;
1	trahman	Tammy Rahman	trahman@aacbtrust.org	MGR	$2b$12$pfOQKjtL.ykCPUFhbhxWNxvgzxQjFLHogH3NoIdSe5xZvrlZBh.gX	t	2026-11-27 16:40:09
2	walexander	Wanda Alexander	walexander@aacbtrust.org	MGR	$2b$12$Fz5OxgIxveCpSDSa1GbHC813149S7Xi8L0ZVN0.2OJ9Mj7RrQx5Qx	t	2026-11-20 11:20:46
3	jscott	Jack Scott	jscott@aacbtrust.org	CLAIMS	$2b$12$LoGiwzy8fwNg4xavBd8x16ZE9ZBWcDXOL9a0vMVSkIutxdwKaS0md	t	2026-11-27 13:37:41
4	dtidwell	Doris Tidwell	dtidwell@aacbtrust.org	CLAIMS	$2b$12$PPH.JX8jCrQ/UG7tyKsGgJwAGxA6eupoce355uj4rN/EfIIrAiKUX	t	2026-11-28 16:30:21
5	acarroll	Alexis Carroll	acarroll@aacbtrust.org	MEMBER	$2b$12$bldCAa0v/LB.UbmoLbRMlgoLaK96XtS2kMhEgBUdMVJ4mBOPNP17R	t	2026-11-28 12:27:47
6	jknight	Judy Knight	jknight@aacbtrust.org	PENSION	$2b$12$Dagr3CHfscS.ZElmzaKoF.Uz6k03wV7F1/HN8Lgf5RM5BIBOzehpb	t	2026-11-23 11:26:55
7	tjimenez	Timothy Jimenez	tjimenez@aacbtrust.org	SYSADM	$2b$12$wua5xETk/CJdEkDDFDKZHiTxEyT/7TEAbxIdqE8diLDG9YU/o2Zvu	t	2026-11-29 17:47:10
8	jweber	Julia Weber	jweber@aacbtrust.org	PRIVACY	$2b$12$VFQJI2.vRS2rXSH0AoMZWeUv0JXefppyBGmkRm6HrBZT6R8.MhiSk	t	2026-11-24 08:00:28
9	rpacheco	Rosalva Pacheco	rpacheco@aacbtrust.org	MEMBER	$2b$12$YSis9LjC7DVBa8wpcGmeJc1nMqvTXQmYhP0x1dT8Ikr8x73GMkdEL	t	2026-11-23 10:38:48
10	dwhitcomb	Dean Whitcomb	dwhitcomb@aacbtrust.org	CONTRIB	$2b$12$eCmjMEQC4Kq.SDq0ehbiRbWBig2ednryhkeT7EZOvIzefC9gJhvjd	t	2026-11-26 12:49:24
11	mybarra	Marisol Ybarra	mybarra@aacbtrust.org	MEMBER	$2b$12$zUIJl/hDL2JoT9hxGyX601LCeXyGovFnUqeRwS2sS216LvcqaE//o	t	2026-11-30 17:51:04
12	clindqvist	Curtis Lindqvist	clindqvist@aacbtrust.org	PENSION	$2b$12$fydcYJuBswUoV8liWWt4Puzm.CgqCu6vALmnaL8qmm0q8ilOIC7NB	f	2024-03-07 08:32:33
13	bosorio	Brenda Osorio	bosorio@aacbtrust.org	CLAIMS	$2b$12$NM9hUiu62hG7PXf0pVD1GeTO2N0LSNipKoX50EQnNsBprjStj7/EC	t	2026-11-21 07:02:09
14	nfarrow	Neil Farrow	nfarrow@aacbtrust.org	CONTRIB	$2b$12$uD4cu8Lm71xeO/BlzMWnOkn6WufUBZGsgvxDKGyHbKp0ISgN1Nu/a	f	2022-06-30 11:50:34
15	ycordero	Yvette Cordero	ycordero@aacbtrust.org	MEMBER	$2b$12$7x7PVCh5BQrVSwA5FTFaGTUr/eX3jSF00FTa7L/UQ3b9Fw732.OE4	t	2026-11-22 09:23:45
16	gstroud	Glenn Stroud	gstroud@aacbtrust.org	CLAIMS	$2b$12$Lx9aItpCVsgU001NQylX4uoX3zsfLJ1zcorPKU5MJ3qGm/8KyAvw3	f	2024-05-09 09:00:31
17	svc_lockbox	svc_lockbox	dba@aacbtrust.org	SERVICE	$2b$12$YRFiighvuL94XpXLPnN9l7T3ifezsHDda596cqjrrM.G3IEAjBl.c	t	2026-11-30 02:15:00
18	svc_claimimport	svc_claimimport	dba@aacbtrust.org	SERVICE	$2b$12$0qIg318tm2uo9pUiLL7dTqziRvouUfyRStsqEPNstIIkqFagf11ZL	t	2026-11-30 02:15:01
19	svc_reports	svc_reports	dba@aacbtrust.org	SERVICE	$2b$12$GhPSDjDwaJz2Ixjy3/.Qi1YjmUdAmbOTNqUcsoIlegoBS6AN5YxYm	t	2026-11-30 02:15:02
\.


--
-- Data for Name: beneficiary; Type: TABLE DATA; Schema: public; Owner: fund_admin
--

COPY public.beneficiary (beneficiary_id, participant_id, full_name, relationship, ssn, dob, share_pct, designation_date) FROM stdin;
7001	20011	BEGAY, JUSTIN	CHD	526-09-5208	2004-02-09	100.00	2012-06-14
7002	20020	WILLIAMS, DAVID E	CHD	600-68-1768	2005-11-15	100.00	2012-03-08
7003	20024	GUTIERREZ, SCOTT D	CHD	527276903	\N	50.00	2026-01-03
7004	20024	GUTIERREZ, ALEXIS	CHD	545658603	2008-01-04	50.00	2026-01-03
7005	20028	JAMES, SCOTT	SPS	600-41-5205	1982-04-20	100.00	2006-08-06
7006	20037	KELLY, ANGELA	PAR	552583713	1952-12-14	50.00	2017-04-25
7007	20037	KELLY, CARMEN	PAR	585373604	1952-12-16	50.00	2017-04-25
7008	20038	ROBERTS, LARRY	CHD	764-41-0138	1988-09-24	100.00	2000-12-02
7009	20043	SOTO, ABIGAIL	CHD	527-10-7387	2003-08-23	100.00	2005-04-04
7010	20047	GUERRERO, KATHLEEN	SPS	525787975	\N	100.00	2026-09-21
7011	20051	PHILLIPS, MASON	CHD	\N	\N	100.00	2001-11-18
7012	20053	HALL, JACK	CHD	601-38-9414	2000-12-08	34.00	2007-03-11
7013	20053	HALL, GUADALUPE	CHD	527-31-8435	2001-12-24	33.00	2007-03-11
7014	20053	HALL, JEAN R	CHD	\N	2000-12-22	33.00	2007-03-11
7015	20058	RAMIREZ, SCOTT R	SPS	504682575	2006-01-01	100.00	2026-02-04
7016	20060	GUTIERREZ, OLIVIA	OTH	765-36-7016	1976-06-02	100.00	2000-11-01
7017	20064	JOHNSON, GRACE	SPS	\N	1989-06-24	100.00	2026-08-06
7018	20070	HARRIS, GABRIEL	PAR	\N	1965-04-15	100.00	2025-10-03
7019	20072	ORTIZ, DOROTHY N	SPS	526-73-5924	1970-12-01	100.00	2014-01-16
7020	20075	VALENZUELA, ANTHONY J	SPS	545-11-6842	1973-10-02	100.00	2011-05-02
7021	20077	HOLT, RUBEN	PAR	601-36-6699	1929-05-20	100.00	2014-09-25
7022	20081	MARTINEZ, FAITH	SIB	\N	1975-12-20	100.00	2003-09-16
7023	20084	BENALLY, TIFFANY	CHD	601-77-5246	1981-02-18	50.00	2005-08-19
7024	20084	DUNN, PATRICK	CHD	552-31-7635	1985-08-03	50.00	2005-08-19
7025	20087	JOHNSON, RYAN B	SPS	526795521	1962-08-07	100.00	2016-09-18
7026	20096	HOWARD, GLORIA B	CHD	601434561	2013-07-03	100.00	2023-11-29
7027	20098	COOK, JASMINE R	SPS	552321457	1945-10-22	100.00	2024-11-20
7028	20108	SANCHEZ, ANGELA M	SPS	526-14-4189	1980-11-11	100.00	2003-01-04
7029	20111	DELGADO, LETICIA	SPS	526586012	\N	100.00	2015-08-25
7030	20118	ORTIZ, PATRICIA	CHD	765631594	2020-11-04	100.00	2023-05-14
7031	20122	QUINN, ROBERT	CHD	170-44-0031	2001-07-23	50.00	2002-06-17
7032	20122	QUINN, JOSE	CHD	\N	2001-04-18	50.00	2002-06-17
7033	20125	ENOS, MARY G	SPS	527-57-3124	1941-11-01	100.00	2014-12-02
7034	20129	JONES, AMANDA	PAR	\N	1945-10-11	100.00	1998-01-03
7035	20133	CAMPBELL, ERNEST	CHD	526-32-0305	1996-07-23	50.00	2011-11-15
7036	20133	HARRIS, MATTHEW	CHD	764-44-6404	1998-08-20	50.00	2011-11-15
7037	20135	ALLEN, LEROY	CHD	601-12-8585	2004-06-06	100.00	2004-10-29
7038	20146	MARTINEZ, AMANDA	CHD	416-91-6552	2004-10-27	34.00	2011-04-06
7039	20146	MARTINEZ, MARY	CHD	526-23-5191	2011-01-04	33.00	2011-04-06
7040	20146	MARTINEZ, HAROLD B	CHD	600-13-1297	2007-07-06	33.00	2011-04-06
7041	20149	MARTINEZ, AMANDA	CHD	601-61-7718	2000-05-17	50.00	2002-06-09
7042	20149	YOUNG, ERIC	CHD	\N	\N	50.00	2002-06-09
7043	20152	ALLEN, BARBARA F	CHD	525-50-0234	2001-01-07	100.00	2002-04-03
7044	20160	GOMEZ, RICARDO	OTH	\N	1951-02-15	100.00	2026-07-23
7045	20162	MILLER, LAURA A	CHD	\N	2024-01-30	50.00	2024-11-25
7046	20162	MYERS, MARK	CHD	527996336	2022-07-02	50.00	2024-11-25
7047	20164	HARRIS, TYLER	SPS	765511544	1941-12-21	100.00	2024-04-03
7048	20167	GUTIERREZ, THOMAS	SPS	\N	1957-06-24	100.00	2006-09-15
7049	20178	PRICE, JERRY M	SPS	526-17-2084	1981-07-13	100.00	2003-01-13
7050	20179	PHILLIPS, ELENA	SPS	527-56-5733	1977-11-20	100.00	2004-11-21
7051	20183	BROWN, BRANDON M	SPS	545-85-9953	1978-07-09	100.00	2009-11-01
7052	20186	SANCHEZ, FAITH	SPS	527581967	1981-10-01	100.00	2023-04-19
7053	20190	ROSS, DOUGLAS	CHD	585383269	2018-10-30	100.00	2020-08-29
7054	20191	ACOSTA, ARTURO	CHD	764653223	\N	50.00	2019-06-27
7055	20191	REED, JERRY	CHD	527236474	\N	50.00	2019-06-27
7056	20195	STEWART, NATALIE	SPS	526-02-7707	1981-07-06	100.00	2005-11-10
7057	20199	TAYLOR, SHIRLEY	SPS	527303864	1994-02-02	100.00	2026-08-27
7058	20200	VEGA, FRANK	PAR	600-49-7632	1949-02-04	100.00	1998-01-28
7059	20205	RUIZ, FAITH	SPS	600-39-5762	1960-01-16	100.00	2009-03-21
7060	20206	ACOSTA, RUTH R	SPS	530452331	2003-01-17	100.00	2023-11-12
7061	20211	MARTIN, GLORIA	CHD	607027335	2016-05-17	100.00	2018-03-30
7062	20212	MARTINEZ, FAITH	OTH	\N	1992-02-13	100.00	2018-06-09
7063	20217	DVORAK, KAREN	CHD	\N	1968-05-28	100.00	2017-01-27
7064	20224	PRICE, BRIAN	PAR	114-27-0284	1942-04-20	50.00	2013-01-20
7065	20224	PRICE, WILLIAM	PAR	\N	1943-10-31	50.00	2013-01-20
7066	20229	EDWARDS, AMY	SIB	601333791	1963-07-18	100.00	2018-06-18
7067	20230	HERNANDEZ, JOHN	SPS	527-48-5658	1974-02-17	100.00	2000-09-10
7068	20238	ROBERTS, JASMINE	OTH	601519594	1987-11-20	100.00	2020-12-11
7069	20241	GUTIERREZ, VERONICA	SPS	645223312	1973-01-19	100.00	2022-09-23
7070	20244	EVANS, DANIELLE	CHD	585-53-0296	1976-06-01	100.00	2013-09-16
7071	20252	JOHNSON, CARLOS	CHD	527727003	2017-11-25	100.00	2022-03-09
7072	20256	CRUZ, LARRY	SIB	527-99-6091	\N	100.00	2010-01-08
7073	20257	MARTINEZ, ALEXIS E	SPS	\N	1984-05-01	100.00	2013-04-27
7074	20262	BROOKS, ANTONIO	CHD	600-40-0883	\N	100.00	2000-09-05
7075	20263	RUIZ, YOLANDA	OTH	527-64-0639	1929-10-31	100.00	2007-03-11
7076	20266	ORTIZ, ANGELA	PAR	\N	\N	100.00	2026-01-04
7077	20271	JONES, MARK D	SPS	552031170	1947-08-03	100.00	2022-07-14
7078	20274	RUIZ, KATHLEEN F	SPS	928793166	1957-09-21	100.00	2022-01-10
7079	20275	GARCIA, RICHARD	CHD	526945160	2024-05-17	100.00	2026-09-13
7080	20281	STEWART, BETTY G	SPS	\N	1974-07-21	100.00	2005-10-18
7081	20285	GUTIERREZ, JERRY	CHD	526-18-6792	1967-04-06	100.00	2001-07-09
7082	20289	HUGHES, ELENA L	SPS	527271183	\N	100.00	2023-03-04
7083	20298	ORTIZ, DOUGLAS F	CHD	184-73-0913	2002-09-13	50.00	2007-06-03
7084	20298	ORTIZ, CARLOS	CHD	545-94-2993	2003-09-01	50.00	2007-06-03
7085	20299	LUJAN, MICHAEL F	SPS	545318824	1969-09-03	100.00	2023-06-06
7086	20304	PARKER, JEAN R	CHD	\N	2012-07-02	34.00	2025-06-08
7087	20304	PARKER, JERRY M	CHD	525546814	2023-09-21	33.00	2025-06-08
7088	20304	PARKER, JACK D	CHD	545105344	\N	33.00	2025-06-08
7089	20306	FITZGERALD, JASMINE L	SPS	527843227	\N	100.00	2024-07-01
7090	20310	FOSTER, WALTER F	CHD	526873398	2005-01-17	50.00	2021-09-22
7091	20310	FOSTER, NORMA	CHD	\N	2002-10-05	50.00	2021-09-22
7092	20312	PEREZ, APRIL	SPS	765060953	1968-11-21	100.00	2021-12-02
7093	20314	SULLIVAN, ADAM	SPS	530087435	1951-09-06	100.00	2015-09-10
7094	20322	WATSON, FAITH	SPS	038606501	1963-09-14	100.00	2016-11-28
7095	20325	FLORES, CHELSEA	PAR	176225754	1928-09-08	100.00	2024-07-01
7096	20327	ADAMS, ANTONIO C	SPS	764027367	1988-06-23	100.00	2022-03-18
7097	20330	TRAN, MELISSA	SPS	600-25-8585	1935-12-13	100.00	2010-03-20
7098	20337	GARCIA, ANA	SPS	924708178	1962-03-05	100.00	2018-02-03
7099	20339	GOMEZ, REBECCA L	CHD	601513366	2015-05-30	100.00	2015-07-08
7100	20342	ORTIZ FAMILY TRUST	TRU	\N	\N	100.00	2019-11-16
7101	20344	BACA, JEAN C	SPS	922785101	1968-04-01	100.00	2022-06-04
7102	20349	ESTATE OF DONNA MENDOZA	EST	\N	\N	100.00	2009-09-17
7103	20351	RAMIREZ, PAMELA	SIB	600150946	1976-04-17	100.00	2020-01-27
7104	20356	REED, ALBERTO	PAR	364522338	\N	100.00	2026-01-20
7105	20361	VALENZUELA, OLIVIA F	SPS	601-95-8431	1970-08-29	100.00	1999-08-15
7106	20362	LOPEZ, ROSE	SPS	552405073	1974-01-27	100.00	2023-09-09
7107	20369	EDWARDS, GUADALUPE B	CHD	585-28-5893	2004-09-02	50.00	2009-03-03
7108	20369	GONZALEZ, GABRIEL	CHD	527-65-5415	2004-06-25	50.00	2009-03-03
7109	20373	FOSTER, JACK	SIB	\N	\N	50.00	2005-03-28
7110	20373	MYERS, HECTOR	SIB	\N	1953-01-19	50.00	2005-03-28
7111	20376	JONES, STEVEN	PAR	\N	1929-09-16	100.00	1998-12-17
7112	20379	LEWIS, MARK	CHD	601470555	1984-12-28	100.00	2015-08-20
7113	20380	YAZZIE, VERONICA	PAR	130-78-7657	1933-05-14	100.00	1998-02-08
7114	20383	GARCIA, MIA	SPS	526097454	2006-01-01	100.00	2025-09-14
7115	20386	FLORES, TYLER L	CHD	545073900	2017-07-30	100.00	2025-12-21
7116	20391	GARCIA, IRMA	PAR	527-22-3067	1930-01-10	100.00	2001-02-13
7117	20394	JOHNSON, PAMELA	CHD	525-39-4485	2002-06-27	50.00	2005-04-04
7118	20394	JOHNSON, LUIS	CHD	526-83-5999	2004-06-20	50.00	2005-04-04
7119	20399	GOMEZ, ROBERT	CHD	120-81-2800	1976-06-28	50.00	2008-12-18
7120	20399	FITZGERALD, JESUS	CHD	\N	1981-09-23	50.00	2008-12-18
7121	20402	CRUZ, STEPHANIE	OTH	\N	1994-06-01	100.00	2025-12-30
7122	20405	FLORES, LORENA L	SPS	525813784	1971-06-23	100.00	2026-05-10
7123	20407	SANCHEZ, PATRICIA F	SPS	530-35-2737	1962-06-04	100.00	2000-12-23
7124	20415	SMITH, LINDA D	SPS	764-14-4153	1951-08-16	100.00	2006-07-12
7125	20417	TURNER, RAY	SIB	\N	1970-02-23	100.00	2014-11-14
7126	20419	TURNER, ROSA	CHD	\N	2017-03-27	50.00	2026-03-30
7127	20419	TURNER, HANNAH	CHD	206125895	2024-08-18	50.00	2026-03-30
7128	20424	DUNN, JUSTIN E	SPS	599612803	1983-04-03	100.00	2015-07-31
7129	20432	BURKE, BRIAN	SPS	526741324	2006-11-03	100.00	2020-11-29
7130	20434	MILLER, EMMA	CHD	600298505	2010-09-23	50.00	2016-10-28
7131	20434	MILLER, JOY	CHD	\N	2009-08-02	50.00	2016-10-28
7132	20438	RUIZ, KEVIN	CHD	194-07-4978	2005-07-23	50.00	2009-01-07
7133	20438	RUIZ, NATALIE	CHD	545-22-4476	2008-08-16	50.00	2009-01-07
7134	20444	HERNANDEZ, JOHN	CHD	349432904	2012-03-25	100.00	2022-03-09
7135	20448	LUJAN, LETICIA	PAR	545-54-5151	1929-09-21	100.00	2006-05-10
7136	20449	RIVERA, KATHLEEN	SPS	525-28-6352	\N	100.00	2009-02-27
7137	20453	YAZZIE, OLIVIA	SPS	601-19-1608	\N	100.00	2010-07-22
7138	20456	LOPEZ, ERIC	CHD	\N	\N	100.00	2013-02-18
7139	20460	TURNER, JOHN R	SPS	600120347	1954-12-31	100.00	2023-05-22
7140	20461	ROGERS, MANUEL	PAR	552805646	1973-05-12	100.00	2025-09-02
7141	20466	TURNER, JEAN	CHD	\N	2004-10-11	50.00	2005-02-06
7142	20466	TURNER, FRANCISCO	CHD	765-47-5180	2004-04-30	50.00	2005-02-06
7143	20470	MURPHY FAMILY TRUST	TRU	\N	\N	100.00	2008-04-22
7144	20473	FIGUEROA, GARY A	CHD	\N	2015-12-28	100.00	2023-01-28
7145	20479	VALENZUELA, JASMINE	CHD	765438460	2014-06-25	100.00	2022-10-23
7146	20484	JACKSON, STEPHANIE C	SPS	071391214	1985-10-28	100.00	2018-11-03
7147	20485	WILLIAMS, VERNON	SPS	526900555	1984-01-02	100.00	2026-02-10
7148	20489	GUERRERO, EVELYN L	SPS	527874944	2006-01-01	100.00	2026-11-15
7149	20492	GRAY, RAY	SIB	\N	2002-05-11	100.00	2023-04-21
7150	20494	WILLIAMS, CAROL	SPS	995-76-9838	1961-02-26	100.00	2008-11-09
7151	20497	HARRIS, GARY	CHD	\N	2023-05-17	50.00	2025-09-04
7152	20497	VALENZUELA, WALTER	CHD	552921902	2023-05-17	50.00	2025-09-04
7153	20501	NUÑEZ, PATRICIA F	CHD	\N	2023-06-08	50.00	2026-09-09
7154	20501	NUÑEZ, MARY	CHD	580646938	2024-01-13	50.00	2026-09-09
7155	20505	LEE, DYLAN	CHD	601861045	2022-11-30	50.00	2025-09-05
7156	20505	MARTINEZ, LINDA	CHD	552637251	\N	50.00	2025-09-05
7157	20510	RODRIGUEZ, JORGE	SPS	957838675	1983-10-07	100.00	2025-01-23
7158	20517	VARGAS, SUSAN	CHD	600-10-0823	2008-10-05	100.00	2012-07-03
7159	20520	NUÑEZ, TYLER J	SPS	\N	2002-11-30	100.00	2024-12-07
7160	20526	MURPHY, LUIS	CHD	552-74-1054	2006-05-11	50.00	2008-02-15
7161	20526	MURPHY, HANNAH	CHD	\N	2005-12-21	50.00	2008-02-15
7162	20528	RIVERA, ERIC A	CHD	530656821	2006-05-06	100.00	2024-10-29
7163	20532	COLLINS, RONALD H	SPS	526-15-0327	\N	100.00	2009-05-09
7164	20533	HANSEN, SANDRA G	CHD	\N	2003-10-23	34.00	2024-09-30
7165	20533	HANSEN, LARRY	CHD	\N	2002-08-11	33.00	2024-09-30
7166	20533	HANSEN, EUGENE J	CHD	330509074	2003-10-11	33.00	2024-09-30
7167	20538	WILLIAMS, ALICE	SPS	526845041	1991-08-01	100.00	2019-11-01
7168	20539	RIVERA, ALEXIS	SPS	525568150	1964-02-18	100.00	2026-08-05
7169	20548	DVORAK, GUADALUPE	SPS	\N	1942-03-17	100.00	2009-01-03
7170	20555	EDWARDS, GABRIEL L	CHD	\N	2001-08-14	50.00	2005-05-14
7171	20555	PEREZ, LEROY	CHD	\N	2003-11-06	50.00	2005-05-14
7172	20565	CAMPBELL, DONNA	SPS	545195012	1991-10-27	100.00	2026-09-28
7173	20568	FLORES, ASHLEY	CHD	764517182	2016-08-10	50.00	2026-01-07
7174	20568	FLORES, IRMA	CHD	558627865	2024-05-12	50.00	2026-01-07
7175	20571	WHITE, SHARON	CHD	600486088	2010-07-23	34.00	2015-04-14
7176	20571	WHITE, ASHLEY E	CHD	585979019	2014-11-11	33.00	2015-04-14
7177	20571	WHITE, CHARLES A	CHD	526256583	2006-04-14	33.00	2015-04-14
7178	20572	MENDOZA, CARLOS	CHD	765-70-5573	2004-07-10	100.00	2010-03-28
7179	20577	MITCHELL, SHIRLEY	SIB	765678080	1975-01-14	100.00	2019-04-16
7180	20578	VEGA, RONALD	SPS	527-91-9882	1970-06-16	100.00	2012-07-23
7181	20582	RIVERA, BRANDON	CHD	526555608	\N	50.00	2020-05-02
7182	20582	RIVERA, ASHLEY	CHD	600518632	2007-09-03	50.00	2020-05-02
7183	20584	YOUNG, BETTY C	CHD	430-75-4623	2002-08-27	100.00	2005-07-19
7184	20589	COOK, ANGEL	CHD	585239382	\N	100.00	2023-07-27
7185	20592	SCOTT, MIGUEL	SIB	764-83-3998	\N	100.00	2005-05-01
7186	20594	NUÑEZ, MARIA L	SPS	585-01-1777	1967-11-16	100.00	2003-07-15
7187	20600	CRUZ, PATRICK	SPS	600-35-7116	1943-12-25	100.00	2005-07-02
7188	20603	NEZ, BETTY G	SPS	526045439	1974-06-28	100.00	2023-04-01
7189	20605	HANSEN, SANDRA	PAR	\N	1973-05-05	100.00	2025-03-21
7190	20611	GARCIA, MIA	SPS	526-52-6152	1954-11-02	100.00	2001-07-23
7191	20616	HERNANDEZ, JERRY M	SPS	525328869	1981-06-06	100.00	2025-12-03
7192	20617	YAZZIE, ABIGAIL B	SPS	601341910	2006-01-01	100.00	2026-02-05
7193	20622	NGUYEN, AMY	CHD	\N	\N	100.00	2004-03-04
7194	20627	MORGAN, STEVEN	PAR	\N	1967-12-09	100.00	2009-12-28
7195	20634	LEE, JORGE	SPS	526419660	2000-08-18	100.00	2025-11-12
7196	20636	GARCIA, MICHAEL	SIB	600596394	1993-03-07	50.00	2020-07-17
7197	20636	GOMEZ, CHRISTINE	SIB	526395003	1984-12-31	50.00	2020-07-17
7198	20638	ORTIZ, WALTER	SPS	525460477	2003-08-08	100.00	2022-11-14
7199	20643	MORALES, LINDA	SPS	527370405	2001-01-24	100.00	2026-11-10
7200	20651	HERNANDEZ, ANGELA	SIB	530532134	\N	100.00	2025-11-25
7201	20655	HILL, CARMEN	SPS	545819990	1988-12-16	100.00	2025-01-25
7202	20658	RIVERA, DOROTHY	OTH	764945223	1994-11-28	100.00	2018-12-27
7203	20661	ANDERSON, LUIS	OTH	276-87-2517	\N	100.00	2014-06-03
7204	20662	GARCIA, ANTHONY	OTH	585-51-8544	1941-02-11	100.00	2004-09-30
7205	20665	RUIZ, DEBORAH G	SPS	530-04-6696	\N	100.00	2002-09-16
7206	20674	VALENZUELA, SILVIA	OTH	\N	2006-01-14	100.00	2026-03-05
7207	20679	REYES, LUIS	SIB	526868967	\N	50.00	2024-09-01
7208	20679	MORGAN, MATTHEW	SIB	601527726	1984-04-25	50.00	2024-09-01
7209	20682	WHITE, FAITH A	SPS	331-35-7671	1982-01-17	100.00	2010-10-08
7210	20684	HOWARD, GARY	SIB	\N	1992-04-10	100.00	2016-11-09
7211	20687	KOWALSKI, SOPHIA	CHD	600074598	2008-12-14	100.00	2022-07-24
7212	20691	RODRIGUEZ, GLORIA	SPS	545-34-0055	1952-12-29	100.00	2000-04-29
7213	20697	KING, MARIA	OTH	533-68-3502	1968-02-14	100.00	2003-04-18
7214	20699	REED, VERNON	OTH	526185253	1956-05-06	100.00	2019-04-07
7215	20703	GARCIA, LEROY	PAR	526-22-6248	1950-10-30	100.00	1999-08-15
7216	20705	LEE, LARRY	OTH	527-04-0858	\N	100.00	2006-09-08
7217	20709	SANCHEZ, ERIC	CHD	585817479	2019-06-05	50.00	2025-08-18
7218	20709	MURPHY, RUBEN	CHD	271054395	2023-01-20	50.00	2025-08-18
7219	20711	VARGAS, JASMINE	OTH	764998276	\N	100.00	2017-08-28
7220	20715	GUERRERO, REBECCA M	CHD	552843270	2004-12-03	50.00	2015-10-03
7221	20715	GUERRERO, BRANDON	CHD	530855714	2001-06-01	50.00	2015-10-03
7222	20717	GUTIERREZ, YOLANDA	OTH	545839680	1962-11-10	50.00	2018-06-24
7223	20717	GUTIERREZ, RAYMOND	OTH	527378285	\N	50.00	2018-06-24
7224	20719	HANSEN, DYLAN B	CHD	\N	2012-07-19	100.00	2024-06-18
7225	20722	DIAZ, AMY	PAR	\N	1932-09-06	100.00	2000-11-14
7226	20729	GARCIA, STEPHANIE	SPS	526-71-8176	\N	100.00	2002-10-03
7227	20731	JACKSON, ROSA H	SPS	765228155	1978-09-16	100.00	2026-11-08
7228	20734	LOPEZ, HANNAH	SIB	527805794	1980-06-19	50.00	2026-05-03
7229	20734	LOPEZ, CHARLES	SIB	530775847	\N	50.00	2026-05-03
7230	20738	ALLEN, JASMINE	CHD	527463212	2015-03-30	100.00	2015-04-19
7231	20741	JACKSON, BARBARA C	CHD	065-26-5410	2001-10-11	100.00	2004-09-03
7232	20744	RIVERA, THOMAS J	CHD	412-90-0332	2002-08-28	100.00	2008-12-21
7233	20746	ORTIZ, STEPHANIE	SPS	527196249	1947-01-07	100.00	2015-12-23
7234	20749	CRUZ FAMILY TRUST	TRU	\N	\N	100.00	2023-04-18
7235	20754	RUIZ, JOY	CHD	526238826	2011-08-26	34.00	2026-10-01
7236	20754	RUIZ, LAURA L	CHD	585087070	2019-09-14	33.00	2026-10-01
7237	20754	RUIZ, FRANCISCO	CHD	765239029	2018-10-01	33.00	2026-10-01
7238	20757	VALENZUELA, CYNTHIA	SPS	765733080	1992-08-07	100.00	2024-12-12
7239	20761	EDWARDS, JORGE	CHD	526759644	2004-06-09	50.00	2019-03-08
7240	20761	SANCHEZ, DANIELLE	CHD	601217216	2004-04-03	50.00	2019-03-08
7241	20766	GREEN, SHIRLEY	SPS	552417315	1955-11-17	100.00	2024-09-29
7242	20767	DE LA CRUZ, ROBERT	CHD	600-69-6965	2002-02-28	100.00	2003-04-12
7243	20771	GUTIERREZ, JOY	CHD	525538389	\N	100.00	2025-04-18
7244	20775	HALL, NATHAN	SPS	552-10-7076	1951-06-30	100.00	2014-04-07
7245	20776	KOWALSKI, FAITH	SPS	552-92-1420	1986-03-06	100.00	2008-11-24
7246	20781	TSOSIE, ANA	SPS	600245291	1980-03-13	100.00	2023-12-19
7247	20787	HERNANDEZ, SUSAN C	SPS	\N	1978-11-16	100.00	2016-04-17
7248	20789	ADAMS, RICHARD	CHD	764614054	\N	100.00	2017-02-13
7249	20794	WATSON, RAY	CHD	525235812	\N	100.00	2023-08-06
7250	20797	WARD, MASON	OTH	219425006	1979-12-02	50.00	2016-02-25
7251	20797	RUIZ, RYAN	OTH	526052165	1978-03-16	50.00	2016-02-25
7252	20802	WILLIAMS, JERRY G	CHD	526259573	2004-08-22	100.00	2022-02-02
7253	20808	SMITH, EMILY	SIB	\N	\N	100.00	2010-10-17
7254	20811	GOMEZ, BRIAN	PAR	530-68-4905	1944-06-02	100.00	2012-11-05
7255	20814	EDWARDS, ABIGAIL	CHD	321802475	2014-03-01	100.00	2015-02-12
7256	20817	PEÑA, ALBERTO	OTH	527-62-4793	1966-12-21	50.00	2013-05-21
7257	20817	MUÑOZ, ROBERT	OTH	764-01-2360	1949-04-08	50.00	2013-05-21
7258	20818	DAVIS, RAUL	SPS	525669019	2006-07-11	100.00	2026-09-08
7259	20822	BENALLY, GRACE	CHD	525-04-5115	1999-03-09	100.00	2007-05-14
7260	20826	RIVERA, MIA	SPS	764321741	1974-09-17	100.00	2015-05-06
7261	20829	JENSEN, SOPHIA	SPS	764129494	1970-05-21	100.00	2021-01-26
7262	20832	PEREZ, ANTHONY	SPS	\N	1977-01-03	100.00	2007-11-20
7263	20838	RUIZ, WILLIAM A	CHD	545216310	\N	50.00	2026-04-05
7264	20838	RUIZ, GABRIEL D	CHD	526094921	2008-04-07	50.00	2026-04-05
7265	20841	NELSON, CAROL	SPS	526167415	1968-12-17	100.00	2024-01-05
7266	20845	JONES, MELISSA	OTH	\N	\N	100.00	2022-12-15
7267	20849	BURKE, RAUL	SPS	526351078	1993-07-26	100.00	2025-01-25
7268	20853	WHITE, ROSE	SPS	764324204	1959-04-08	100.00	2020-12-17
7269	20854	SMITH-REYES, WALTER	PAR	\N	1954-10-19	100.00	2010-03-05
7270	20859	JOHNSON, JOHN	PAR	545094108	1963-07-26	100.00	2020-01-14
7271	20865	PARKER, DIEGO	CHD	526856457	2018-03-19	50.00	2025-11-28
7272	20865	PARKER, VERONICA	CHD	527862507	2025-03-12	50.00	2025-11-28
7273	20871	CRUZ, PATRICK T	SPS	527753228	1963-05-11	100.00	2024-09-18
7274	20872	GUTIERREZ, LEROY	OTH	\N	1965-10-01	100.00	2019-03-12
7275	20875	ESTATE OF RUBEN JONES	EST	\N	\N	100.00	2026-07-25
7276	20879	FOSTER, LINDA	SPS	764102475	1994-01-05	100.00	2024-04-19
7277	20882	MILLER, ALICE	CHD	526141180	2016-04-07	100.00	2018-06-07
7278	20884	HALL, VIRGINIA	SPS	527235939	\N	100.00	2023-12-16
7279	20888	GARCIA-LUNA, CHELSEA A	SPS	527054330	1999-03-14	100.00	2026-09-24
7280	20890	BROOKS, ARTURO	PAR	\N	1941-08-03	100.00	1998-01-11
7281	20894	WRIGHT, YOLANDA J	CHD	764-05-4162	1987-02-23	100.00	2003-07-17
7282	20902	ANDERSON, MARIA F	CHD	\N	2014-02-18	100.00	2026-07-03
7283	20911	SANCHEZ, RICHARD	CHD	764-54-9274	2004-05-01	50.00	2009-05-05
7284	20911	SANCHEZ, NANCY	CHD	\N	2004-03-31	50.00	2009-05-05
7285	20916	PEÑA, CHRISTINE	SPS	526822670	1942-09-02	100.00	2024-04-13
7286	20928	LEWIS, VERONICA	SIB	160-03-9000	1977-03-21	100.00	1999-01-18
7287	20931	TURNER, ALICE	SPS	526859489	1940-11-03	100.00	2016-02-27
7288	20932	EVANS, ETHAN	SPS	530655653	1978-04-11	100.00	2020-04-09
7289	20936	WILSON, ABIGAIL	SPS	310-39-2620	\N	100.00	2012-02-05
7290	20939	RICHARDSON, DYLAN	CHD	764663383	2004-12-07	100.00	2018-06-09
7291	20945	YAZZIE, CAROL	SPS	552-52-3401	1963-01-29	100.00	2002-06-26
7292	20949	FLORES, THOMAS	SPS	601187540	\N	100.00	2022-12-10
7293	20950	DIAZ, VERONICA F	CHD	526-99-9936	2002-03-27	50.00	2006-02-15
7294	20950	DIAZ, ALICE	CHD	527-13-5203	2004-04-27	50.00	2006-02-15
7295	20954	LONG, RONALD	SIB	526590106	\N	100.00	2016-08-23
7296	20961	COOK, WALTER	SPS	525-33-3999	1962-05-25	100.00	2014-10-08
7297	20972	ESTATE OF DEBORAH SALAZAR	EST	\N	\N	100.00	2010-04-02
7298	20977	BEGAY, MARY G	SPS	526955776	1999-09-02	100.00	2019-03-20
7299	20981	MORRIS, DOROTHY	SPS	585-84-7643	\N	100.00	2011-01-15
7300	20991	STEWART, LETICIA	SPS	765-71-2085	1969-07-17	100.00	2012-10-17
7301	20994	BROWN, AMY	PAR	552774877	1931-03-05	100.00	2019-10-10
7302	20997	GREEN, DOROTHY A	SPS	526525602	1954-12-26	100.00	2017-04-23
7303	21003	RICHARDSON, NORMA	SPS	440152110	1966-10-25	100.00	2015-07-29
7304	21008	GREEN, FAITH	SPS	764-46-8365	1945-07-23	100.00	2004-10-31
7305	21011	MORALES, RONALD	CHD	526752375	2004-12-16	50.00	2020-02-10
7306	21011	MORALES, RAY	CHD	764212440	1997-06-03	50.00	2020-02-10
7307	21017	LEWIS, APRIL	PAR	\N	1934-01-30	100.00	2004-12-02
7308	21020	SANCHEZ, MIA	SPS	\N	1956-04-15	100.00	2010-01-21
7309	21034	RUIZ, BRANDON	CHD	526786223	\N	50.00	2019-03-09
7310	21034	DIAZ, MIGUEL B	CHD	194094838	\N	50.00	2019-03-09
7311	21039	RODRIGUEZ, ISABELLA	SPS	585-96-5532	1972-05-10	100.00	1999-04-29
7312	21042	MYERS, MASON	PAR	\N	\N	50.00	2026-08-30
7313	21042	VARGAS, KEVIN	PAR	527630342	1970-02-06	50.00	2026-08-30
7314	21046	VALENZUELA, JOY	SPS	268037930	1947-02-06	100.00	2020-01-05
7315	21049	KING, MANUEL	OTH	765504663	1972-11-02	100.00	2024-02-27
7316	21052	LUJAN, BARBARA L	CHD	585-49-0363	2003-05-04	100.00	2012-08-21
7317	21056	THOMAS, ALBERTO	CHD	545986324	2014-02-12	100.00	2019-06-21
7318	21058	JAMES, GARY	SIB	037-73-7035	\N	100.00	2014-08-19
7319	21061	VALENZUELA, CAROL	SPS	525-41-6747	1979-09-29	100.00	2012-03-18
7320	21065	LEWIS, CYNTHIA	PAR	600-17-7869	1928-03-17	100.00	2010-07-01
7321	21072	MARTINEZ, NANCY J	SPS	545-62-3945	1970-11-24	100.00	1998-03-04
7322	21075	ROSS, CYNTHIA	SPS	525-46-8325	1944-03-18	100.00	2013-08-10
7323	21081	MYERS, NATALIE E	SPS	526965066	1994-09-21	100.00	2026-10-19
7324	21082	PETROVIC, HANNAH	SPS	526-63-7815	1952-10-16	100.00	2005-03-18
7325	21086	BAILEY, BETTY B	SPS	527-25-0693	1970-11-18	100.00	2013-03-12
7326	21089	PEREZ, AMANDA S	SPS	530193432	1975-02-09	100.00	2026-01-23
7327	21091	DAVIS, ROSA D	SPS	765-15-4484	1971-07-02	100.00	2001-06-30
7328	21094	SANCHEZ, JESSICA	SIB	\N	1971-06-13	100.00	2002-03-07
7329	21097	YAZZIE, ALEXIS J	SPS	527-45-2218	1977-01-11	100.00	2011-10-10
7330	21102	TORRES, KAREN	PAR	527-15-0457	1941-02-16	100.00	2000-01-17
7331	21104	VARGAS, GRACE	SPS	530109759	1995-05-07	100.00	2025-12-12
7332	21109	RUIZ, DOROTHY	CHD	765716778	2014-06-22	100.00	2022-10-12
7333	21115	GALLAGHER, LETICIA	CHD	527193615	2017-03-14	100.00	2018-10-22
7334	21120	WILLIAMS, DOUGLAS	PAR	601407933	1980-12-16	50.00	2026-10-05
7335	21120	WILLIAMS, CHELSEA	PAR	\N	1976-11-03	50.00	2026-10-05
7336	21121	KOWALSKI, LINDA	SPS	601-65-0760	1963-04-06	100.00	2013-10-20
7337	21126	QUINN, ELENA	SIB	\N	2008-12-08	100.00	2026-01-24
7338	21127	SALAZAR, VIRGINIA	SPS	601-38-6635	1948-06-03	100.00	1998-02-25
7339	21133	ESTATE OF LEROY WHITE	EST	\N	\N	100.00	2000-12-05
7340	21138	MORGAN, JUSTIN E	CHD	601337921	2002-03-21	50.00	2019-08-05
7341	21138	SANCHEZ, DEBORAH	CHD	530694499	2003-02-01	50.00	2019-08-05
7342	21140	GARCIA, STEPHANIE	SPS	530-80-4030	1977-07-17	100.00	2003-06-09
7343	21147	THOMAS, ABIGAIL	PAR	552-33-0311	1944-08-04	50.00	2002-08-16
7344	21147	VAN DYKE, MARK	PAR	525-03-9289	1946-04-03	50.00	2002-08-16
7345	21149	DE LEON, MARIA	SPS	525297409	2000-08-21	100.00	2024-04-12
7346	21153	MCDONALD, RAY	SIB	585969710	1940-10-03	100.00	2025-09-07
7347	21154	NUÑEZ, REBECCA M	CHD	765042323	2023-11-06	100.00	2026-02-02
7348	21158	BENNETT, EMMA	SPS	\N	1997-02-19	100.00	2024-12-30
7349	21162	COLLINS, DONNA	SPS	545-43-2741	1964-04-15	100.00	2000-02-18
7350	21172	JENSEN, SANDRA	CHD	525886654	2011-10-11	50.00	2023-02-06
7351	21172	ORTIZ, RUTH E	CHD	601773632	\N	50.00	2023-02-06
7352	21177	SMITH, JEAN	CHD	525613709	2014-12-22	100.00	2016-04-17
7353	21179	JOHNSON, THERESA	SPS	400-46-7112	1977-06-14	100.00	2008-11-21
7354	21181	LUJAN, JOY J	SPS	600873503	1963-12-11	100.00	2015-10-09
7355	21184	HERNANDEZ, MARIA	SPS	\N	1958-05-16	100.00	2017-03-04
7356	21188	CARTER, JASMINE	SPS	486-50-6893	\N	100.00	1998-09-21
7357	21192	AGUILAR, PATRICIA	SIB	600555685	1949-03-23	100.00	2018-06-14
7358	21195	RAMIREZ, NATALIE	CHD	\N	2005-05-17	50.00	2016-12-20
7359	21195	RAMIREZ, ARTURO	CHD	764840725	2011-05-18	50.00	2016-12-20
7360	21196	RICHARDSON, REBECCA	SIB	\N	1985-12-06	50.00	2014-01-18
7361	21196	ADAMS, HECTOR	SIB	\N	1985-09-03	50.00	2014-01-18
7362	21200	CASTRO, ANTHONY	SPS	\N	1956-11-25	100.00	2018-10-09
7363	21202	PHILLIPS, EVELYN R	CHD	601514003	2020-05-30	100.00	2020-08-17
7364	21206	COLLINS, DANIELLE	OTH	585834485	1948-08-04	100.00	2022-12-12
7365	21209	KELLY, HAROLD	CHD	764083141	2025-03-03	50.00	2025-07-15
7366	21209	KELLY, NANCY	CHD	525365182	2016-10-25	50.00	2025-07-15
7367	21212	SOTO, CARLOS	SIB	765045037	1994-05-10	100.00	2021-03-31
7368	21219	DAVIS, JESUS	PAR	350-62-3248	1943-09-26	100.00	2000-03-25

… (the rest is in the original file)
```
