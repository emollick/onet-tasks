-- vat_build.sql
-- AccessTrack database, first release. Requirements REQ-2026-041 version 1.2 with the answers to OI-1 to OI-5.
-- Built to DPS-014 revision 6. Explained in AccessTrack_database_design.docx and AccessTrack_data_dictionary.xlsx.
--
-- Run once, as a superuser, in an empty PostgreSQL 16 database named vat:
--     createdb vat
--     psql -X -v ON_ERROR_STOP=1 -d vat -f vat_build.sql
-- Everything is one transaction: after an error nothing is left behind. Roles that already exist on the
-- server, for example from a second test database, are kept.
--
-- Afterwards the DBAs
--   1. set passwords for svc_vat_app and svc_vat_feed (this script sets none),
--   2. load the facility list:
--        \copy vat_stage.facility_list (facility_no, facility_name, fac_type, region_code, region_name, city, state, stations, open_date, time_zone) from 'facility_list.csv' csv header
--        select vat_stage.load_facility_list('facility_list.csv');
--   3. enter the first application administrator, who enters everyone else in the application:
--        insert into vat.app_user (network_login, first_name, last_name, email, user_role_code) values (..., 'APP_ADMIN');
--   4. add the network logins of the quality analysts to vat_quality_analyst, and those of Information Security to vat_auditor.

\set ON_ERROR_STOP on
SET client_min_messages = warning;

BEGIN;

DO $$
BEGIN
  IF current_setting('server_version_num')::int / 10000 <> 16 THEN
    RAISE EXCEPTION 'This script is for PostgreSQL 16, the server is %', current_setting('server_version');
  END IF;
END
$$;

-- ================================================================================================
-- 1. Roles
-- ================================================================================================
DO $$
DECLARE
  v_role text;
BEGIN
  -- Group roles, without login.
  FOREACH v_role IN ARRAY ARRAY[
    'vat_owner',
    'vat_access_nurse',
    'vat_clinic_viewer',
    'vat_region_manager',
    'vat_center_coord',
    'vat_quality_analyst',
    'vat_him_specialist',
    'vat_app_admin',
    'vat_feed',
    'vat_auditor'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = v_role) THEN
      EXECUTE format('CREATE ROLE %I NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS', v_role);
    END IF;
  END LOOP;
  -- Logins, without password.
  FOREACH v_role IN ARRAY ARRAY['svc_vat_app', 'svc_vat_feed'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = v_role) THEN
      EXECUTE format('CREATE ROLE %I LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS', v_role);
    END IF;
  END LOOP;
END
$$;
COMMENT ON ROLE vat_owner IS 'AccessTrack. Owns every object. Nobody connects as it.';
COMMENT ON ROLE vat_access_nurse IS 'AccessTrack. Clinic access nurse.';
COMMENT ON ROLE vat_clinic_viewer IS 'AccessTrack. Clinic viewer.';
COMMENT ON ROLE vat_region_manager IS 'AccessTrack. Regional access manager.';
COMMENT ON ROLE vat_center_coord IS 'AccessTrack. Access center coordinator.';
COMMENT ON ROLE vat_quality_analyst IS 'AccessTrack. Quality analyst, reporting views only.';
COMMENT ON ROLE vat_him_specialist IS 'AccessTrack. HIM correction specialist.';
COMMENT ON ROLE vat_app_admin IS 'AccessTrack. Application administrator.';
COMMENT ON ROLE vat_feed IS 'AccessTrack. Loading job.';
COMMENT ON ROLE vat_auditor IS 'AccessTrack. Reads the audit tables, held by Information Security.';
COMMENT ON ROLE svc_vat_app IS 'AccessTrack. Login of the application pool. No rights of its own.';
COMMENT ON ROLE svc_vat_feed IS 'AccessTrack. Login of the loading job.';

-- The application login inherits nothing. It has to SET LOCAL ROLE in every transaction.
GRANT vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist, vat_app_admin
  TO svc_vat_app WITH INHERIT FALSE, SET TRUE;
GRANT vat_feed TO svc_vat_feed WITH INHERIT TRUE, SET TRUE;

-- ================================================================================================
-- 2. Extension and schemas
-- ================================================================================================
CREATE EXTENSION btree_gist SCHEMA public;      -- "one at a time" exclusion constraints on a key and a period

REVOKE ALL ON ALL FUNCTIONS IN SCHEMA public FROM PUBLIC;
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO vat_owner;
DO $$ BEGIN EXECUTE format('REVOKE ALL ON DATABASE %I FROM PUBLIC', current_database()); END $$;

CREATE SCHEMA vat        AUTHORIZATION vat_owner;
CREATE SCHEMA vat_stage  AUTHORIZATION vat_owner;
CREATE SCHEMA vat_audit  AUTHORIZATION vat_owner;
CREATE SCHEMA vat_report AUTHORIZATION vat_owner;
COMMENT ON SCHEMA vat        IS 'AccessTrack application tables, and the views and functions of the screens.';
COMMENT ON SCHEMA vat_stage  IS 'Incoming files as received, the record of each load, and rejected rows.';
COMMENT ON SCHEMA vat_audit  IS 'Who changed what, and who opened which patient.';
COMMENT ON SCHEMA vat_report IS 'Reporting views for Quality. No direct identifiers.';

-- From here on everything belongs to vat_owner, and new functions are not open to everyone.
ALTER DEFAULT PRIVILEGES FOR ROLE vat_owner REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
SET ROLE vat_owner;

-- ================================================================================================
-- 3. Functions the tables need
-- ================================================================================================
-- Helpers used by table constraints and defaults.

CREATE FUNCTION vat.app_user_id() RETURNS bigint
LANGUAGE sql STABLE PARALLEL SAFE
AS $$ SELECT nullif(current_setting('app.user_id', true), '')::bigint $$;
COMMENT ON FUNCTION vat.app_user_id() IS 'Key of the signed-in user, from the setting app.user_id. Null when not set.';

-- Partly known dates (OI-2). Stored: the date used for sorting and arithmetic, and how much of it is known.
CREATE FUNCTION vat.date_fits(p_date date, p_precision text) RETURNS boolean
LANGUAGE sql IMMUTABLE PARALLEL SAFE
AS $$
  SELECT CASE p_precision
           WHEN 'DAY'     THEN p_date IS NOT NULL
           WHEN 'MONTH'   THEN p_date IS NOT NULL AND extract(day FROM p_date) = 1
           WHEN 'YEAR'    THEN p_date IS NOT NULL AND extract(month FROM p_date) = 7 AND extract(day FROM p_date) = 1
           ELSE p_date IS NULL           -- UNKNOWN, or no precision at all
         END
$$;
COMMENT ON FUNCTION vat.date_fits(date, text) IS 'True when a stored date follows the convention for its precision: July 1 for a year, the 1st for a month, empty for unknown.';

CREATE FUNCTION vat.date_earliest(p_date date, p_precision text) RETURNS date
LANGUAGE sql IMMUTABLE PARALLEL SAFE
AS $$ SELECT CASE p_precision WHEN 'YEAR' THEN make_date(extract(year FROM p_date)::int, 1, 1) ELSE p_date END $$;
COMMENT ON FUNCTION vat.date_earliest(date, text) IS 'First day a partly known date can stand for.';

CREATE FUNCTION vat.date_latest(p_date date, p_precision text) RETURNS date
LANGUAGE sql IMMUTABLE PARALLEL SAFE
AS $$
  SELECT CASE p_precision
           WHEN 'YEAR'  THEN make_date(extract(year FROM p_date)::int, 12, 31)
           WHEN 'MONTH' THEN (p_date + interval '1 month' - interval '1 day')::date
           ELSE p_date
         END
$$;
COMMENT ON FUNCTION vat.date_latest(date, text) IS 'Last day a partly known date can stand for.';

CREATE FUNCTION vat.date_as_known(p_date date, p_precision text) RETURNS text
LANGUAGE sql STABLE PARALLEL SAFE
AS $$
  SELECT CASE p_precision
           WHEN 'YEAR'    THEN to_char(p_date, 'YYYY')
           WHEN 'MONTH'   THEN to_char(p_date, 'FMMonth YYYY')
           WHEN 'DAY'     THEN to_char(p_date, 'MM/DD/YYYY')
           WHEN 'UNKNOWN' THEN 'unknown'
         END
$$;
COMMENT ON FUNCTION vat.date_as_known(date, text) IS 'A partly known date as it is shown: 2019, March 2021, 03/14/2021 or unknown.';

-- ================================================================================================
-- 4. Tables
-- ================================================================================================
-- Each column comment starts with its data class (DPS-014, section 5). The standard columns created_at to
-- row_version, voided_at and voided_by are C1 and explained in the data dictionary. Foreign keys follow in section 5.

-- 4.1 Code tables ---------------------------------------------------------------------------------
CREATE TABLE vat.region (
    region_code varchar(20)  NOT NULL,
    description varchar(100) NOT NULL,
    sort_order  smallint     NOT NULL,
    is_active   boolean      NOT NULL DEFAULT true,
    created_at  timestamptz  NOT NULL DEFAULT now(),
    created_by  bigint,
    updated_at  timestamptz  NOT NULL DEFAULT now(),
    updated_by  bigint,
    row_version integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_region PRIMARY KEY (region_code)
);
COMMENT ON TABLE vat.region IS 'Code table. Regions, as in facility_list.csv. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.region.region_code IS '[C0] The code.';
COMMENT ON COLUMN vat.region.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.region.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.region.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.facility_type (
    facility_type_code varchar(20)  NOT NULL,
    description        varchar(100) NOT NULL,
    sort_order         smallint     NOT NULL,
    is_active          boolean      NOT NULL DEFAULT true,
    created_at         timestamptz  NOT NULL DEFAULT now(),
    created_by         bigint,
    updated_at         timestamptz  NOT NULL DEFAULT now(),
    updated_by         bigint,
    row_version        integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_facility_type PRIMARY KEY (facility_type_code)
);
COMMENT ON TABLE vat.facility_type IS 'Code table. Kinds of facility. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.facility_type.facility_type_code IS '[C0] The code.';
COMMENT ON COLUMN vat.facility_type.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.facility_type.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.facility_type.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.outside_provider_type (
    outside_provider_type_code varchar(20)  NOT NULL,
    description                varchar(100) NOT NULL,
    sort_order                 smallint     NOT NULL,
    is_active                  boolean      NOT NULL DEFAULT true,
    created_at                 timestamptz  NOT NULL DEFAULT now(),
    created_by                 bigint,
    updated_at                 timestamptz  NOT NULL DEFAULT now(),
    updated_by                 bigint,
    row_version                integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_outside_provider_type PRIMARY KEY (outside_provider_type_code)
);
COMMENT ON TABLE vat.outside_provider_type IS 'Code table. Kinds of outside provider. Application administrators add codes.';
COMMENT ON COLUMN vat.outside_provider_type.outside_provider_type_code IS '[C0] The code.';
COMMENT ON COLUMN vat.outside_provider_type.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.outside_provider_type.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.outside_provider_type.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.user_role (
    user_role_code varchar(20)  NOT NULL,
    description    varchar(100) NOT NULL,
    sort_order     smallint     NOT NULL,
    is_active      boolean      NOT NULL DEFAULT true,
    db_role        varchar(63)  NOT NULL,
    created_at     timestamptz  NOT NULL DEFAULT now(),
    created_by     bigint,
    updated_at     timestamptz  NOT NULL DEFAULT now(),
    updated_by     bigint,
    row_version    integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_user_role PRIMARY KEY (user_role_code),
    CONSTRAINT uq_user_role_db_role UNIQUE (db_role)
);
COMMENT ON TABLE vat.user_role IS 'Code table. User roles of the requirements, section 2, with the database role of each. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.user_role.user_role_code IS '[C0] The code.';
COMMENT ON COLUMN vat.user_role.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.user_role.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.user_role.is_active IS '[C0] False when no longer offered for new entries.';
COMMENT ON COLUMN vat.user_role.db_role IS '[C0] Database role the application switches to for this user role.';
CREATE TABLE vat.sex (
    sex_code    varchar(20)  NOT NULL,
    description varchar(100) NOT NULL,
    sort_order  smallint     NOT NULL,
    is_active   boolean      NOT NULL DEFAULT true,
    created_at  timestamptz  NOT NULL DEFAULT now(),
    created_by  bigint,
    updated_at  timestamptz  NOT NULL DEFAULT now(),
    updated_by  bigint,
    row_version integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_sex PRIMARY KEY (sex_code)
);
COMMENT ON TABLE vat.sex IS 'Code table. Sex as sent in the census. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.sex.sex_code IS '[C0] The code.';
COMMENT ON COLUMN vat.sex.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.sex.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.sex.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.patient_status (
    patient_status_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_patient_status PRIMARY KEY (patient_status_code)
);
COMMENT ON TABLE vat.patient_status IS 'Code table. Patient status as sent in the census. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.patient_status.patient_status_code IS '[C0] The code.';
COMMENT ON COLUMN vat.patient_status.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.patient_status.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.patient_status.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.modality (
    modality_code varchar(20)  NOT NULL,
    description   varchar(100) NOT NULL,
    sort_order    smallint     NOT NULL,
    is_active     boolean      NOT NULL DEFAULT true,
    created_at    timestamptz  NOT NULL DEFAULT now(),
    created_by    bigint,
    updated_at    timestamptz  NOT NULL DEFAULT now(),
    updated_by    bigint,
    row_version   integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_modality PRIMARY KEY (modality_code)
);
COMMENT ON TABLE vat.modality IS 'Code table. Dialysis modality as sent in the census. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.modality.modality_code IS '[C0] The code.';
COMMENT ON COLUMN vat.modality.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.modality.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.modality.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.side (
    side_code   varchar(20)  NOT NULL,
    description varchar(100) NOT NULL,
    sort_order  smallint     NOT NULL,
    is_active   boolean      NOT NULL DEFAULT true,
    created_at  timestamptz  NOT NULL DEFAULT now(),
    created_by  bigint,
    updated_at  timestamptz  NOT NULL DEFAULT now(),
    updated_by  bigint,
    row_version integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_side PRIMARY KEY (side_code)
);
COMMENT ON TABLE vat.side IS 'Code table. Side of the body. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.side.side_code IS '[C0] The code.';
COMMENT ON COLUMN vat.side.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.side.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.side.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.date_precision (
    date_precision_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_date_precision PRIMARY KEY (date_precision_code)
);
COMMENT ON TABLE vat.date_precision IS 'Code table. How much of a date is known (OI-2). New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.date_precision.date_precision_code IS '[C0] The code.';
COMMENT ON COLUMN vat.date_precision.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.date_precision.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.date_precision.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.feed_access (
    feed_access_code varchar(20)  NOT NULL,
    description      varchar(100) NOT NULL,
    sort_order       smallint     NOT NULL,
    is_active        boolean      NOT NULL DEFAULT true,
    created_at       timestamptz  NOT NULL DEFAULT now(),
    created_by       bigint,
    updated_at       timestamptz  NOT NULL DEFAULT now(),
    updated_by       bigint,
    row_version      integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_feed_access PRIMARY KEY (feed_access_code)
);
COMMENT ON TABLE vat.feed_access IS 'Code table. Access used as sent in the treatment feed. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.feed_access.feed_access_code IS '[C0] The code.';
COMMENT ON COLUMN vat.feed_access.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.feed_access.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.feed_access.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.treatment_status (
    treatment_status_code varchar(20)  NOT NULL,
    description           varchar(100) NOT NULL,
    sort_order            smallint     NOT NULL,
    is_active             boolean      NOT NULL DEFAULT true,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            bigint,
    updated_at            timestamptz  NOT NULL DEFAULT now(),
    updated_by            bigint,
    row_version           integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_treatment_status PRIMARY KEY (treatment_status_code)
);
COMMENT ON TABLE vat.treatment_status IS 'Code table. Record status as sent in the treatment feed. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.treatment_status.treatment_status_code IS '[C0] The code.';
COMMENT ON COLUMN vat.treatment_status.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.treatment_status.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.treatment_status.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.access_type (
    access_type_code varchar(20)  NOT NULL,
    description      varchar(100) NOT NULL,
    sort_order       smallint     NOT NULL,
    is_active        boolean      NOT NULL DEFAULT true,
    is_catheter      boolean      NOT NULL,
    feed_access_code varchar(20)  NOT NULL,
    created_at       timestamptz  NOT NULL DEFAULT now(),
    created_by       bigint,
    updated_at       timestamptz  NOT NULL DEFAULT now(),
    updated_by       bigint,
    row_version      integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_access_type PRIMARY KEY (access_type_code)
);
COMMENT ON TABLE vat.access_type IS 'Code table. Access types (A1). Application administrators add codes.';
COMMENT ON COLUMN vat.access_type.access_type_code IS '[C0] The code.';
COMMENT ON COLUMN vat.access_type.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.access_type.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.access_type.is_active IS '[C0] False when no longer offered for new entries.';
COMMENT ON COLUMN vat.access_type.is_catheter IS '[C0] True for catheters. Catheter days are counted for these.';
COMMENT ON COLUMN vat.access_type.feed_access_code IS '[C0] How the treatment feed names this type.';
CREATE TABLE vat.access_site (
    access_site_code varchar(20)  NOT NULL,
    description      varchar(100) NOT NULL,
    sort_order       smallint     NOT NULL,
    is_active        boolean      NOT NULL DEFAULT true,
    created_at       timestamptz  NOT NULL DEFAULT now(),
    created_by       bigint,
    updated_at       timestamptz  NOT NULL DEFAULT now(),
    updated_by       bigint,
    row_version      integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_access_site PRIMARY KEY (access_site_code)
);
COMMENT ON TABLE vat.access_site IS 'Code table. Access sites (A2). The types each one goes with are in access_type_site. Application administrators add codes.';
COMMENT ON COLUMN vat.access_site.access_site_code IS '[C0] The code.';
COMMENT ON COLUMN vat.access_site.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.access_site.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.access_site.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.access_type_site (
    access_type_code varchar(20) NOT NULL,
    access_site_code varchar(20) NOT NULL,
    is_active        boolean     NOT NULL DEFAULT true,
    created_at       timestamptz NOT NULL DEFAULT now(),
    created_by       bigint,
    updated_at       timestamptz NOT NULL DEFAULT now(),
    updated_by       bigint,
    row_version      integer     NOT NULL DEFAULT 1,
    CONSTRAINT pk_access_type_site PRIMARY KEY (access_type_code, access_site_code)
);
COMMENT ON TABLE vat.access_type_site IS 'Link table. Which sites go with which access type (A2). An access can only have a pair listed here (BR-05).';
COMMENT ON COLUMN vat.access_type_site.access_type_code IS '[C0] Access type.';
COMMENT ON COLUMN vat.access_type_site.access_site_code IS '[C0] Site.';
COMMENT ON COLUMN vat.access_type_site.is_active IS '[C0] False when the pair is no longer offered for new entries.';
CREATE TABLE vat.access_status (
    access_status_code varchar(20)  NOT NULL,
    description        varchar(100) NOT NULL,
    sort_order         smallint     NOT NULL,
    is_active          boolean      NOT NULL DEFAULT true,
    created_at         timestamptz  NOT NULL DEFAULT now(),
    created_by         bigint,
    updated_at         timestamptz  NOT NULL DEFAULT now(),
    updated_by         bigint,
    row_version        integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_access_status PRIMARY KEY (access_status_code)
);
COMMENT ON TABLE vat.access_status IS 'Code table. Access status (A3). New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.access_status.access_status_code IS '[C0] The code.';
COMMENT ON COLUMN vat.access_status.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.access_status.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.access_status.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.end_reason (
    end_reason_code varchar(20)  NOT NULL,
    description     varchar(100) NOT NULL,
    sort_order      smallint     NOT NULL,
    is_active       boolean      NOT NULL DEFAULT true,
    created_at      timestamptz  NOT NULL DEFAULT now(),
    created_by      bigint,
    updated_at      timestamptz  NOT NULL DEFAULT now(),
    updated_by      bigint,
    row_version     integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_end_reason PRIMARY KEY (end_reason_code)
);
COMMENT ON TABLE vat.end_reason IS 'Code table. Reasons an access ended (A4). Application administrators add codes.';
COMMENT ON COLUMN vat.end_reason.end_reason_code IS '[C0] The code.';
COMMENT ON COLUMN vat.end_reason.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.end_reason.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.end_reason.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.procedure_type (
    procedure_type_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    access_required     boolean      NOT NULL,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_procedure_type PRIMARY KEY (procedure_type_code)
);
COMMENT ON TABLE vat.procedure_type IS 'Code table. Procedure types (A5). Application administrators add codes.';
COMMENT ON COLUMN vat.procedure_type.procedure_type_code IS '[C0] The code.';
COMMENT ON COLUMN vat.procedure_type.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.procedure_type.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.procedure_type.is_active IS '[C0] False when no longer offered for new entries.';
COMMENT ON COLUMN vat.procedure_type.access_required IS '[C0] True when the procedure has to name the access it was done on. False for vein mapping.';
CREATE TABLE vat.procedure_result (
    procedure_result_code varchar(20)  NOT NULL,
    description           varchar(100) NOT NULL,
    sort_order            smallint     NOT NULL,
    is_active             boolean      NOT NULL DEFAULT true,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            bigint,
    updated_at            timestamptz  NOT NULL DEFAULT now(),
    updated_by            bigint,
    row_version           integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_procedure_result PRIMARY KEY (procedure_result_code)
);
COMMENT ON TABLE vat.procedure_result IS 'Code table. Procedure results (A6). Application administrators add codes.';
COMMENT ON COLUMN vat.procedure_result.procedure_result_code IS '[C0] The code.';
COMMENT ON COLUMN vat.procedure_result.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.procedure_result.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.procedure_result.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.infection_kind (
    infection_kind_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_infection_kind PRIMARY KEY (infection_kind_code)
);
COMMENT ON TABLE vat.infection_kind IS 'Code table. Kinds of infection event (A7). Application administrators add codes.';
COMMENT ON COLUMN vat.infection_kind.infection_kind_code IS '[C0] The code.';
COMMENT ON COLUMN vat.infection_kind.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.infection_kind.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.infection_kind.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.culture_result (
    culture_result_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_culture_result PRIMARY KEY (culture_result_code)
);
COMMENT ON TABLE vat.culture_result IS 'Code table. Whether a culture was taken and what it showed. Not in appendix A; added to tell no culture from a negative one (OI-4). New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.culture_result.culture_result_code IS '[C0] The code.';
COMMENT ON COLUMN vat.culture_result.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.culture_result.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.culture_result.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.organism (
    organism_code varchar(20)  NOT NULL,
    description   varchar(100) NOT NULL,
    sort_order    smallint     NOT NULL,
    is_active     boolean      NOT NULL DEFAULT true,
    created_at    timestamptz  NOT NULL DEFAULT now(),
    created_by    bigint,
    updated_at    timestamptz  NOT NULL DEFAULT now(),
    updated_by    bigint,
    row_version   integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_organism PRIMARY KEY (organism_code)
);
COMMENT ON TABLE vat.organism IS 'Code table. Organisms (A8). Application administrators add codes.';
COMMENT ON COLUMN vat.organism.organism_code IS '[C0] The code.';
COMMENT ON COLUMN vat.organism.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.organism.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.organism.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.measurement_method (
    measurement_method_code varchar(20)  NOT NULL,
    description             varchar(100) NOT NULL,
    sort_order              smallint     NOT NULL,
    is_active               boolean      NOT NULL DEFAULT true,
    result_kind             varchar(10)  NOT NULL,
    created_at              timestamptz  NOT NULL DEFAULT now(),
    created_by              bigint,
    updated_at              timestamptz  NOT NULL DEFAULT now(),
    updated_by              bigint,
    row_version             integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_measurement_method PRIMARY KEY (measurement_method_code),
    CONSTRAINT ck_measurement_method_result_kind CHECK (result_kind IN ('FLOW', 'RATIO'))
);
COMMENT ON TABLE vat.measurement_method IS 'Code table. Measurement methods (A9). Application administrators add codes.';
COMMENT ON COLUMN vat.measurement_method.measurement_method_code IS '[C0] The code.';
COMMENT ON COLUMN vat.measurement_method.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.measurement_method.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.measurement_method.is_active IS '[C0] False when no longer offered for new entries.';
COMMENT ON COLUMN vat.measurement_method.result_kind IS '[C0] FLOW when the method gives mL/min, RATIO when it gives a pressure ratio.';
CREATE TABLE vat.referral_reason (
    referral_reason_code varchar(20)  NOT NULL,
    description          varchar(100) NOT NULL,
    sort_order           smallint     NOT NULL,
    is_active            boolean      NOT NULL DEFAULT true,
    created_at           timestamptz  NOT NULL DEFAULT now(),
    created_by           bigint,
    updated_at           timestamptz  NOT NULL DEFAULT now(),
    updated_by           bigint,
    row_version          integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_referral_reason PRIMARY KEY (referral_reason_code)
);
COMMENT ON TABLE vat.referral_reason IS 'Code table. Referral reasons (A10). Application administrators add codes.';
COMMENT ON COLUMN vat.referral_reason.referral_reason_code IS '[C0] The code.';
COMMENT ON COLUMN vat.referral_reason.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.referral_reason.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.referral_reason.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.referral_urgency (
    referral_urgency_code varchar(20)  NOT NULL,
    description           varchar(100) NOT NULL,
    sort_order            smallint     NOT NULL,
    is_active             boolean      NOT NULL DEFAULT true,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            bigint,
    updated_at            timestamptz  NOT NULL DEFAULT now(),
    updated_by            bigint,
    row_version           integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_referral_urgency PRIMARY KEY (referral_urgency_code)
);
COMMENT ON TABLE vat.referral_urgency IS 'Code table. Referral urgency (A11). Application administrators add codes.';
COMMENT ON COLUMN vat.referral_urgency.referral_urgency_code IS '[C0] The code.';
COMMENT ON COLUMN vat.referral_urgency.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.referral_urgency.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.referral_urgency.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.referral_status (
    referral_status_code varchar(20)  NOT NULL,
    description          varchar(100) NOT NULL,
    sort_order           smallint     NOT NULL,
    is_active            boolean      NOT NULL DEFAULT true,
    created_at           timestamptz  NOT NULL DEFAULT now(),
    created_by           bigint,
    updated_at           timestamptz  NOT NULL DEFAULT now(),
    updated_by           bigint,
    row_version          integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_referral_status PRIMARY KEY (referral_status_code)
);
COMMENT ON TABLE vat.referral_status IS 'Code table. Referral status (A11). New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.referral_status.referral_status_code IS '[C0] The code.';
COMMENT ON COLUMN vat.referral_status.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.referral_status.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.referral_status.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.check_finding (
    check_finding_code varchar(20)  NOT NULL,
    description        varchar(100) NOT NULL,
    sort_order         smallint     NOT NULL,
    is_active          boolean      NOT NULL DEFAULT true,
    created_at         timestamptz  NOT NULL DEFAULT now(),
    created_by         bigint,
    updated_at         timestamptz  NOT NULL DEFAULT now(),
    updated_by         bigint,
    row_version        integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_check_finding PRIMARY KEY (check_finding_code)
);
COMMENT ON TABLE vat.check_finding IS 'Code table. Findings of the pre-treatment access check (A12), as sent in the treatment feed. Application administrators add codes.';
COMMENT ON COLUMN vat.check_finding.check_finding_code IS '[C0] The code.';
COMMENT ON COLUMN vat.check_finding.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.check_finding.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.check_finding.is_active IS '[C0] False when no longer offered for new entries.';

-- 4.2 Facilities, users and limits ----------------------------------------------------------------
CREATE TABLE vat.facility (
    facility_id        bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    facility_no        varchar(4)  NOT NULL,
    facility_name      varchar(60) NOT NULL,
    facility_type_code varchar(20) NOT NULL,
    region_code        varchar(20) NOT NULL,
    city               varchar(40) NOT NULL,
    state              varchar(2)  NOT NULL,
    station_count      smallint,
    opened_date        date,
    time_zone          varchar(40) NOT NULL,
    is_active          boolean     NOT NULL DEFAULT true,
    load_id            bigint      NOT NULL,
    CONSTRAINT pk_facility PRIMARY KEY (facility_id),
    CONSTRAINT uq_facility_no UNIQUE (facility_no),
    CONSTRAINT ck_facility_no CHECK (facility_no ~ '^[0-9]{4}$'),
    CONSTRAINT ck_facility_station_count CHECK (station_count > 0)
);
COMMENT ON TABLE vat.facility IS 'Our dialysis clinics and access centers, loaded by the DBAs from facility_list.csv.';
COMMENT ON COLUMN vat.facility.facility_id IS '[C0] Surrogate key.';
COMMENT ON COLUMN vat.facility.facility_no IS '[C0] Facility number, four digits with leading zeros, as in RenalPath.';
COMMENT ON COLUMN vat.facility.facility_name IS '[C0] Name of the clinic or access center.';
COMMENT ON COLUMN vat.facility.facility_type_code IS '[C0] Clinic or access center.';
COMMENT ON COLUMN vat.facility.region_code IS '[C0] Region the facility belongs to.';
COMMENT ON COLUMN vat.facility.city IS '[C0] City.';
COMMENT ON COLUMN vat.facility.state IS '[C0] Two-letter state.';
COMMENT ON COLUMN vat.facility.station_count IS '[C0] Number of dialysis stations. Empty for access centers.';
COMMENT ON COLUMN vat.facility.opened_date IS '[C0] Date the facility opened.';
COMMENT ON COLUMN vat.facility.time_zone IS '[C0] Time zone name, for example America/Phoenix. Converts local feed times and decides what "today" is at the facility.';
COMMENT ON COLUMN vat.facility.is_active IS '[C0] False once the facility no longer appears in the list.';
COMMENT ON COLUMN vat.facility.load_id IS '[C1] Load that last wrote the row.';
CREATE TABLE vat.outside_provider (
    outside_provider_id        bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    provider_name              varchar(80) NOT NULL,
    outside_provider_type_code varchar(20) NOT NULL,
    city                       varchar(40),
    state                      varchar(2),
    is_active                  boolean     NOT NULL DEFAULT true,
    created_at                 timestamptz NOT NULL DEFAULT now(),
    created_by                 bigint,
    updated_at                 timestamptz NOT NULL DEFAULT now(),
    updated_by                 bigint,
    row_version                integer     NOT NULL DEFAULT 1,
    CONSTRAINT pk_outside_provider PRIMARY KEY (outside_provider_id),
    CONSTRAINT uq_outside_provider_name UNIQUE NULLS NOT DISTINCT (provider_name, city, state)
);
COMMENT ON TABLE vat.outside_provider IS 'Outside surgical practices and hospitals that place or repair accesses. Kept by application administrators. Starts empty.';
COMMENT ON COLUMN vat.outside_provider.outside_provider_id IS '[C0] Surrogate key.';
COMMENT ON COLUMN vat.outside_provider.provider_name IS '[C0] Name of the practice or hospital.';
COMMENT ON COLUMN vat.outside_provider.outside_provider_type_code IS '[C0] Surgical practice or hospital.';
COMMENT ON COLUMN vat.outside_provider.city IS '[C0] City.';
COMMENT ON COLUMN vat.outside_provider.state IS '[C0] Two-letter state.';
COMMENT ON COLUMN vat.outside_provider.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.app_user (
    app_user_id    bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    network_login  varchar(60)  NOT NULL,
    first_name     varchar(30)  NOT NULL,
    last_name      varchar(40)  NOT NULL,
    email          varchar(254) NOT NULL,
    user_role_code varchar(20)  NOT NULL,
    facility_id    bigint,
    is_active      boolean      NOT NULL DEFAULT true,
    created_at     timestamptz  NOT NULL DEFAULT now(),
    created_by     bigint,
    updated_at     timestamptz  NOT NULL DEFAULT now(),
    updated_by     bigint,
    row_version    integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_app_user PRIMARY KEY (app_user_id),
    CONSTRAINT uq_app_user_network_login UNIQUE (network_login),
    CONSTRAINT ck_app_user_network_login CHECK (network_login = lower(network_login)),
    CONSTRAINT ck_app_user_center CHECK ((user_role_code = 'CENTER_COORD') = (facility_id IS NOT NULL))
);
COMMENT ON TABLE vat.app_user IS 'People who use AccessTrack. Users are switched off, never deleted.';
COMMENT ON COLUMN vat.app_user.app_user_id IS '[C1] Surrogate key. The application puts it in app.user_id in every transaction.';
COMMENT ON COLUMN vat.app_user.network_login IS '[C1] Network login, lower case.';
COMMENT ON COLUMN vat.app_user.first_name IS '[C1] First name.';
COMMENT ON COLUMN vat.app_user.last_name IS '[C1] Last name.';
COMMENT ON COLUMN vat.app_user.email IS '[C1] E-mail address.';
COMMENT ON COLUMN vat.app_user.user_role_code IS '[C1] The user''s one role.';
COMMENT ON COLUMN vat.app_user.facility_id IS '[C1] The access center of an access center coordinator. Empty for every other role.';
COMMENT ON COLUMN vat.app_user.is_active IS '[C1] False stops all access to patient rows at once.';
CREATE TABLE vat.app_user_clinic (
    app_user_clinic_id bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    app_user_id        bigint      NOT NULL,
    facility_id        bigint      NOT NULL,
    from_date          date        NOT NULL,
    to_date            date,
    created_at         timestamptz NOT NULL DEFAULT now(),
    created_by         bigint,
    updated_at         timestamptz NOT NULL DEFAULT now(),
    updated_by         bigint,
    row_version        integer     NOT NULL DEFAULT 1,
    CONSTRAINT pk_app_user_clinic PRIMARY KEY (app_user_clinic_id),
    CONSTRAINT ck_app_user_clinic_dates CHECK (to_date >= from_date),
    CONSTRAINT ex_app_user_clinic_period EXCLUDE USING gist (app_user_id WITH =, facility_id WITH =, daterange(from_date, to_date, '[]') WITH &&)
);
COMMENT ON TABLE vat.app_user_clinic IS 'Clinics a nurse or viewer is assigned to, with dates. A user can have any number.';
COMMENT ON COLUMN vat.app_user_clinic.app_user_clinic_id IS '[C1] Surrogate key.';
COMMENT ON COLUMN vat.app_user_clinic.app_user_id IS '[C1] The user.';
COMMENT ON COLUMN vat.app_user_clinic.facility_id IS '[C1] The clinic.';
COMMENT ON COLUMN vat.app_user_clinic.from_date IS '[C1] First day of the assignment.';
COMMENT ON COLUMN vat.app_user_clinic.to_date IS '[C1] Last day of the assignment. Empty while it runs.';
CREATE TABLE vat.app_user_region (
    app_user_region_id bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    app_user_id        bigint      NOT NULL,
    region_code        varchar(20) NOT NULL,
    from_date          date        NOT NULL,
    to_date            date,
    created_at         timestamptz NOT NULL DEFAULT now(),
    created_by         bigint,
    updated_at         timestamptz NOT NULL DEFAULT now(),
    updated_by         bigint,
    row_version        integer     NOT NULL DEFAULT 1,
    CONSTRAINT pk_app_user_region PRIMARY KEY (app_user_region_id),
    CONSTRAINT ck_app_user_region_dates CHECK (to_date >= from_date),
    CONSTRAINT ex_app_user_region_period EXCLUDE USING gist (app_user_id WITH =, region_code WITH =, daterange(from_date, to_date, '[]') WITH &&)
);
COMMENT ON TABLE vat.app_user_region IS 'Regions a regional access manager is responsible for, with dates.';
COMMENT ON COLUMN vat.app_user_region.app_user_region_id IS '[C1] Surrogate key.';
COMMENT ON COLUMN vat.app_user_region.app_user_id IS '[C1] The user.';
COMMENT ON COLUMN vat.app_user_region.region_code IS '[C1] The region.';
COMMENT ON COLUMN vat.app_user_region.from_date IS '[C1] First day of the assignment.';
COMMENT ON COLUMN vat.app_user_region.to_date IS '[C1] Last day of the assignment. Empty while it runs.';
CREATE TABLE vat.flow_limit (
    flow_limit_id       bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    access_type_code    varchar(20) NOT NULL,
    effective_date      date        NOT NULL,
    low_limit_ml_min    integer     NOT NULL,
    drop_percent        smallint    NOT NULL,
    drop_ceiling_ml_min integer     NOT NULL,
    created_at          timestamptz NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer     NOT NULL DEFAULT 1,
    CONSTRAINT pk_flow_limit PRIMARY KEY (flow_limit_id),
    CONSTRAINT uq_flow_limit_type_date UNIQUE (access_type_code, effective_date),
    CONSTRAINT ck_flow_limit_values CHECK (low_limit_ml_min > 0 AND drop_percent BETWEEN 1 AND 99 AND drop_ceiling_ml_min > 0)
);
COMMENT ON TABLE vat.flow_limit IS 'Limits for a low flow result by access type and the date they start (BR-07). A yearly review adds rows; rows already in force cannot be changed.';
COMMENT ON COLUMN vat.flow_limit.flow_limit_id IS '[C0] Surrogate key.';
COMMENT ON COLUMN vat.flow_limit.access_type_code IS '[C0] Fistula or graft.';
COMMENT ON COLUMN vat.flow_limit.effective_date IS '[C0] First measurement date the limits apply to. They apply until the next row for the same type.';
COMMENT ON COLUMN vat.flow_limit.low_limit_ml_min IS '[C0] A flow under this is low, mL/min.';
COMMENT ON COLUMN vat.flow_limit.drop_percent IS '[C0] A drop of more than this percentage since the previous flow is low, if the flow is also under drop_ceiling_ml_min.';
COMMENT ON COLUMN vat.flow_limit.drop_ceiling_ml_min IS '[C0] The drop rule counts only for flows under this, mL/min.';

-- 4.3 Patients ------------------------------------------------------------------------------------
CREATE TABLE vat.patient (
    patient_id            bigint        GENERATED ALWAYS AS IDENTITY NOT NULL,
    last_name             varchar(40)   NOT NULL,
    first_name            varchar(30)   NOT NULL,
    middle_initial        varchar(1),
    last_name_key         varchar(40) COLLATE "C"GENERATED ALWAYS AS (upper(last_name)) STORED NOT NULL,
    birth_date            date          NOT NULL,
    sex_code              varchar(20)   NOT NULL,
    patient_status_code   varchar(20)   NOT NULL,
    status_date           date          NOT NULL,
    modality_code         varchar(20)   NOT NULL,
    first_dialysis_date   date          NOT NULL,
    attending_provider_no varchar(6)    NOT NULL,
    source_updated_at     timestamptz   NOT NULL,
    surviving_patient_id  bigint,
    load_id               bigint        NOT NULL,
    CONSTRAINT pk_patient PRIMARY KEY (patient_id),
    CONSTRAINT ck_patient_attending_provider_no CHECK (attending_provider_no ~ '^[0-9]{6}$'),
    CONSTRAINT ck_patient_birth_date CHECK (birth_date >= DATE '1900-01-01'),
    CONSTRAINT ck_patient_surviving CHECK (surviving_patient_id <> patient_id)
);
COMMENT ON TABLE vat.patient IS 'One row per patient, filled from the nightly census. The application never edits it.';
COMMENT ON COLUMN vat.patient.patient_id IS '[C2] Internal patient key.';
COMMENT ON COLUMN vat.patient.last_name IS '[C3] Last name.';
COMMENT ON COLUMN vat.patient.first_name IS '[C3] First name.';
COMMENT ON COLUMN vat.patient.middle_initial IS '[C3] Middle initial.';
COMMENT ON COLUMN vat.patient.last_name_key IS '[C3] Last name in capitals, for the search by first letters (S6).';
COMMENT ON COLUMN vat.patient.birth_date IS '[C3] Full date of birth.';
COMMENT ON COLUMN vat.patient.sex_code IS '[C2] Sex as sent by RenalPath.';
COMMENT ON COLUMN vat.patient.patient_status_code IS '[C2] Active, discharged or died.';
COMMENT ON COLUMN vat.patient.status_date IS '[C2] Date of the present status. Starts the ten-year retention once discharged or died.';
COMMENT ON COLUMN vat.patient.modality_code IS '[C2] In-center hemodialysis, home hemodialysis or peritoneal dialysis.';
COMMENT ON COLUMN vat.patient.first_dialysis_date IS '[C2] First dialysis anywhere. Can be before the first day with us.';
COMMENT ON COLUMN vat.patient.attending_provider_no IS '[C2] Attending nephrologist, our six-digit provider number.';
COMMENT ON COLUMN vat.patient.source_updated_at IS '[C2] Last change of the record in RenalPath.';
COMMENT ON COLUMN vat.patient.surviving_patient_id IS '[C2] Filled when this chart was merged into another: the patient that stays. Lists leave these rows out.';
COMMENT ON COLUMN vat.patient.load_id IS '[C1] Load that last wrote the row.';
CREATE TABLE vat.patient_mrn (
    patient_mrn_id bigint     GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id     bigint     NOT NULL,
    mrn            varchar(8) NOT NULL,
    is_current     boolean    NOT NULL,
    load_id        bigint     NOT NULL,
    CONSTRAINT pk_patient_mrn PRIMARY KEY (patient_mrn_id),
    CONSTRAINT uq_patient_mrn UNIQUE (mrn),
    CONSTRAINT ck_patient_mrn CHECK (mrn ~ '^[0-9]{8}$')
);
COMMENT ON TABLE vat.patient_mrn IS 'Every MRN that finds a patient: the current one, and those retired by chart merges.';
COMMENT ON COLUMN vat.patient_mrn.patient_mrn_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.patient_mrn.patient_id IS '[C2] The patient the number finds.';
COMMENT ON COLUMN vat.patient_mrn.mrn IS '[C3] Medical record number, eight digits with leading zeros.';
COMMENT ON COLUMN vat.patient_mrn.is_current IS '[C2] True for the MRN in use, false for a retired one.';
COMMENT ON COLUMN vat.patient_mrn.load_id IS '[C1] Load that last wrote the row.';
CREATE TABLE vat.patient_home_clinic (
    patient_home_clinic_id bigint GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id             bigint NOT NULL,
    facility_id            bigint NOT NULL,
    from_date              date   NOT NULL,
    to_date                date,
    load_id                bigint NOT NULL,
    CONSTRAINT pk_patient_home_clinic PRIMARY KEY (patient_home_clinic_id),
    CONSTRAINT uq_patient_home_clinic_from UNIQUE (patient_id, from_date) DEFERRABLE,
    CONSTRAINT ck_patient_home_clinic_dates CHECK (to_date >= from_date),
    CONSTRAINT ex_patient_home_clinic_period EXCLUDE USING gist (patient_id WITH =, daterange(from_date, to_date, '[]') WITH &&) DEFERRABLE
);
COMMENT ON TABLE vat.patient_home_clinic IS 'The patient''s home clinic over time. Decides who may see and change the patient.';
COMMENT ON COLUMN vat.patient_home_clinic.patient_home_clinic_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.patient_home_clinic.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.patient_home_clinic.facility_id IS '[C2] Home clinic in this period.';
COMMENT ON COLUMN vat.patient_home_clinic.from_date IS '[C2] First day at this home clinic.';
COMMENT ON COLUMN vat.patient_home_clinic.to_date IS '[C2] Last day at this home clinic. Empty for the present one. The old clinic can look for 60 days after it (OI-3).';
COMMENT ON COLUMN vat.patient_home_clinic.load_id IS '[C1] Load that last wrote the row.';
CREATE TABLE vat.patient_visit (
    patient_visit_id bigint  GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id       bigint  NOT NULL,
    facility_id      bigint  NOT NULL,
    from_date        date    NOT NULL,
    thru_date        date    NOT NULL,
    is_cancelled     boolean NOT NULL DEFAULT false,
    load_id          bigint  NOT NULL,
    CONSTRAINT pk_patient_visit PRIMARY KEY (patient_visit_id),
    CONSTRAINT uq_patient_visit UNIQUE (patient_id, facility_id, from_date) DEFERRABLE,
    CONSTRAINT ck_patient_visit_dates CHECK (thru_date >= from_date),
    CONSTRAINT ex_patient_visit_period EXCLUDE USING gist (patient_id WITH =, daterange(from_date, thru_date, '[]') WITH &&) WHERE (NOT is_cancelled) DEFERRABLE
);
COMMENT ON TABLE vat.patient_visit IS 'Visits to a clinic other than the home clinic. The visited clinic may see and change the patient while the visit lasts.';
COMMENT ON COLUMN vat.patient_visit.patient_visit_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.patient_visit.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.patient_visit.facility_id IS '[C2] Clinic visited.';
COMMENT ON COLUMN vat.patient_visit.from_date IS '[C2] First day of the visit.';
COMMENT ON COLUMN vat.patient_visit.thru_date IS '[C2] Last day of the visit.';
COMMENT ON COLUMN vat.patient_visit.is_cancelled IS '[C2] True when a booked visit disappears from the census before it starts.';
COMMENT ON COLUMN vat.patient_visit.load_id IS '[C1] Load that last wrote the row.';
CREATE TABLE vat.patient_legal_hold (
    patient_legal_hold_id bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id            bigint       NOT NULL,
    hold_reason           varchar(500) NOT NULL,
    placed_date           date         NOT NULL,
    released_date         date,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            bigint,
    updated_at            timestamptz  NOT NULL DEFAULT now(),
    updated_by            bigint,
    row_version           integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_patient_legal_hold PRIMARY KEY (patient_legal_hold_id),
    CONSTRAINT ck_patient_legal_hold_dates CHECK (released_date >= placed_date)
);
COMMENT ON TABLE vat.patient_legal_hold IS 'Legal holds set by HIM. A patient with an open hold is never removed.';
COMMENT ON COLUMN vat.patient_legal_hold.patient_legal_hold_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.patient_legal_hold.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.patient_legal_hold.hold_reason IS '[C3] Why the hold was set, for example the matter number.';
COMMENT ON COLUMN vat.patient_legal_hold.placed_date IS '[C2] Date the hold was set.';
COMMENT ON COLUMN vat.patient_legal_hold.released_date IS '[C2] Date the hold ended. Empty while it is open.';
CREATE TABLE vat.chart_merge (
    chart_merge_id       bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    retired_patient_id   bigint      NOT NULL,
    surviving_patient_id bigint      NOT NULL,
    merged_at            timestamptz,
    merged_by            bigint,
    load_id              bigint      NOT NULL,
    CONSTRAINT pk_chart_merge PRIMARY KEY (chart_merge_id),
    CONSTRAINT uq_chart_merge_retired UNIQUE (retired_patient_id),
    CONSTRAINT ck_chart_merge_patients CHECK (retired_patient_id <> surviving_patient_id),
    CONSTRAINT ck_chart_merge_done CHECK ((merged_at IS NULL) = (merged_by IS NULL))
);
COMMENT ON TABLE vat.chart_merge IS 'Chart merges where both charts were already patients here. The census load adds the row, HIM completes it with vat.merge_chart().';
COMMENT ON COLUMN vat.chart_merge.chart_merge_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.chart_merge.retired_patient_id IS '[C2] Patient whose chart was retired.';
COMMENT ON COLUMN vat.chart_merge.surviving_patient_id IS '[C2] Patient whose chart stays.';
COMMENT ON COLUMN vat.chart_merge.merged_at IS '[C2] When HIM completed the merge. Empty while it waits.';
COMMENT ON COLUMN vat.chart_merge.merged_by IS '[C1] HIM specialist who completed it.';
COMMENT ON COLUMN vat.chart_merge.load_id IS '[C1] Load that last wrote the row.';

-- 4.4 Clinical entries ----------------------------------------------------------------------------
CREATE TABLE vat.access (
    access_id                      bigint        GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id                     bigint        NOT NULL,
    access_type_code               varchar(20)   NOT NULL,
    access_site_code               varchar(20)   NOT NULL,
    side_code                      varchar(20)   NOT NULL,
    placed_date                    date,
    placed_date_precision_code     varchar(20)   NOT NULL DEFAULT 'DAY',
    facility_id                    bigint,
    outside_provider_id            bigint,
    first_used_date                date,
    first_used_date_precision_code varchar(20),
    access_status_code             varchar(20)   NOT NULL,
    ended_date                     date,
    ended_date_precision_code      varchar(20),
    end_reason_code                varchar(20),
    replaced_access_id             bigint,
    note                           varchar(1000),
    load_id                        bigint,
    created_at                     timestamptz   NOT NULL DEFAULT now(),
    created_by                     bigint,
    updated_at                     timestamptz   NOT NULL DEFAULT now(),
    updated_by                     bigint,
    row_version                    integer       NOT NULL DEFAULT 1,
    voided_at                      timestamptz,
    voided_by                      bigint,
    void_reason                    varchar(500),
    CONSTRAINT pk_access PRIMARY KEY (access_id),
    CONSTRAINT uq_access_patient UNIQUE (access_id, patient_id),
    CONSTRAINT ck_access_placed_by CHECK (num_nonnulls(facility_id, outside_provider_id) <= 1),
    CONSTRAINT ck_access_placed_date CHECK (vat.date_fits(placed_date, placed_date_precision_code)),
    CONSTRAINT ck_access_first_used_date CHECK (vat.date_fits(first_used_date, first_used_date_precision_code)),
    CONSTRAINT ck_access_ended_date CHECK (vat.date_fits(ended_date, ended_date_precision_code)),
    CONSTRAINT ck_access_placed_first_used CHECK (vat.date_earliest(placed_date, placed_date_precision_code) <= vat.date_latest(first_used_date, first_used_date_precision_code)),
    CONSTRAINT ck_access_first_used_ended CHECK (vat.date_earliest(first_used_date, first_used_date_precision_code) <= vat.date_latest(ended_date, ended_date_precision_code)),
    CONSTRAINT ck_access_placed_ended CHECK (vat.date_earliest(placed_date, placed_date_precision_code) <= vat.date_latest(ended_date, ended_date_precision_code)),
    CONSTRAINT ck_access_ended CHECK ((access_status_code = 'ENDED') = (end_reason_code IS NOT NULL) AND (access_status_code = 'ENDED') = (ended_date_precision_code IS NOT NULL)),
    CONSTRAINT ck_access_replaced CHECK (replaced_access_id <> access_id),
    CONSTRAINT ck_access_voided CHECK (num_nonnulls(voided_at, void_reason) IN (0, 2)),
    CONSTRAINT ck_access_origin CHECK (num_nonnulls(created_by, load_id) >= 1)
);
COMMENT ON TABLE vat.access IS 'One row for each fistula, graft or catheter a patient has or has had.';
COMMENT ON COLUMN vat.access.access_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.access.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.access.access_type_code IS '[C2] Fistula, graft, tunneled or non-tunneled catheter.';
COMMENT ON COLUMN vat.access.access_site_code IS '[C2] Site. Has to suit the type (BR-05).';
COMMENT ON COLUMN vat.access.side_code IS '[C2] Left or right.';
COMMENT ON COLUMN vat.access.placed_date IS '[C2] Date placed. July 1 when only the year is known, the 1st when only the month is, empty when unknown (OI-2).';
COMMENT ON COLUMN vat.access.placed_date_precision_code IS '[C2] How much of the date placed is known.';
COMMENT ON COLUMN vat.access.facility_id IS '[C2] Our access center that placed it. Empty with outside_provider_id also empty means not known.';
COMMENT ON COLUMN vat.access.outside_provider_id IS '[C2] Outside provider that placed it.';
COMMENT ON COLUMN vat.access.first_used_date IS '[C2] Date first used, same convention as placed_date.';
COMMENT ON COLUMN vat.access.first_used_date_precision_code IS '[C2] How much of the date first used is known. Empty means not used yet.';
COMMENT ON COLUMN vat.access.access_status_code IS '[C2] Present status. In use is kept equal to having an open period in access_use.';
COMMENT ON COLUMN vat.access.ended_date IS '[C2] Date removed or abandoned, same convention as placed_date.';
COMMENT ON COLUMN vat.access.ended_date_precision_code IS '[C2] How much of the end date is known. Empty means not ended.';
COMMENT ON COLUMN vat.access.end_reason_code IS '[C2] Why it ended. Filled when, and only when, the status is ended (BR-04).';
COMMENT ON COLUMN vat.access.replaced_access_id IS '[C2] The catheter this catheter replaced (BR-02).';
COMMENT ON COLUMN vat.access.note IS '[C3] Free text note.';
COMMENT ON COLUMN vat.access.load_id IS '[C1] Load that brought the row over from an old spreadsheet. Empty for rows entered by a person.';
COMMENT ON COLUMN vat.access.void_reason IS '[C3] Why it was voided. Filling this voids the entry.';
CREATE TABLE vat.access_use (
    access_use_id            bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id               bigint       NOT NULL,
    access_id                bigint       NOT NULL,
    from_date                date,
    from_date_precision_code varchar(20)  NOT NULL DEFAULT 'DAY',
    to_date                  date,
    load_id                  bigint,
    created_at               timestamptz  NOT NULL DEFAULT now(),
    created_by               bigint,
    updated_at               timestamptz  NOT NULL DEFAULT now(),
    updated_by               bigint,
    row_version              integer      NOT NULL DEFAULT 1,
    voided_at                timestamptz,
    voided_by                bigint,
    void_reason              varchar(500),
    CONSTRAINT pk_access_use PRIMARY KEY (access_use_id),
    CONSTRAINT ck_access_use_from_date CHECK (vat.date_fits(from_date, from_date_precision_code)),
    CONSTRAINT ck_access_use_dates CHECK (to_date >= from_date),
    CONSTRAINT ex_access_use_period EXCLUDE USING gist (patient_id WITH =, daterange(from_date, to_date, '[]') WITH &&) WHERE (voided_at IS NULL) DEFERRABLE,
    CONSTRAINT ck_access_use_voided CHECK (num_nonnulls(voided_at, void_reason) IN (0, 2)),
    CONSTRAINT ck_access_use_origin CHECK (num_nonnulls(created_by, load_id) >= 1)
);
COMMENT ON TABLE vat.access_use IS 'Periods in which an access is the patient''s access in use. One access on any one date (BR-01).';
COMMENT ON COLUMN vat.access_use.access_use_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.access_use.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.access_use.access_id IS '[C2] The access in use.';
COMMENT ON COLUMN vat.access_use.from_date IS '[C2] First day as access in use, same convention as access.placed_date. Empty only when unknown; the period then counts from before everything else on record.';
COMMENT ON COLUMN vat.access_use.from_date_precision_code IS '[C2] How much of the first day is known.';
COMMENT ON COLUMN vat.access_use.to_date IS '[C2] Last day as access in use. Empty while it is in use. On a changeover day the old access ends the day before.';
COMMENT ON COLUMN vat.access_use.load_id IS '[C1] Load that brought the row over from an old spreadsheet. Empty for rows entered by a person.';
COMMENT ON COLUMN vat.access_use.void_reason IS '[C3] Why it was voided. Filling this voids the entry.';
CREATE TABLE vat.referral (
    referral_id           bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id            bigint       NOT NULL,
    clinic_facility_id    bigint       NOT NULL,
    made_date             date         NOT NULL,
    referral_reason_code  varchar(20)  NOT NULL,
    referral_urgency_code varchar(20)  NOT NULL,
    center_facility_id    bigint,
    outside_provider_id   bigint,
    referral_status_code  varchar(20)  NOT NULL DEFAULT 'MADE',
    appointment_date      date,
    closed_date           date,
    outcome               varchar(500),
    load_id               bigint,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            bigint,
    updated_at            timestamptz  NOT NULL DEFAULT now(),
    updated_by            bigint,
    row_version           integer      NOT NULL DEFAULT 1,
    voided_at             timestamptz,
    voided_by             bigint,
    void_reason           varchar(500),
    CONSTRAINT pk_referral PRIMARY KEY (referral_id),
    CONSTRAINT uq_referral_patient UNIQUE (referral_id, patient_id),
    CONSTRAINT ck_referral_referred_to CHECK (num_nonnulls(center_facility_id, outside_provider_id) = 1),
    CONSTRAINT ck_referral_closed CHECK ((referral_status_code IN ('CLOSED', 'CANCELLED')) = (closed_date IS NOT NULL)),
    CONSTRAINT ck_referral_dates CHECK (closed_date >= made_date),
    CONSTRAINT ck_referral_voided CHECK (num_nonnulls(voided_at, void_reason) IN (0, 2)),
    CONSTRAINT ck_referral_origin CHECK (num_nonnulls(created_by, load_id) >= 1)
);
COMMENT ON TABLE vat.referral IS 'Referrals to one of our access centers or an outside provider.';
COMMENT ON COLUMN vat.referral.referral_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.referral.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.referral.clinic_facility_id IS '[C2] Clinic that made the referral.';
COMMENT ON COLUMN vat.referral.made_date IS '[C2] Date the referral was made.';
COMMENT ON COLUMN vat.referral.referral_reason_code IS '[C2] Reason.';
COMMENT ON COLUMN vat.referral.referral_urgency_code IS '[C2] Urgency.';
COMMENT ON COLUMN vat.referral.center_facility_id IS '[C2] Our access center the patient is referred to. Exactly one of this and outside_provider_id is filled (BR-06).';
COMMENT ON COLUMN vat.referral.outside_provider_id IS '[C2] Outside provider the patient is referred to.';
COMMENT ON COLUMN vat.referral.referral_status_code IS '[C2] Status. Closed and cancelled referrals are not open.';
COMMENT ON COLUMN vat.referral.appointment_date IS '[C2] Date of the appointment. Can be in the future.';
COMMENT ON COLUMN vat.referral.closed_date IS '[C2] Date closed or cancelled. Filled in by the database when the status changes if it is left empty.';
COMMENT ON COLUMN vat.referral.outcome IS '[C3] Outcome in words.';
COMMENT ON COLUMN vat.referral.load_id IS '[C1] Load that brought the row over from an old spreadsheet. Empty for rows entered by a person.';
COMMENT ON COLUMN vat.referral.void_reason IS '[C3] Why it was voided. Filling this voids the entry.';
CREATE TABLE vat.access_procedure (
    access_procedure_id   bigint        GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id            bigint        NOT NULL,
    access_id             bigint,
    procedure_type_code   varchar(20)   NOT NULL,
    procedure_date        date          NOT NULL,
    facility_id           bigint,
    outside_provider_id   bigint,
    referral_id           bigint,
    procedure_result_code varchar(20),
    note                  varchar(1000),
    load_id               bigint,
    created_at            timestamptz   NOT NULL DEFAULT now(),
    created_by            bigint,
    updated_at            timestamptz   NOT NULL DEFAULT now(),
    updated_by            bigint,
    row_version           integer       NOT NULL DEFAULT 1,
    voided_at             timestamptz,
    voided_by             bigint,
    void_reason           varchar(500),
    CONSTRAINT pk_access_procedure PRIMARY KEY (access_procedure_id),
    CONSTRAINT ck_access_procedure_done_at CHECK (num_nonnulls(facility_id, outside_provider_id) = 1),
    CONSTRAINT ck_access_procedure_voided CHECK (num_nonnulls(voided_at, void_reason) IN (0, 2)),
    CONSTRAINT ck_access_procedure_origin CHECK (num_nonnulls(created_by, load_id) >= 1)
);
COMMENT ON TABLE vat.access_procedure IS 'Procedures on an access, and vein mapping before there is one.';
COMMENT ON COLUMN vat.access_procedure.access_procedure_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.access_procedure.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.access_procedure.access_id IS '[C2] Access it was done on. Empty only for types that do not need one (vein mapping).';
COMMENT ON COLUMN vat.access_procedure.procedure_type_code IS '[C2] Type of procedure.';
COMMENT ON COLUMN vat.access_procedure.procedure_date IS '[C2] Date it was done.';
COMMENT ON COLUMN vat.access_procedure.facility_id IS '[C2] Our access center where it was done. Exactly one of this and outside_provider_id is filled (BR-06).';
COMMENT ON COLUMN vat.access_procedure.outside_provider_id IS '[C2] Outside provider where it was done.';
COMMENT ON COLUMN vat.access_procedure.referral_id IS '[C2] Referral that led to it, if there was one.';
COMMENT ON COLUMN vat.access_procedure.procedure_result_code IS '[C2] Result. Empty when not recorded, as for rows from the old spreadsheets.';
COMMENT ON COLUMN vat.access_procedure.note IS '[C3] Free text note.';
COMMENT ON COLUMN vat.access_procedure.load_id IS '[C1] Load that brought the row over from an old spreadsheet. Empty for rows entered by a person.';
COMMENT ON COLUMN vat.access_procedure.void_reason IS '[C3] Why it was voided. Filling this voids the entry.';
CREATE TABLE vat.flow_result (
    flow_result_id          bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id              bigint       NOT NULL,
    access_id               bigint       NOT NULL,
    measured_date           date         NOT NULL,
    measurement_method_code varchar(20)  NOT NULL,
    flow_ml_min             integer,
    venous_pressure_ratio   numeric(4,2),
    load_id                 bigint,
    created_at              timestamptz  NOT NULL DEFAULT now(),
    created_by              bigint,
    updated_at              timestamptz  NOT NULL DEFAULT now(),
    updated_by              bigint,
    row_version             integer      NOT NULL DEFAULT 1,
    voided_at               timestamptz,
    voided_by               bigint,
    void_reason             varchar(500),
    CONSTRAINT pk_flow_result PRIMARY KEY (flow_result_id),
    CONSTRAINT ck_flow_result_one_value CHECK (num_nonnulls(flow_ml_min, venous_pressure_ratio) = 1),
    CONSTRAINT ck_flow_result_flow CHECK (flow_ml_min BETWEEN 0 AND 9999),
    CONSTRAINT ck_flow_result_ratio CHECK (venous_pressure_ratio BETWEEN 0 AND 9.99),
    CONSTRAINT ck_flow_result_voided CHECK (num_nonnulls(voided_at, void_reason) IN (0, 2)),
    CONSTRAINT ck_flow_result_origin CHECK (num_nonnulls(created_by, load_id) >= 1)
);
COMMENT ON TABLE vat.flow_result IS 'Flow and venous pressure results. Whether a flow is low is worked out in vat.v_flow_status, never stored.';
COMMENT ON COLUMN vat.flow_result.flow_result_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.flow_result.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.flow_result.access_id IS '[C2] Access measured.';
COMMENT ON COLUMN vat.flow_result.measured_date IS '[C2] Date of the measurement.';
COMMENT ON COLUMN vat.flow_result.measurement_method_code IS '[C2] Method. Decides which of the two results is filled.';
COMMENT ON COLUMN vat.flow_result.flow_ml_min IS '[C2] Access flow in mL/min.';
COMMENT ON COLUMN vat.flow_result.venous_pressure_ratio IS '[C2] Static venous pressure ratio, two decimals.';
COMMENT ON COLUMN vat.flow_result.load_id IS '[C1] Load that brought the row over from an old spreadsheet. Empty for rows entered by a person.';
COMMENT ON COLUMN vat.flow_result.void_reason IS '[C3] Why it was voided. Filling this voids the entry.';
CREATE TABLE vat.infection_event (
    infection_event_id         bigint        GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id                 bigint        NOT NULL,
    access_id                  bigint        NOT NULL,
    facility_id                bigint        NOT NULL,
    event_date                 date          NOT NULL,
    infection_kind_code        varchar(20)   NOT NULL,
    culture_result_code        varchar(20),
    was_hospitalized           boolean,
    is_new_event               boolean       NOT NULL,
    earlier_infection_event_id bigint,
    note                       varchar(1000),
    load_id                    bigint,
    created_at                 timestamptz   NOT NULL DEFAULT now(),
    created_by                 bigint,
    updated_at                 timestamptz   NOT NULL DEFAULT now(),
    updated_by                 bigint,
    row_version                integer       NOT NULL DEFAULT 1,
    voided_at                  timestamptz,
    voided_by                  bigint,
    void_reason                varchar(500),
    CONSTRAINT pk_infection_event PRIMARY KEY (infection_event_id),
    CONSTRAINT uq_infection_event_patient UNIQUE (infection_event_id, patient_id),
    CONSTRAINT ck_infection_event_new CHECK (is_new_event = (earlier_infection_event_id IS NULL)),
    CONSTRAINT ck_infection_event_voided CHECK (num_nonnulls(voided_at, void_reason) IN (0, 2)),
    CONSTRAINT ck_infection_event_origin CHECK (num_nonnulls(created_by, load_id) >= 1)
);
COMMENT ON TABLE vat.infection_event IS 'Access infection events.';
COMMENT ON COLUMN vat.infection_event.infection_event_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.infection_event.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.infection_event.access_id IS '[C2] Access concerned.';
COMMENT ON COLUMN vat.infection_event.facility_id IS '[C2] Clinic where it was found.';
COMMENT ON COLUMN vat.infection_event.event_date IS '[C2] Date of the event.';
COMMENT ON COLUMN vat.infection_event.infection_kind_code IS '[C2] Kind of event.';
COMMENT ON COLUMN vat.infection_event.culture_result_code IS '[C2] Whether a culture was taken and grew anything. Tells "no culture" from "negative"; both have no organisms. Empty when not recorded.';
COMMENT ON COLUMN vat.infection_event.was_hospitalized IS '[C2] Whether the patient was hospitalized. Empty when not known.';
COMMENT ON COLUMN vat.infection_event.is_new_event IS '[C2] True when it counts as a new event. The application works this out (21 days, OI-4).';
COMMENT ON COLUMN vat.infection_event.earlier_infection_event_id IS '[C2] If not new, the earlier event it belongs to: always the first one of the series.';
COMMENT ON COLUMN vat.infection_event.note IS '[C3] Free text note.';
COMMENT ON COLUMN vat.infection_event.load_id IS '[C1] Load that brought the row over from an old spreadsheet. Empty for rows entered by a person.';
COMMENT ON COLUMN vat.infection_event.void_reason IS '[C3] Why it was voided. Filling this voids the entry.';
CREATE TABLE vat.infection_event_organism (
    infection_event_organism_id bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    infection_event_id          bigint       NOT NULL,
    patient_id                  bigint       NOT NULL,
    organism_code               varchar(20)  NOT NULL,
    load_id                     bigint,
    created_at                  timestamptz  NOT NULL DEFAULT now(),
    created_by                  bigint,
    updated_at                  timestamptz  NOT NULL DEFAULT now(),
    updated_by                  bigint,
    row_version                 integer      NOT NULL DEFAULT 1,
    voided_at                   timestamptz,
    voided_by                   bigint,
    void_reason                 varchar(500),
    CONSTRAINT pk_infection_event_organism PRIMARY KEY (infection_event_organism_id),
    CONSTRAINT ck_infection_event_organism_voided CHECK (num_nonnulls(voided_at, void_reason) IN (0, 2)),
    CONSTRAINT ck_infection_event_organism_origin CHECK (num_nonnulls(created_by, load_id) >= 1)
);
COMMENT ON TABLE vat.infection_event_organism IS 'Organisms grown in an infection event. None, one or several.';
COMMENT ON COLUMN vat.infection_event_organism.infection_event_organism_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.infection_event_organism.infection_event_id IS '[C2] The infection event.';
COMMENT ON COLUMN vat.infection_event_organism.patient_id IS '[C2] The patient, same as in the event. Needed for the row rules.';
COMMENT ON COLUMN vat.infection_event_organism.organism_code IS '[C2] Organism.';
COMMENT ON COLUMN vat.infection_event_organism.load_id IS '[C1] Load that brought the row over from an old spreadsheet. Empty for rows entered by a person.';
COMMENT ON COLUMN vat.infection_event_organism.void_reason IS '[C3] Why it was voided. Filling this voids the entry.';
CREATE TABLE vat.access_plan (
    access_plan_id      bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    patient_id          bigint       NOT NULL,
    access_type_code    varchar(20),
    next_step           varchar(500),
    target_date         date,
    last_discussed_date date,
    patient_declines    boolean      NOT NULL DEFAULT false,
    superseded_at       timestamptz,
    load_id             bigint,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    voided_at           timestamptz,
    voided_by           bigint,
    void_reason         varchar(500),
    CONSTRAINT pk_access_plan PRIMARY KEY (access_plan_id),
    CONSTRAINT ck_access_plan_voided CHECK (num_nonnulls(voided_at, void_reason) IN (0, 2)),
    CONSTRAINT ck_access_plan_origin CHECK (num_nonnulls(created_by, load_id) >= 1)
);
COMMENT ON TABLE vat.access_plan IS 'Access plans. One is current, earlier ones are kept (BR-11).';
COMMENT ON COLUMN vat.access_plan.access_plan_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.access_plan.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.access_plan.access_type_code IS '[C2] Next access intended. Empty when none is intended.';
COMMENT ON COLUMN vat.access_plan.next_step IS '[C3] Next step in words.';
COMMENT ON COLUMN vat.access_plan.target_date IS '[C2] Target date of the next step. Can be in the future.';
COMMENT ON COLUMN vat.access_plan.last_discussed_date IS '[C2] Date last discussed with the patient.';
COMMENT ON COLUMN vat.access_plan.patient_declines IS '[C2] True when the patient declines the access intended.';
COMMENT ON COLUMN vat.access_plan.superseded_at IS '[C2] When a later plan took its place. Empty for the current plan. Set by the database.';
COMMENT ON COLUMN vat.access_plan.load_id IS '[C1] Load that brought the row over from an old spreadsheet. Empty for rows entered by a person.';
COMMENT ON COLUMN vat.access_plan.void_reason IS '[C3] Why it was voided. Filling this voids the entry.';

-- 4.5 Treatments ----------------------------------------------------------------------------------
CREATE TABLE vat.treatment (
    treatment_id               varchar(12) NOT NULL,
    treatment_date             date        NOT NULL,
    patient_id                 bigint      NOT NULL,
    facility_id                bigint      NOT NULL,
    started_at                 timestamptz NOT NULL,
    ended_at                   timestamptz NOT NULL,
    feed_access_code           varchar(20) NOT NULL,
    side_code                  varchar(20) NOT NULL,
    access_id                  bigint,
    matches_access_in_use      boolean     NOT NULL,
    is_check_abnormal          boolean     NOT NULL,
    needle_gauge_arterial      smallint,
    needle_gauge_venous        smallint,
    cannulation_attempts       smallint,
    blood_flow_avg_ml_min      smallint    NOT NULL,
    arterial_pressure_avg_mmhg smallint    NOT NULL,
    venous_pressure_avg_mmhg   smallint    NOT NULL,
    had_infiltration           boolean,
    treatment_status_code      varchar(20) NOT NULL,
    source_updated_at          timestamptz NOT NULL,
    load_id                    bigint      NOT NULL,
    CONSTRAINT pk_treatment PRIMARY KEY (treatment_id, treatment_date),
    CONSTRAINT ck_treatment_id CHECK (treatment_id ~ '^[0-9]{1,12}$'),
    CONSTRAINT ck_treatment_times CHECK (ended_at > started_at),
    CONSTRAINT ck_treatment_needle_gauge CHECK (needle_gauge_arterial BETWEEN 14 AND 17 AND needle_gauge_venous BETWEEN 14 AND 17)
) PARTITION BY RANGE (treatment_date);
COMMENT ON TABLE vat.treatment IS 'In-center treatments from the hourly feed, latest version only. Partitioned by month of treatment_date.';
COMMENT ON COLUMN vat.treatment.treatment_id IS '[C2] RenalPath treatment number. Unique in RenalPath, never reused.';
COMMENT ON COLUMN vat.treatment.treatment_date IS '[C2] Date of the treatment. Does not change when a record is sent again. Partition key.';
COMMENT ON COLUMN vat.treatment.patient_id IS '[C2] The patient.';
COMMENT ON COLUMN vat.treatment.facility_id IS '[C2] Clinic where it was given.';
COMMENT ON COLUMN vat.treatment.started_at IS '[C2] Start of the treatment.';
COMMENT ON COLUMN vat.treatment.ended_at IS '[C2] End of the treatment.';
COMMENT ON COLUMN vat.treatment.feed_access_code IS '[C2] Access used as sent: AVF, AVG or CVC.';
COMMENT ON COLUMN vat.treatment.side_code IS '[C2] Side of the access used as sent.';
COMMENT ON COLUMN vat.treatment.access_id IS '[C2] Access record the treatment was given through. Found by the database from type and side; empty when there is none or more than one.';
COMMENT ON COLUMN vat.treatment.matches_access_in_use IS '[C2] True when type and side are those of the access in use that day. False puts the treatment on list S8. Set by the database.';
COMMENT ON COLUMN vat.treatment.is_check_abnormal IS '[C2] True when the pre-treatment access check was abnormal.';
COMMENT ON COLUMN vat.treatment.needle_gauge_arterial IS '[C2] Gauge of the arterial needle. Empty for a catheter.';
COMMENT ON COLUMN vat.treatment.needle_gauge_venous IS '[C2] Gauge of the venous needle. Both gauges filled means two needles (OI-5).';
COMMENT ON COLUMN vat.treatment.cannulation_attempts IS '[C2] Cannulation attempts. Empty for a catheter.';
COMMENT ON COLUMN vat.treatment.blood_flow_avg_ml_min IS '[C2] Average blood flow of the treatment, mL/min.';
COMMENT ON COLUMN vat.treatment.arterial_pressure_avg_mmhg IS '[C2] Average arterial pressure, mmHg. Negative.';
COMMENT ON COLUMN vat.treatment.venous_pressure_avg_mmhg IS '[C2] Average venous pressure, mmHg.';
COMMENT ON COLUMN vat.treatment.had_infiltration IS '[C2] Whether the needle infiltrated. Empty for a catheter.';
COMMENT ON COLUMN vat.treatment.treatment_status_code IS '[C2] New, corrected or cancelled. Cancelled treatments stay but are left out of every list.';
COMMENT ON COLUMN vat.treatment.source_updated_at IS '[C2] Last change in RenalPath. An older version can never replace a newer one (BR-10).';
COMMENT ON COLUMN vat.treatment.load_id IS '[C1] Load that last wrote the row.';
CREATE TABLE vat.treatment_finding (
    treatment_id       varchar(12) NOT NULL,
    treatment_date     date        NOT NULL,
    check_finding_code varchar(20) NOT NULL,
    load_id            bigint      NOT NULL,
    CONSTRAINT pk_treatment_finding PRIMARY KEY (treatment_id, treatment_date, check_finding_code)
) PARTITION BY RANGE (treatment_date);
COMMENT ON TABLE vat.treatment_finding IS 'Findings of the pre-treatment access check, one row per finding. Partitioned like treatment.';
COMMENT ON COLUMN vat.treatment_finding.treatment_id IS '[C2] The treatment.';
COMMENT ON COLUMN vat.treatment_finding.treatment_date IS '[C2] Date of the treatment. Partition key.';
COMMENT ON COLUMN vat.treatment_finding.check_finding_code IS '[C2] Finding.';
COMMENT ON COLUMN vat.treatment_finding.load_id IS '[C1] Load that last wrote the row.';

-- 4.6 Removal after ten years ---------------------------------------------------------------------
CREATE TABLE vat.removal_list (
    removal_list_id bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    list_name       varchar(100) NOT NULL,
    approved_at     timestamptz,
    approved_by     bigint,
    created_at      timestamptz  NOT NULL DEFAULT now(),
    created_by      bigint,
    updated_at      timestamptz  NOT NULL DEFAULT now(),
    updated_by      bigint,
    row_version     integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_removal_list PRIMARY KEY (removal_list_id),
    CONSTRAINT uq_removal_list_name UNIQUE (list_name),
    CONSTRAINT ck_removal_list_approved CHECK ((approved_at IS NULL) = (approved_by IS NULL))
);
COMMENT ON TABLE vat.removal_list IS 'Lists of patients whose records are to be removed. HIM approves a list before anything is removed.';
COMMENT ON COLUMN vat.removal_list.removal_list_id IS '[C1] Surrogate key.';
COMMENT ON COLUMN vat.removal_list.list_name IS '[C1] Name of the list, for example 2036-Q4.';
COMMENT ON COLUMN vat.removal_list.approved_at IS '[C1] When HIM approved the list. Set by the database from approved_by.';
COMMENT ON COLUMN vat.removal_list.approved_by IS '[C1] HIM specialist who approved it.';
CREATE TABLE vat.removal_list_patient (
    removal_list_patient_id bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    removal_list_id         bigint      NOT NULL,
    patient_id              bigint,
    removed_at              timestamptz,
    created_at              timestamptz NOT NULL DEFAULT now(),
    created_by              bigint,
    updated_at              timestamptz NOT NULL DEFAULT now(),
    updated_by              bigint,
    row_version             integer     NOT NULL DEFAULT 1,
    CONSTRAINT pk_removal_list_patient PRIMARY KEY (removal_list_patient_id),
    CONSTRAINT uq_removal_list_patient UNIQUE (removal_list_id, patient_id),
    CONSTRAINT ck_removal_list_patient_removed CHECK ((removed_at IS NULL) = (patient_id IS NOT NULL))
);
COMMENT ON TABLE vat.removal_list_patient IS 'Patients on a removal list.';
COMMENT ON COLUMN vat.removal_list_patient.removal_list_patient_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat.removal_list_patient.removal_list_id IS '[C2] The list.';
COMMENT ON COLUMN vat.removal_list_patient.patient_id IS '[C2] The patient. Emptied when the patient is removed.';
COMMENT ON COLUMN vat.removal_list_patient.removed_at IS '[C2] When the records were removed.';

-- 4.7 Staging -------------------------------------------------------------------------------------
CREATE TABLE vat_stage.load (
    load_id       bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    file_name     varchar(100) NOT NULL,
    file_kind     varchar(20)  NOT NULL,
    load_status   varchar(20)  NOT NULL DEFAULT 'RUNNING',
    started_at    timestamptz  NOT NULL DEFAULT now(),
    finished_at   timestamptz,
    rows_read     integer,
    rows_loaded   integer,
    rows_rejected integer,
    CONSTRAINT pk_load PRIMARY KEY (load_id),
    CONSTRAINT ck_load_file_kind CHECK (file_kind IN ('PATCEN', 'TXFEED', 'ACCESS_LOG', 'FACILITY')),
    CONSTRAINT ck_load_status CHECK (load_status IN ('RUNNING', 'DONE', 'FAILED')),
    CONSTRAINT ck_load_finished CHECK ((load_status = 'RUNNING') = (finished_at IS NULL)),
    CONSTRAINT ck_load_rows CHECK (load_status <> 'DONE' OR (rows_read IS NOT NULL AND rows_loaded IS NOT NULL AND rows_rejected IS NOT NULL AND rows_read = rows_loaded + rows_rejected))
);
COMMENT ON TABLE vat_stage.load IS 'One row for each file loaded. Kept as long as any row carries its load_id.';
COMMENT ON COLUMN vat_stage.load.load_id IS '[C1] Surrogate key. Carried by every row a file wrote.';
COMMENT ON COLUMN vat_stage.load.file_name IS '[C1] Name of the file.';
COMMENT ON COLUMN vat_stage.load.file_kind IS '[C1] PATCEN, TXFEED, ACCESS_LOG (old spreadsheet) or FACILITY.';
COMMENT ON COLUMN vat_stage.load.load_status IS '[C1] RUNNING, DONE or FAILED.';
COMMENT ON COLUMN vat_stage.load.started_at IS '[C1] Start of the load.';
COMMENT ON COLUMN vat_stage.load.finished_at IS '[C1] End of the load.';
COMMENT ON COLUMN vat_stage.load.rows_read IS '[C1] Rows in the file, without the header.';
COMMENT ON COLUMN vat_stage.load.rows_loaded IS '[C1] Rows accepted, including those that changed nothing.';
COMMENT ON COLUMN vat_stage.load.rows_rejected IS '[C1] Rows written to load_reject.';
CREATE TABLE vat_stage.load_reject (
    load_reject_id bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    load_id        bigint       NOT NULL,
    sheet_name     varchar(31),
    line_no        integer      NOT NULL,
    field_name     varchar(60),
    reject_reason  varchar(300) NOT NULL,
    raw_line       text         NOT NULL,
    resolved_at    timestamptz,
    CONSTRAINT pk_load_reject PRIMARY KEY (load_reject_id)
);
COMMENT ON TABLE vat_stage.load_reject IS 'Rows that could not be loaded, with the reason.';
COMMENT ON COLUMN vat_stage.load_reject.load_reject_id IS '[C1] Surrogate key.';
COMMENT ON COLUMN vat_stage.load_reject.load_id IS '[C1] The load.';
COMMENT ON COLUMN vat_stage.load_reject.sheet_name IS '[C1] Sheet, for an old spreadsheet.';
COMMENT ON COLUMN vat_stage.load_reject.line_no IS '[C1] Line in the file or sheet.';
COMMENT ON COLUMN vat_stage.load_reject.field_name IS '[C1] Field at fault, where it is one field.';
COMMENT ON COLUMN vat_stage.load_reject.reject_reason IS '[C3] Why the row was rejected. Database messages can quote patient data.';
COMMENT ON COLUMN vat_stage.load_reject.raw_line IS '[C3] The row as received.';
COMMENT ON COLUMN vat_stage.load_reject.resolved_at IS '[C1] When the row was loaded after all or set aside.';
CREATE TABLE vat_stage.patcen (
    patcen_id              bigint  GENERATED ALWAYS AS IDENTITY NOT NULL,
    load_id                bigint  NOT NULL,
    line_no                integer NOT NULL,
    mrn                    text,
    prior_mrn              text,
    last_name              text,
    first_name             text,
    middle_init            text,
    dob                    text,
    sex                    text,
    home_facility_no       text,
    home_facility_eff_date text,
    visit_facility_no      text,
    visit_from_date        text,
    visit_thru_date        text,
    pt_status              text,
    status_date            text,
    modality               text,
    first_dialysis_date    text,
    provider_no            text,
    last_upd_ts            text,
    CONSTRAINT pk_patcen PRIMARY KEY (patcen_id),
    CONSTRAINT uq_patcen_line UNIQUE (load_id, line_no)
);
COMMENT ON TABLE vat_stage.patcen IS 'Nightly census as received, one column per field. Removed 30 days after the load.';
COMMENT ON COLUMN vat_stage.patcen.patcen_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat_stage.patcen.load_id IS '[C1] The load.';
COMMENT ON COLUMN vat_stage.patcen.line_no IS '[C1] Line in the file or sheet.';
COMMENT ON COLUMN vat_stage.patcen.mrn IS '[C3] Field 1, MRN.';
COMMENT ON COLUMN vat_stage.patcen.prior_mrn IS '[C3] Field 2, PRIOR_MRN.';
COMMENT ON COLUMN vat_stage.patcen.last_name IS '[C3] Field 3, LAST_NAME.';
COMMENT ON COLUMN vat_stage.patcen.first_name IS '[C3] Field 4, FIRST_NAME.';
COMMENT ON COLUMN vat_stage.patcen.middle_init IS '[C3] Field 5, MIDDLE_INIT.';
COMMENT ON COLUMN vat_stage.patcen.dob IS '[C3] Field 6, DOB.';
COMMENT ON COLUMN vat_stage.patcen.sex IS '[C2] Field 7, SEX.';
COMMENT ON COLUMN vat_stage.patcen.home_facility_no IS '[C2] Field 8, HOME_FACILITY_NO.';
COMMENT ON COLUMN vat_stage.patcen.home_facility_eff_date IS '[C2] Field 9, HOME_FACILITY_EFF_DATE.';
COMMENT ON COLUMN vat_stage.patcen.visit_facility_no IS '[C2] Field 10, VISIT_FACILITY_NO.';
COMMENT ON COLUMN vat_stage.patcen.visit_from_date IS '[C2] Field 11, VISIT_FROM_DATE.';
COMMENT ON COLUMN vat_stage.patcen.visit_thru_date IS '[C2] Field 12, VISIT_THRU_DATE.';
COMMENT ON COLUMN vat_stage.patcen.pt_status IS '[C2] Field 13, PT_STATUS.';
COMMENT ON COLUMN vat_stage.patcen.status_date IS '[C2] Field 14, STATUS_DATE.';
COMMENT ON COLUMN vat_stage.patcen.modality IS '[C2] Field 15, MODALITY.';
COMMENT ON COLUMN vat_stage.patcen.first_dialysis_date IS '[C2] Field 16, FIRST_DIALYSIS_DATE.';
COMMENT ON COLUMN vat_stage.patcen.provider_no IS '[C2] Field 17, PROVIDER_NO.';
COMMENT ON COLUMN vat_stage.patcen.last_upd_ts IS '[C2] Field 18, LAST_UPD_TS.';
CREATE TABLE vat_stage.txfeed (
    txfeed_id          bigint  GENERATED ALWAYS AS IDENTITY NOT NULL,
    load_id            bigint  NOT NULL,
    line_no            integer NOT NULL,
    treatment_id       text,
    mrn                text,
    facility_no        text,
    treatment_date     text,
    start_ts           text,
    end_ts             text,
    access_used        text,
    access_side        text,
    pre_check          text,
    pre_check_findings text,
    needle_ga_art      text,
    needle_ga_ven      text,
    cann_attempts      text,
    bfr_avg            text,
    art_press          text,
    ven_press          text,
    infiltration       text,
    rec_status         text,
    last_upd_ts        text,
    CONSTRAINT pk_txfeed PRIMARY KEY (txfeed_id),
    CONSTRAINT uq_txfeed_line UNIQUE (load_id, line_no)
);
COMMENT ON TABLE vat_stage.txfeed IS 'Hourly treatment file as received, one column per field. Removed 30 days after the load.';
COMMENT ON COLUMN vat_stage.txfeed.txfeed_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat_stage.txfeed.load_id IS '[C1] The load.';
COMMENT ON COLUMN vat_stage.txfeed.line_no IS '[C1] Line in the file or sheet.';
COMMENT ON COLUMN vat_stage.txfeed.treatment_id IS '[C2] Field 1, TREATMENT_ID.';
COMMENT ON COLUMN vat_stage.txfeed.mrn IS '[C3] Field 2, MRN.';
COMMENT ON COLUMN vat_stage.txfeed.facility_no IS '[C2] Field 3, FACILITY_NO.';
COMMENT ON COLUMN vat_stage.txfeed.treatment_date IS '[C2] Field 4, TREATMENT_DATE.';
COMMENT ON COLUMN vat_stage.txfeed.start_ts IS '[C2] Field 5, START_TS.';
COMMENT ON COLUMN vat_stage.txfeed.end_ts IS '[C2] Field 6, END_TS.';
COMMENT ON COLUMN vat_stage.txfeed.access_used IS '[C2] Field 7, ACCESS_USED.';
COMMENT ON COLUMN vat_stage.txfeed.access_side IS '[C2] Field 8, ACCESS_SIDE.';
COMMENT ON COLUMN vat_stage.txfeed.pre_check IS '[C2] Field 9, PRE_CHECK.';
COMMENT ON COLUMN vat_stage.txfeed.pre_check_findings IS '[C2] Field 10, PRE_CHECK_FINDINGS.';
COMMENT ON COLUMN vat_stage.txfeed.needle_ga_art IS '[C2] Field 11, NEEDLE_GA_ART.';
COMMENT ON COLUMN vat_stage.txfeed.needle_ga_ven IS '[C2] Field 12, NEEDLE_GA_VEN.';
COMMENT ON COLUMN vat_stage.txfeed.cann_attempts IS '[C2] Field 13, CANN_ATTEMPTS.';
COMMENT ON COLUMN vat_stage.txfeed.bfr_avg IS '[C2] Field 14, BFR_AVG.';
COMMENT ON COLUMN vat_stage.txfeed.art_press IS '[C2] Field 15, ART_PRESS.';
COMMENT ON COLUMN vat_stage.txfeed.ven_press IS '[C2] Field 16, VEN_PRESS.';
COMMENT ON COLUMN vat_stage.txfeed.infiltration IS '[C2] Field 17, INFILTRATION.';
COMMENT ON COLUMN vat_stage.txfeed.rec_status IS '[C2] Field 18, REC_STATUS.';
COMMENT ON COLUMN vat_stage.txfeed.last_upd_ts IS '[C2] Field 19, LAST_UPD_TS.';
CREATE TABLE vat_stage.access_log (
    access_log_id bigint  GENERATED ALWAYS AS IDENTITY NOT NULL,
    load_id       bigint  NOT NULL,
    line_no       integer NOT NULL,
    patient       text,
    mrn           text,
    dob           text,
    shift         text,
    access        text,
    side          text,
    av_placed     text,
    first_used    text,
    placed_by     text,
    cvc_placed    text,
    cvc_days      text,
    last_flow     text,
    flow_date     text,
    interventions text,
    infection     text,
    plan_notes    text,
    CONSTRAINT pk_access_log PRIMARY KEY (access_log_id),
    CONSTRAINT uq_access_log_line UNIQUE (load_id, line_no)
);
COMMENT ON TABLE vat_stage.access_log IS 'Sheet "HD Access Log" of a clinic''s old spreadsheet as received. Used once per clinic.';
COMMENT ON COLUMN vat_stage.access_log.access_log_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat_stage.access_log.load_id IS '[C1] The load.';
COMMENT ON COLUMN vat_stage.access_log.line_no IS '[C1] Line in the file or sheet.';
COMMENT ON COLUMN vat_stage.access_log.patient IS '[C3] Column A, Patient.';
COMMENT ON COLUMN vat_stage.access_log.mrn IS '[C3] Column B, MRN.';
COMMENT ON COLUMN vat_stage.access_log.dob IS '[C3] Column C, DOB.';
COMMENT ON COLUMN vat_stage.access_log.shift IS '[C2] Column D, Shift.';
COMMENT ON COLUMN vat_stage.access_log.access IS '[C2] Column E, Access.';
COMMENT ON COLUMN vat_stage.access_log.side IS '[C2] Column F, Side.';
COMMENT ON COLUMN vat_stage.access_log.av_placed IS '[C2] Column G, AV placed.';
COMMENT ON COLUMN vat_stage.access_log.first_used IS '[C2] Column H, 1st used.';
COMMENT ON COLUMN vat_stage.access_log.placed_by IS '[C2] Column I, Placed by.';
COMMENT ON COLUMN vat_stage.access_log.cvc_placed IS '[C2] Column J, CVC placed.';
COMMENT ON COLUMN vat_stage.access_log.cvc_days IS '[C2] Column K, CVC days.';
COMMENT ON COLUMN vat_stage.access_log.last_flow IS '[C2] Column L, Last flow mL/min.';
COMMENT ON COLUMN vat_stage.access_log.flow_date IS '[C2] Column M, Flow date.';
COMMENT ON COLUMN vat_stage.access_log.interventions IS '[C3] Column N, Interventions.';
COMMENT ON COLUMN vat_stage.access_log.infection IS '[C2] Column O, Infection 2026.';
COMMENT ON COLUMN vat_stage.access_log.plan_notes IS '[C3] Column P, Plan / notes.';
CREATE TABLE vat_stage.access_log_removed (
    access_log_removed_id bigint  GENERATED ALWAYS AS IDENTITY NOT NULL,
    load_id               bigint  NOT NULL,
    line_no               integer NOT NULL,
    patient               text,
    mrn                   text,
    access                text,
    side_site             text,
    placed                text,
    out_stopped           text,
    why                   text,
    notes                 text,
    CONSTRAINT pk_access_log_removed PRIMARY KEY (access_log_removed_id),
    CONSTRAINT uq_access_log_removed_line UNIQUE (load_id, line_no)
);
COMMENT ON TABLE vat_stage.access_log_removed IS 'Sheet "Removed-Abandoned" of a clinic''s old spreadsheet as received. Used once per clinic.';
COMMENT ON COLUMN vat_stage.access_log_removed.access_log_removed_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat_stage.access_log_removed.load_id IS '[C1] The load.';
COMMENT ON COLUMN vat_stage.access_log_removed.line_no IS '[C1] Line in the file or sheet.';
COMMENT ON COLUMN vat_stage.access_log_removed.patient IS '[C3] Column A, Patient.';
COMMENT ON COLUMN vat_stage.access_log_removed.mrn IS '[C3] Column B, MRN.';
COMMENT ON COLUMN vat_stage.access_log_removed.access IS '[C2] Column C, Access.';
COMMENT ON COLUMN vat_stage.access_log_removed.side_site IS '[C2] Column D, Side / site.';
COMMENT ON COLUMN vat_stage.access_log_removed.placed IS '[C2] Column E, Placed.';
COMMENT ON COLUMN vat_stage.access_log_removed.out_stopped IS '[C2] Column F, Out / stopped.';
COMMENT ON COLUMN vat_stage.access_log_removed.why IS '[C2] Column G, Why.';
COMMENT ON COLUMN vat_stage.access_log_removed.notes IS '[C3] Column H, Notes.';
CREATE TABLE vat_stage.access_log_infection (
    access_log_infection_id bigint  GENERATED ALWAYS AS IDENTITY NOT NULL,
    load_id                 bigint  NOT NULL,
    line_no                 integer NOT NULL,
    patient                 text,
    mrn                     text,
    event_date              text,
    access                  text,
    what                    text,
    organism                text,
    comments                text,
    CONSTRAINT pk_access_log_infection PRIMARY KEY (access_log_infection_id),
    CONSTRAINT uq_access_log_infection_line UNIQUE (load_id, line_no)
);
COMMENT ON TABLE vat_stage.access_log_infection IS 'Sheet "Infections 2026" of a clinic''s old spreadsheet as received. Used once per clinic.';
COMMENT ON COLUMN vat_stage.access_log_infection.access_log_infection_id IS '[C2] Surrogate key.';
COMMENT ON COLUMN vat_stage.access_log_infection.load_id IS '[C1] The load.';
COMMENT ON COLUMN vat_stage.access_log_infection.line_no IS '[C1] Line in the file or sheet.';
COMMENT ON COLUMN vat_stage.access_log_infection.patient IS '[C3] Column A, Patient.';
COMMENT ON COLUMN vat_stage.access_log_infection.mrn IS '[C3] Column B, MRN.';
COMMENT ON COLUMN vat_stage.access_log_infection.event_date IS '[C2] Column C, Event date.';
COMMENT ON COLUMN vat_stage.access_log_infection.access IS '[C2] Column D, Access.';
COMMENT ON COLUMN vat_stage.access_log_infection.what IS '[C2] Column E, What.';
COMMENT ON COLUMN vat_stage.access_log_infection.organism IS '[C2] Column F, Organism.';
COMMENT ON COLUMN vat_stage.access_log_infection.comments IS '[C3] Column G, Comments.';
CREATE TABLE vat_stage.facility_list (
    facility_list_id bigint GENERATED ALWAYS AS IDENTITY NOT NULL,
    facility_no      text,
    facility_name    text,
    fac_type         text,
    region_code      text,
    region_name      text,
    city             text,
    state            text,
    stations         text,
    open_date        text,
    time_zone        text,
    CONSTRAINT pk_facility_list PRIMARY KEY (facility_list_id)
);
COMMENT ON TABLE vat_stage.facility_list IS 'facility_list.csv as received. Emptied by each run of vat_stage.load_facility_list().';
COMMENT ON COLUMN vat_stage.facility_list.facility_list_id IS '[C0] Surrogate key.';
COMMENT ON COLUMN vat_stage.facility_list.facility_no IS '[C0] Column 1, FACILITY_NO.';
COMMENT ON COLUMN vat_stage.facility_list.facility_name IS '[C0] Column 2, FACILITY_NAME.';
COMMENT ON COLUMN vat_stage.facility_list.fac_type IS '[C0] Column 3, FAC_TYPE.';
COMMENT ON COLUMN vat_stage.facility_list.region_code IS '[C0] Column 4, REGION_CODE.';
COMMENT ON COLUMN vat_stage.facility_list.region_name IS '[C0] Column 5, REGION_NAME.';
COMMENT ON COLUMN vat_stage.facility_list.city IS '[C0] Column 6, CITY.';
COMMENT ON COLUMN vat_stage.facility_list.state IS '[C0] Column 7, STATE.';
COMMENT ON COLUMN vat_stage.facility_list.stations IS '[C0] Column 8, STATIONS.';
COMMENT ON COLUMN vat_stage.facility_list.open_date IS '[C0] Column 9, OPEN_DATE.';
COMMENT ON COLUMN vat_stage.facility_list.time_zone IS '[C0] Column 10, TIME_ZONE.';

-- 4.8 Audit ---------------------------------------------------------------------------------------
CREATE TABLE vat_audit.change_log (
    change_log_id bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    changed_at    timestamptz NOT NULL DEFAULT now(),
    app_user_id   bigint,
    db_role       varchar(63) NOT NULL,
    table_name    varchar(63) NOT NULL,
    row_id        bigint      NOT NULL,
    patient_id    bigint,
    action        varchar(10) NOT NULL,
    old_values    jsonb,
    new_values    jsonb,
    CONSTRAINT pk_change_log PRIMARY KEY (change_log_id, changed_at),
    CONSTRAINT ck_change_log_action CHECK (action IN ('INSERT', 'UPDATE', 'VOID', 'REMOVE'))
) PARTITION BY RANGE (changed_at);
COMMENT ON TABLE vat_audit.change_log IS 'One row for each insert, update and void a person makes. Written by a trigger. Partitioned by month, kept six years.';
COMMENT ON COLUMN vat_audit.change_log.change_log_id IS '[C1] Surrogate key.';
COMMENT ON COLUMN vat_audit.change_log.changed_at IS '[C2] When. Partition key.';
COMMENT ON COLUMN vat_audit.change_log.app_user_id IS '[C1] Who. Empty only for work done by a DBA outside the application.';
COMMENT ON COLUMN vat_audit.change_log.db_role IS '[C1] Database role the change was made under.';
COMMENT ON COLUMN vat_audit.change_log.table_name IS '[C1] Table changed.';
COMMENT ON COLUMN vat_audit.change_log.row_id IS '[C2] Primary key of the row.';
COMMENT ON COLUMN vat_audit.change_log.patient_id IS '[C2] The patient. No foreign key: the audit row outlives the patient''s records. Empty for user and assignment tables.';
COMMENT ON COLUMN vat_audit.change_log.action IS '[C1] INSERT, UPDATE, VOID, or REMOVE for removal after ten years.';
COMMENT ON COLUMN vat_audit.change_log.old_values IS '[C3] The row before the change.';
COMMENT ON COLUMN vat_audit.change_log.new_values IS '[C3] The row after the change.';
CREATE TABLE vat_audit.view_log (
    view_log_id bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    viewed_at   timestamptz NOT NULL DEFAULT now(),
    app_user_id bigint      NOT NULL DEFAULT vat.app_user_id(),
    db_role     varchar(63) NOT NULL DEFAULT current_user,
    patient_id  bigint      NOT NULL,
    screen_code varchar(20) NOT NULL,
    CONSTRAINT pk_view_log PRIMARY KEY (view_log_id, viewed_at)
) PARTITION BY RANGE (viewed_at);
COMMENT ON TABLE vat_audit.view_log IS 'One row each time a user opens a patient''s record. Written by the application. Partitioned by month, kept six years.';
COMMENT ON COLUMN vat_audit.view_log.view_log_id IS '[C1] Surrogate key.';
COMMENT ON COLUMN vat_audit.view_log.viewed_at IS '[C2] When. Partition key. Set by the database.';
COMMENT ON COLUMN vat_audit.view_log.app_user_id IS '[C1] Who. Set by the database from app.user_id.';
COMMENT ON COLUMN vat_audit.view_log.db_role IS '[C1] Role at the time. Set by the database.';
COMMENT ON COLUMN vat_audit.view_log.patient_id IS '[C2] Patient whose record was opened. No foreign key: the audit row outlives the patient''s records.';
COMMENT ON COLUMN vat_audit.view_log.screen_code IS '[C1] Screen, for example S2.';

-- ================================================================================================
-- 5. Foreign keys
-- ================================================================================================
-- All with ON DELETE RESTRICT. Keys that carry patient_id make sure an entry and its access, referral or
-- earlier event belong to the same patient. They are deferrable so that vat.merge_chart() can move a whole chart.
ALTER TABLE vat.region
    ADD CONSTRAINT fk_region_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_region_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.facility_type
    ADD CONSTRAINT fk_facility_type_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_facility_type_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.outside_provider_type
    ADD CONSTRAINT fk_outside_provider_type_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_outside_provider_type_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.user_role
    ADD CONSTRAINT fk_user_role_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_user_role_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.sex
    ADD CONSTRAINT fk_sex_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_sex_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.patient_status
    ADD CONSTRAINT fk_patient_status_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_status_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.modality
    ADD CONSTRAINT fk_modality_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_modality_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.side
    ADD CONSTRAINT fk_side_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_side_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.date_precision
    ADD CONSTRAINT fk_date_precision_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_date_precision_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.feed_access
    ADD CONSTRAINT fk_feed_access_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_feed_access_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.treatment_status
    ADD CONSTRAINT fk_treatment_status_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_treatment_status_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.access_type
    ADD CONSTRAINT fk_access_type_feed_access_code FOREIGN KEY (feed_access_code) REFERENCES vat.feed_access (feed_access_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_type_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_type_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.access_site
    ADD CONSTRAINT fk_access_site_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_site_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.access_type_site
    ADD CONSTRAINT fk_access_type_site_access_type_code FOREIGN KEY (access_type_code) REFERENCES vat.access_type (access_type_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_type_site_access_site_code FOREIGN KEY (access_site_code) REFERENCES vat.access_site (access_site_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_type_site_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_type_site_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.access_status
    ADD CONSTRAINT fk_access_status_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_status_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.end_reason
    ADD CONSTRAINT fk_end_reason_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_end_reason_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.procedure_type
    ADD CONSTRAINT fk_procedure_type_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_procedure_type_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.procedure_result
    ADD CONSTRAINT fk_procedure_result_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_procedure_result_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.infection_kind
    ADD CONSTRAINT fk_infection_kind_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_kind_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.culture_result
    ADD CONSTRAINT fk_culture_result_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_culture_result_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.organism
    ADD CONSTRAINT fk_organism_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_organism_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.measurement_method
    ADD CONSTRAINT fk_measurement_method_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_measurement_method_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.referral_reason
    ADD CONSTRAINT fk_referral_reason_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_reason_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.referral_urgency
    ADD CONSTRAINT fk_referral_urgency_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_urgency_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.referral_status
    ADD CONSTRAINT fk_referral_status_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_status_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.check_finding
    ADD CONSTRAINT fk_check_finding_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_check_finding_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.facility
    ADD CONSTRAINT fk_facility_facility_type_code FOREIGN KEY (facility_type_code) REFERENCES vat.facility_type (facility_type_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_facility_region_code FOREIGN KEY (region_code) REFERENCES vat.region (region_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_facility_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat.outside_provider
    ADD CONSTRAINT fk_outside_provider_outside_provider_type_code FOREIGN KEY (outside_provider_type_code) REFERENCES vat.outside_provider_type (outside_provider_type_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_outside_provider_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_outside_provider_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.app_user
    ADD CONSTRAINT fk_app_user_user_role_code FOREIGN KEY (user_role_code) REFERENCES vat.user_role (user_role_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_app_user_facility_id FOREIGN KEY (facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_app_user_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_app_user_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.app_user_clinic
    ADD CONSTRAINT fk_app_user_clinic_app_user_id FOREIGN KEY (app_user_id) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_app_user_clinic_facility_id FOREIGN KEY (facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_app_user_clinic_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_app_user_clinic_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.app_user_region
    ADD CONSTRAINT fk_app_user_region_app_user_id FOREIGN KEY (app_user_id) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_app_user_region_region_code FOREIGN KEY (region_code) REFERENCES vat.region (region_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_app_user_region_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_app_user_region_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.flow_limit
    ADD CONSTRAINT fk_flow_limit_access_type_code FOREIGN KEY (access_type_code) REFERENCES vat.access_type (access_type_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_flow_limit_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_flow_limit_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.patient
    ADD CONSTRAINT fk_patient_sex_code FOREIGN KEY (sex_code) REFERENCES vat.sex (sex_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_patient_status_code FOREIGN KEY (patient_status_code) REFERENCES vat.patient_status (patient_status_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_modality_code FOREIGN KEY (modality_code) REFERENCES vat.modality (modality_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_surviving_patient_id FOREIGN KEY (surviving_patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat.patient_mrn
    ADD CONSTRAINT fk_patient_mrn_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_mrn_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat.patient_home_clinic
    ADD CONSTRAINT fk_patient_home_clinic_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_home_clinic_facility_id FOREIGN KEY (facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_home_clinic_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat.patient_visit
    ADD CONSTRAINT fk_patient_visit_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_visit_facility_id FOREIGN KEY (facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_visit_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat.patient_legal_hold
    ADD CONSTRAINT fk_patient_legal_hold_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_legal_hold_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_patient_legal_hold_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.chart_merge
    ADD CONSTRAINT fk_chart_merge_retired_patient_id FOREIGN KEY (retired_patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_chart_merge_surviving_patient_id FOREIGN KEY (surviving_patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_chart_merge_merged_by FOREIGN KEY (merged_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_chart_merge_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat.access
    ADD CONSTRAINT fk_access_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_access_type_code FOREIGN KEY (access_type_code) REFERENCES vat.access_type (access_type_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_type_site FOREIGN KEY (access_type_code, access_site_code) REFERENCES vat.access_type_site (access_type_code, access_site_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_side_code FOREIGN KEY (side_code) REFERENCES vat.side (side_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_placed_date_precision_code FOREIGN KEY (placed_date_precision_code) REFERENCES vat.date_precision (date_precision_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_facility_id FOREIGN KEY (facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_outside_provider_id FOREIGN KEY (outside_provider_id) REFERENCES vat.outside_provider (outside_provider_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_first_used_date_precision_code FOREIGN KEY (first_used_date_precision_code) REFERENCES vat.date_precision (date_precision_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_access_status_code FOREIGN KEY (access_status_code) REFERENCES vat.access_status (access_status_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_ended_date_precision_code FOREIGN KEY (ended_date_precision_code) REFERENCES vat.date_precision (date_precision_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_end_reason_code FOREIGN KEY (end_reason_code) REFERENCES vat.end_reason (end_reason_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_replaced_access_id FOREIGN KEY (replaced_access_id, patient_id) REFERENCES vat.access (access_id, patient_id) ON DELETE RESTRICT DEFERRABLE,
    ADD CONSTRAINT fk_access_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_voided_by FOREIGN KEY (voided_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.access_use
    ADD CONSTRAINT fk_access_use_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_use_access_id FOREIGN KEY (access_id, patient_id) REFERENCES vat.access (access_id, patient_id) ON DELETE RESTRICT DEFERRABLE,
    ADD CONSTRAINT fk_access_use_from_date_precision_code FOREIGN KEY (from_date_precision_code) REFERENCES vat.date_precision (date_precision_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_use_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_use_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_use_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_use_voided_by FOREIGN KEY (voided_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.referral
    ADD CONSTRAINT fk_referral_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_clinic_facility_id FOREIGN KEY (clinic_facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_referral_reason_code FOREIGN KEY (referral_reason_code) REFERENCES vat.referral_reason (referral_reason_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_referral_urgency_code FOREIGN KEY (referral_urgency_code) REFERENCES vat.referral_urgency (referral_urgency_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_center_facility_id FOREIGN KEY (center_facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_outside_provider_id FOREIGN KEY (outside_provider_id) REFERENCES vat.outside_provider (outside_provider_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_referral_status_code FOREIGN KEY (referral_status_code) REFERENCES vat.referral_status (referral_status_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_referral_voided_by FOREIGN KEY (voided_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.access_procedure
    ADD CONSTRAINT fk_access_procedure_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_procedure_access_id FOREIGN KEY (access_id, patient_id) REFERENCES vat.access (access_id, patient_id) ON DELETE RESTRICT DEFERRABLE,
    ADD CONSTRAINT fk_access_procedure_procedure_type_code FOREIGN KEY (procedure_type_code) REFERENCES vat.procedure_type (procedure_type_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_procedure_facility_id FOREIGN KEY (facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_procedure_outside_provider_id FOREIGN KEY (outside_provider_id) REFERENCES vat.outside_provider (outside_provider_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_procedure_referral_id FOREIGN KEY (referral_id, patient_id) REFERENCES vat.referral (referral_id, patient_id) ON DELETE RESTRICT DEFERRABLE,
    ADD CONSTRAINT fk_access_procedure_procedure_result_code FOREIGN KEY (procedure_result_code) REFERENCES vat.procedure_result (procedure_result_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_procedure_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_procedure_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_procedure_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_procedure_voided_by FOREIGN KEY (voided_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.flow_result
    ADD CONSTRAINT fk_flow_result_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_flow_result_access_id FOREIGN KEY (access_id, patient_id) REFERENCES vat.access (access_id, patient_id) ON DELETE RESTRICT DEFERRABLE,
    ADD CONSTRAINT fk_flow_result_measurement_method_code FOREIGN KEY (measurement_method_code) REFERENCES vat.measurement_method (measurement_method_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_flow_result_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_flow_result_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_flow_result_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_flow_result_voided_by FOREIGN KEY (voided_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.infection_event
    ADD CONSTRAINT fk_infection_event_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_access_id FOREIGN KEY (access_id, patient_id) REFERENCES vat.access (access_id, patient_id) ON DELETE RESTRICT DEFERRABLE,
    ADD CONSTRAINT fk_infection_event_facility_id FOREIGN KEY (facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_infection_kind_code FOREIGN KEY (infection_kind_code) REFERENCES vat.infection_kind (infection_kind_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_culture_result_code FOREIGN KEY (culture_result_code) REFERENCES vat.culture_result (culture_result_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_earlier_infection_event_id FOREIGN KEY (earlier_infection_event_id, patient_id) REFERENCES vat.infection_event (infection_event_id, patient_id) ON DELETE RESTRICT DEFERRABLE,
    ADD CONSTRAINT fk_infection_event_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_voided_by FOREIGN KEY (voided_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.infection_event_organism
    ADD CONSTRAINT fk_infection_event_organism_infection_event_id FOREIGN KEY (infection_event_id, patient_id) REFERENCES vat.infection_event (infection_event_id, patient_id) ON DELETE RESTRICT DEFERRABLE,
    ADD CONSTRAINT fk_infection_event_organism_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_organism_organism_code FOREIGN KEY (organism_code) REFERENCES vat.organism (organism_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_organism_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_organism_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_organism_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_infection_event_organism_voided_by FOREIGN KEY (voided_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.access_plan
    ADD CONSTRAINT fk_access_plan_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_plan_access_type_code FOREIGN KEY (access_type_code) REFERENCES vat.access_type (access_type_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_plan_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_plan_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_plan_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_access_plan_voided_by FOREIGN KEY (voided_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.treatment
    ADD CONSTRAINT fk_treatment_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_treatment_facility_id FOREIGN KEY (facility_id) REFERENCES vat.facility (facility_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_treatment_feed_access_code FOREIGN KEY (feed_access_code) REFERENCES vat.feed_access (feed_access_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_treatment_side_code FOREIGN KEY (side_code) REFERENCES vat.side (side_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_treatment_access_id FOREIGN KEY (access_id, patient_id) REFERENCES vat.access (access_id, patient_id) ON DELETE RESTRICT DEFERRABLE,
    ADD CONSTRAINT fk_treatment_treatment_status_code FOREIGN KEY (treatment_status_code) REFERENCES vat.treatment_status (treatment_status_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_treatment_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat.treatment_finding
    ADD CONSTRAINT fk_treatment_finding_treatment_id FOREIGN KEY (treatment_id, treatment_date) REFERENCES vat.treatment (treatment_id, treatment_date) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_treatment_finding_check_finding_code FOREIGN KEY (check_finding_code) REFERENCES vat.check_finding (check_finding_code) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_treatment_finding_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat.removal_list
    ADD CONSTRAINT fk_removal_list_approved_by FOREIGN KEY (approved_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_removal_list_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_removal_list_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat.removal_list_patient
    ADD CONSTRAINT fk_removal_list_patient_removal_list_id FOREIGN KEY (removal_list_id) REFERENCES vat.removal_list (removal_list_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_removal_list_patient_patient_id FOREIGN KEY (patient_id) REFERENCES vat.patient (patient_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_removal_list_patient_created_by FOREIGN KEY (created_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT,
    ADD CONSTRAINT fk_removal_list_patient_updated_by FOREIGN KEY (updated_by) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat_stage.load_reject
    ADD CONSTRAINT fk_load_reject_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat_stage.patcen
    ADD CONSTRAINT fk_patcen_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat_stage.txfeed
    ADD CONSTRAINT fk_txfeed_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat_stage.access_log
    ADD CONSTRAINT fk_access_log_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat_stage.access_log_removed
    ADD CONSTRAINT fk_access_log_removed_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat_stage.access_log_infection
    ADD CONSTRAINT fk_access_log_infection_load_id FOREIGN KEY (load_id) REFERENCES vat_stage.load (load_id) ON DELETE RESTRICT;
ALTER TABLE vat_audit.change_log
    ADD CONSTRAINT fk_change_log_app_user_id FOREIGN KEY (app_user_id) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;
ALTER TABLE vat_audit.view_log
    ADD CONSTRAINT fk_view_log_app_user_id FOREIGN KEY (app_user_id) REFERENCES vat.app_user (app_user_id) ON DELETE RESTRICT;

-- ================================================================================================
-- 6. Indexes
-- ================================================================================================
-- Primary keys, unique and exclusion constraints bring their own. Not indexed, for the reasons in the design
-- document: foreign keys to code tables, to app_user in the standard columns, and to vat_stage.load.
CREATE INDEX ix_app_user_facility                  ON vat.app_user (facility_id);
CREATE INDEX ix_app_user_clinic_user               ON vat.app_user_clinic (app_user_id);
CREATE INDEX ix_app_user_clinic_facility           ON vat.app_user_clinic (facility_id);
CREATE INDEX ix_app_user_region_user               ON vat.app_user_region (app_user_id);

CREATE INDEX ix_patient_name                       ON vat.patient (last_name_key, birth_date);                          -- S6
CREATE INDEX ix_patient_surviving                  ON vat.patient (surviving_patient_id) WHERE surviving_patient_id IS NOT NULL;
CREATE INDEX ix_patient_mrn_patient                ON vat.patient_mrn (patient_id);
CREATE UNIQUE INDEX uq_patient_mrn_current         ON vat.patient_mrn (patient_id) WHERE is_current;                     -- one current MRN
CREATE INDEX ix_patient_home_clinic_facility       ON vat.patient_home_clinic (facility_id, to_date, from_date) INCLUDE (patient_id);   -- row rules, S1, S3, S4
CREATE INDEX ix_patient_visit_facility             ON vat.patient_visit (facility_id, thru_date) INCLUDE (patient_id);   -- row rules
CREATE INDEX ix_patient_legal_hold_patient         ON vat.patient_legal_hold (patient_id);
CREATE UNIQUE INDEX uq_patient_legal_hold_open     ON vat.patient_legal_hold (patient_id) WHERE released_date IS NULL;   -- one open hold
CREATE INDEX ix_chart_merge_surviving              ON vat.chart_merge (surviving_patient_id);

CREATE INDEX ix_access_patient                     ON vat.access (patient_id, placed_date DESC);                         -- S1, S2, S3
CREATE INDEX ix_access_facility                    ON vat.access (facility_id);
CREATE INDEX ix_access_outside_provider            ON vat.access (outside_provider_id);
CREATE INDEX ix_access_replaced                    ON vat.access (replaced_access_id);
CREATE UNIQUE INDEX uq_access_same_day             ON vat.access (patient_id, access_type_code, access_site_code, side_code, placed_date)
                                                      WHERE voided_at IS NULL AND placed_date_precision_code = 'DAY';      -- no double entry

CREATE INDEX ix_access_use_patient                 ON vat.access_use (patient_id, from_date DESC);                       -- S2
CREATE INDEX ix_access_use_access                  ON vat.access_use (access_id);
CREATE INDEX ix_access_use_open                    ON vat.access_use (patient_id) INCLUDE (access_id) WHERE to_date IS NULL AND voided_at IS NULL;   -- S1, S3, S4

CREATE INDEX ix_referral_patient                   ON vat.referral (patient_id, made_date DESC);                         -- S2
CREATE INDEX ix_referral_clinic                    ON vat.referral (clinic_facility_id, closed_date, made_date);         -- S7
CREATE INDEX ix_referral_center                    ON vat.referral (center_facility_id, closed_date, made_date);         -- S7, row rules
CREATE INDEX ix_referral_outside_provider          ON vat.referral (outside_provider_id);

CREATE INDEX ix_access_procedure_patient           ON vat.access_procedure (patient_id, procedure_date DESC);            -- S2
CREATE INDEX ix_access_procedure_access            ON vat.access_procedure (access_id);
CREATE INDEX ix_access_procedure_facility          ON vat.access_procedure (facility_id, procedure_date);
CREATE INDEX ix_access_procedure_outside_provider  ON vat.access_procedure (outside_provider_id);
CREATE INDEX ix_access_procedure_referral          ON vat.access_procedure (referral_id);

CREATE INDEX ix_flow_result_patient                ON vat.flow_result (patient_id, measured_date DESC);                  -- S2
CREATE INDEX ix_flow_result_access                 ON vat.flow_result (access_id, measured_date DESC, flow_result_id DESC);   -- S1, S4
CREATE UNIQUE INDEX uq_flow_result_same_day        ON vat.flow_result (access_id, measured_date, measurement_method_code)
                                                      WHERE voided_at IS NULL;                                             -- no double entry

CREATE INDEX ix_infection_event_patient            ON vat.infection_event (patient_id, event_date DESC);                 -- S2
CREATE INDEX ix_infection_event_access             ON vat.infection_event (access_id);
CREATE INDEX ix_infection_event_facility           ON vat.infection_event (facility_id, event_date);                     -- S5
CREATE INDEX ix_infection_event_earlier            ON vat.infection_event (earlier_infection_event_id);
CREATE INDEX ix_infection_event_organism_event     ON vat.infection_event_organism (infection_event_id);                 -- S2, S5
CREATE INDEX ix_infection_event_organism_patient   ON vat.infection_event_organism (patient_id);
CREATE UNIQUE INDEX uq_infection_event_organism    ON vat.infection_event_organism (infection_event_id, organism_code)
                                                      WHERE voided_at IS NULL;                                             -- each organism once

CREATE INDEX ix_access_plan_patient                ON vat.access_plan (patient_id, created_at DESC);                     -- S2
CREATE UNIQUE INDEX uq_access_plan_current         ON vat.access_plan (patient_id)
                                                      WHERE superseded_at IS NULL AND voided_at IS NULL;                   -- one current plan (BR-11)

CREATE INDEX ix_treatment_facility                 ON vat.treatment (facility_id, treatment_date);                       -- S8
CREATE INDEX ix_treatment_patient                  ON vat.treatment (patient_id, treatment_date DESC);
CREATE INDEX ix_treatment_access                   ON vat.treatment (access_id, treatment_date DESC);                    -- two-needle count (OI-5)

CREATE INDEX ix_removal_list_patient_patient       ON vat.removal_list_patient (patient_id);

CREATE UNIQUE INDEX uq_load_file_name_done         ON vat_stage.load (file_name) WHERE load_status = 'DONE' AND file_kind <> 'FACILITY';   -- a file counts once
CREATE INDEX ix_load_reject_load                   ON vat_stage.load_reject (load_id);

CREATE INDEX ix_change_log_patient                 ON vat_audit.change_log (patient_id, changed_at);
CREATE INDEX ix_change_log_user                    ON vat_audit.change_log (app_user_id, changed_at);
CREATE INDEX ix_view_log_patient                   ON vat_audit.view_log (patient_id, viewed_at);
CREATE INDEX ix_view_log_user                      ON vat_audit.view_log (app_user_id, viewed_at);

-- ================================================================================================
-- 7. Partitions
-- ================================================================================================
-- One partition a month for the first 24 months from go-live in October 2026, two before it for set-up and
-- testing, and a default partition.
-- Audit months begin at 00:00 UTC. The platform's monthly job adds later partitions, 12 months ahead.
DO $$
DECLARE
  v_parent text;
  v_month  date;
  v_name   text;
BEGIN
  FOREACH v_parent IN ARRAY ARRAY['vat.treatment', 'vat.treatment_finding', 'vat_audit.change_log', 'vat_audit.view_log'] LOOP
    FOR i IN 0..25 LOOP
      v_month := (DATE '2026-08-01' + make_interval(months => i))::date;
      v_name  := v_parent || to_char(v_month, '_"p"YYYY_MM');
      IF v_parent LIKE 'vat_audit.%' THEN
        EXECUTE format('CREATE TABLE %s PARTITION OF %s FOR VALUES FROM (%L) TO (%L)', v_name, v_parent,
                       v_month || ' 00:00:00+00', (v_month + interval '1 month')::date || ' 00:00:00+00');
      ELSE
        EXECUTE format('CREATE TABLE %s PARTITION OF %s FOR VALUES FROM (%L) TO (%L)', v_name, v_parent,
                       v_month, (v_month + interval '1 month')::date);
      END IF;
      EXECUTE format('COMMENT ON TABLE %s IS %L', v_name, 'Partition of ' || v_parent || ' for ' || to_char(v_month, 'YYYY-MM') || '.');
    END LOOP;
    EXECUTE format('CREATE TABLE %s_default PARTITION OF %s DEFAULT', v_parent, v_parent);
    EXECUTE format('COMMENT ON TABLE %s_default IS %L', v_parent, 'Partition of ' || v_parent || ' for dates without a partition of their own.');
  END LOOP;
END
$$;

-- ================================================================================================
-- 8. Functions
-- ================================================================================================
-- 8.1 Today ----------------------------------------------------------------------------------------

-- A "not in the future" check must not refuse an Arizona nurse just after midnight, so it uses the
-- latest date at any of our facilities.
CREATE FUNCTION vat.latest_today() RETURNS date
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
  SELECT coalesce(max((now() AT TIME ZONE z.time_zone)::date), (now() AT TIME ZONE 'America/Los_Angeles')::date)
  FROM (SELECT DISTINCT time_zone FROM vat.facility) AS z
$$;
COMMENT ON FUNCTION vat.latest_today() IS 'The latest calendar date at any of our facilities right now.';

-- 8.2 Who may see and change which patient ---------------------------------------------------------
-- The policies pass current_user, the role the application switched to. A user whose own role does not
-- match that database role gets nothing.

CREATE FUNCTION vat.is_signed_in(p_db_role name) RETURNS boolean
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
  SELECT EXISTS (SELECT 1
                 FROM vat.app_user u
                 JOIN vat.user_role r ON r.user_role_code = u.user_role_code
                 WHERE u.app_user_id = vat.app_user_id() AND u.is_active AND r.db_role = p_db_role)
$$;
COMMENT ON FUNCTION vat.is_signed_in(name) IS 'True when app.user_id is an active user whose role belongs to this database role.';

CREATE FUNCTION vat.user_center_id(p_db_role name) RETURNS bigint
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
  SELECT u.facility_id
  FROM vat.app_user u
  WHERE u.app_user_id = vat.app_user_id() AND u.user_role_code = 'CENTER_COORD' AND vat.is_signed_in(p_db_role)
$$;
COMMENT ON FUNCTION vat.user_center_id(name) IS 'Access center of the signed-in coordinator.';

CREATE FUNCTION vat.readable_patient_id(p_db_role name) RETURNS SETOF bigint
LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
ROWS 300
AS $$
DECLARE
  v_user bigint := vat.app_user_id();
BEGIN
  IF v_user IS NULL OR NOT vat.is_signed_in(p_db_role) THEN
    RETURN;
  END IF;

  IF p_db_role IN ('vat_access_nurse', 'vat_clinic_viewer') THEN
    -- Home clinic is one of the user's clinics, or was until no more than 60 days ago (OI-3).
    RETURN QUERY
      SELECT h.patient_id
      FROM vat.app_user_clinic c
      JOIN vat.facility f ON f.facility_id = c.facility_id
      CROSS JOIN LATERAL (SELECT (now() AT TIME ZONE f.time_zone)::date AS today) d
      JOIN vat.patient_home_clinic h ON h.facility_id = c.facility_id
       AND h.from_date <= d.today AND (h.to_date IS NULL OR h.to_date >= d.today - 60)
      WHERE c.app_user_id = v_user AND c.from_date <= d.today AND (c.to_date IS NULL OR c.to_date >= d.today)
      UNION
      SELECT v.patient_id
      FROM vat.app_user_clinic c
      JOIN vat.facility f ON f.facility_id = c.facility_id
      CROSS JOIN LATERAL (SELECT (now() AT TIME ZONE f.time_zone)::date AS today) d
      JOIN vat.patient_visit v ON v.facility_id = c.facility_id
       AND d.today BETWEEN v.from_date AND v.thru_date AND NOT v.is_cancelled
      WHERE c.app_user_id = v_user AND c.from_date <= d.today AND (c.to_date IS NULL OR c.to_date >= d.today);

  ELSIF p_db_role = 'vat_region_manager' THEN
    RETURN QUERY SELECT w.patient_id FROM vat.writable_patient_id(p_db_role) AS w (patient_id);

  ELSIF p_db_role = 'vat_center_coord' THEN
    -- Referral to the coordinator's center, from the day it is made until 90 days after it is closed.
    RETURN QUERY
      SELECT DISTINCT r.patient_id
      FROM vat.facility f
      CROSS JOIN LATERAL (SELECT (now() AT TIME ZONE f.time_zone)::date AS today) d
      JOIN vat.referral r ON r.center_facility_id = f.facility_id
       AND r.voided_at IS NULL AND (r.closed_date IS NULL OR r.closed_date >= d.today - 90)
      WHERE f.facility_id = vat.user_center_id(p_db_role);
  END IF;
END
$$;

CREATE FUNCTION vat.writable_patient_id(p_db_role name) RETURNS SETOF bigint
LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
ROWS 300
AS $$
DECLARE
  v_user bigint := vat.app_user_id();
BEGIN
  IF v_user IS NULL OR NOT vat.is_signed_in(p_db_role) THEN
    RETURN;
  END IF;

  IF p_db_role = 'vat_access_nurse' THEN
    -- Present home clinic, or a visit in progress. Never the old clinic after a transfer.
    RETURN QUERY
      SELECT h.patient_id
      FROM vat.app_user_clinic c
      JOIN vat.facility f ON f.facility_id = c.facility_id
      CROSS JOIN LATERAL (SELECT (now() AT TIME ZONE f.time_zone)::date AS today) d
      JOIN vat.patient_home_clinic h ON h.facility_id = c.facility_id
       AND h.from_date <= d.today AND (h.to_date IS NULL OR h.to_date >= d.today)
      WHERE c.app_user_id = v_user AND c.from_date <= d.today AND (c.to_date IS NULL OR c.to_date >= d.today)
      UNION
      SELECT v.patient_id
      FROM vat.app_user_clinic c
      JOIN vat.facility f ON f.facility_id = c.facility_id
      CROSS JOIN LATERAL (SELECT (now() AT TIME ZONE f.time_zone)::date AS today) d
      JOIN vat.patient_visit v ON v.facility_id = c.facility_id
       AND d.today BETWEEN v.from_date AND v.thru_date AND NOT v.is_cancelled
      WHERE c.app_user_id = v_user AND c.from_date <= d.today AND (c.to_date IS NULL OR c.to_date >= d.today);

  ELSIF p_db_role = 'vat_region_manager' THEN
    RETURN QUERY
      SELECT DISTINCT h.patient_id
      FROM vat.app_user_region a
      JOIN vat.facility f ON f.region_code = a.region_code
      CROSS JOIN LATERAL (SELECT (now() AT TIME ZONE f.time_zone)::date AS today) d
      JOIN vat.patient_home_clinic h ON h.facility_id = f.facility_id
       AND h.from_date <= d.today AND (h.to_date IS NULL OR h.to_date >= d.today)
      WHERE a.app_user_id = v_user AND a.from_date <= d.today AND (a.to_date IS NULL OR a.to_date >= d.today);
  END IF;
END
$$;
COMMENT ON FUNCTION vat.readable_patient_id(name) IS 'Patients the signed-in user may see. Used by the row-level security policies.';
COMMENT ON FUNCTION vat.writable_patient_id(name) IS 'Patients the signed-in nurse or regional manager may change. Used by the row-level security policies.';

CREATE FUNCTION vat.sign_in(p_network_login text)
RETURNS TABLE (app_user_id bigint, user_role_code text, db_role text)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
  SELECT u.app_user_id, u.user_role_code::text, r.db_role::text
  FROM vat.app_user u
  JOIN vat.user_role r ON r.user_role_code = u.user_role_code
  WHERE u.network_login = lower(p_network_login) AND u.is_active
$$;
COMMENT ON FUNCTION vat.sign_in(text) IS 'Key, role and database role for a network login. Called once after the network has authenticated the user.';

CREATE FUNCTION vat.my_facility()
RETURNS TABLE (facility_id bigint, facility_no text, facility_name text)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
  SELECT f.facility_id, f.facility_no::text, f.facility_name::text
  FROM vat.facility f
  JOIN vat.app_user u ON u.app_user_id = vat.app_user_id() AND u.is_active
  CROSS JOIN LATERAL (SELECT (now() AT TIME ZONE f.time_zone)::date AS today) d
  WHERE (u.user_role_code = 'CENTER_COORD' AND f.facility_id = u.facility_id)
     OR (u.user_role_code IN ('ACCESS_NURSE', 'CLINIC_VIEWER')
         AND EXISTS (SELECT 1 FROM vat.app_user_clinic c
                     WHERE c.app_user_id = u.app_user_id AND c.facility_id = f.facility_id
                       AND c.from_date <= d.today AND (c.to_date IS NULL OR c.to_date >= d.today)))
     OR (u.user_role_code = 'REGION_MANAGER' AND f.facility_type_code = 'CLINIC'
         AND EXISTS (SELECT 1 FROM vat.app_user_region a
                     WHERE a.app_user_id = u.app_user_id AND a.region_code = f.region_code
                       AND a.from_date <= d.today AND (a.to_date IS NULL OR a.to_date >= d.today)))
$$;
COMMENT ON FUNCTION vat.my_facility() IS 'Clinics or center of the signed-in user, for the clinic picker.';

-- 8.3 Trigger functions ----------------------------------------------------------------------------

CREATE FUNCTION vat.trg_stamp() RETURNS trigger
LANGUAGE plpgsql SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF TG_OP = 'INSERT' THEN
    NEW.created_at  := now();
    NEW.created_by  := vat.app_user_id();
    NEW.updated_at  := NEW.created_at;
    NEW.updated_by  := NEW.created_by;
    NEW.row_version := 1;
  ELSE
    NEW.created_at  := OLD.created_at;
    NEW.created_by  := OLD.created_by;
    NEW.updated_at  := now();
    NEW.updated_by  := vat.app_user_id();
    NEW.row_version := OLD.row_version + 1;
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_stamp() IS 'Fills the standard columns. Whatever the application sends for them is ignored.';

CREATE FUNCTION vat.trg_void() RETURNS trigger
LANGUAGE plpgsql SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF TG_OP = 'INSERT' THEN
    NEW.voided_at := NULL; NEW.voided_by := NULL; NEW.void_reason := NULL;
    RETURN NEW;
  END IF;
  -- Inside vat.merge_chart() and the other owner functions current_user is vat_owner.
  IF OLD.voided_at IS NOT NULL AND current_user <> 'vat_owner' THEN
    RAISE EXCEPTION 'This entry was voided and cannot be changed' USING ERRCODE = 'check_violation', TABLE = TG_TABLE_NAME;
  END IF;
  IF OLD.voided_at IS NULL THEN
    IF NEW.void_reason IS NOT NULL THEN
      NEW.voided_at := now();
      NEW.voided_by := vat.app_user_id();
    ELSE
      NEW.voided_at := NULL;
      NEW.voided_by := NULL;
    END IF;
  ELSE
    NEW.voided_at := OLD.voided_at; NEW.voided_by := OLD.voided_by; NEW.void_reason := OLD.void_reason;
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_void() IS 'Voids an entry when void_reason is filled, recording who and when. A voided entry is frozen (BR-08).';

-- Arguments: date columns. Add ":<precision column>" for a partly known date.
CREATE FUNCTION vat.trg_not_future() RETURNS trigger
LANGUAGE plpgsql SET search_path = pg_catalog, vat, pg_temp
AS $$
DECLARE
  v_new  jsonb := to_jsonb(NEW);
  v_old  jsonb := CASE WHEN TG_OP = 'UPDATE' THEN to_jsonb(OLD) ELSE '{}' END;
  v_arg  text;
  v_col  text;
  v_prec text;
  v_date date;
BEGIN
  FOREACH v_arg IN ARRAY TG_ARGV LOOP
    v_col  := split_part(v_arg, ':', 1);
    v_prec := split_part(v_arg, ':', 2);
    v_date := vat.date_earliest((v_new ->> v_col)::date, v_new ->> v_prec);
    IF (v_new ->> v_col) IS DISTINCT FROM (v_old ->> v_col) AND v_date > vat.latest_today() THEN
      RAISE EXCEPTION '% is in the future', v_col
        USING ERRCODE = 'check_violation', TABLE = TG_TABLE_NAME, COLUMN = v_col;
    END IF;
  END LOOP;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_not_future() IS 'Refuses a date in the future for something done or found (BR-03). "2026" is accepted during 2026.';

-- Arguments: facility column, required facility type.
CREATE FUNCTION vat.trg_facility_type() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
DECLARE
  v_id bigint := (to_jsonb(NEW) ->> TG_ARGV[0])::bigint;
BEGIN
  IF v_id IS NOT NULL
     AND NOT EXISTS (SELECT 1 FROM vat.facility f WHERE f.facility_id = v_id AND f.facility_type_code = TG_ARGV[1]) THEN
    RAISE EXCEPTION '% has to be a facility of type %', TG_ARGV[0], TG_ARGV[1]
      USING ERRCODE = 'check_violation', TABLE = TG_TABLE_NAME, COLUMN = TG_ARGV[0];
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_facility_type() IS 'Checks that a facility is a clinic, or an access center (BR-06).';

CREATE FUNCTION vat.trg_access_live() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF NEW.voided_at IS NULL AND (TG_OP = 'INSERT' OR NEW.access_id IS DISTINCT FROM OLD.access_id)
     AND EXISTS (SELECT 1 FROM vat.access a WHERE a.access_id = NEW.access_id AND a.voided_at IS NOT NULL) THEN
    RAISE EXCEPTION 'The access was voided' USING ERRCODE = 'check_violation', TABLE = TG_TABLE_NAME, COLUMN = 'access_id';
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_access_live() IS 'Refuses a new entry on a voided access.';

CREATE FUNCTION vat.trg_access_check() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF NEW.voided_at IS NOT NULL THEN
    IF OLD.voided_at IS NULL AND (
         EXISTS (SELECT 1 FROM vat.access_use x       WHERE x.access_id = NEW.access_id AND x.voided_at IS NULL)
      OR EXISTS (SELECT 1 FROM vat.access_procedure x WHERE x.access_id = NEW.access_id AND x.voided_at IS NULL)
      OR EXISTS (SELECT 1 FROM vat.flow_result x      WHERE x.access_id = NEW.access_id AND x.voided_at IS NULL)
      OR EXISTS (SELECT 1 FROM vat.infection_event x  WHERE x.access_id = NEW.access_id AND x.voided_at IS NULL)
      OR EXISTS (SELECT 1 FROM vat.access x           WHERE x.replaced_access_id = NEW.access_id AND x.voided_at IS NULL)) THEN
      RAISE EXCEPTION 'Void the entries that belong to this access first' USING ERRCODE = 'check_violation', TABLE = 'access';
    END IF;
    RETURN NEW;
  END IF;

  IF NEW.replaced_access_id IS NOT NULL AND (
       NOT EXISTS (SELECT 1 FROM vat.access_type t WHERE t.access_type_code = NEW.access_type_code AND t.is_catheter)
    OR NOT EXISTS (SELECT 1 FROM vat.access r JOIN vat.access_type t USING (access_type_code)
                   WHERE r.access_id = NEW.replaced_access_id AND t.is_catheter AND r.voided_at IS NULL)) THEN
    RAISE EXCEPTION 'Only a catheter replaces a catheter' USING ERRCODE = 'check_violation', TABLE = 'access', COLUMN = 'replaced_access_id';
  END IF;

  -- The dates must keep covering the periods in use already recorded.
  IF TG_OP = 'UPDATE' AND EXISTS (
       SELECT 1 FROM vat.access_use u
       WHERE u.access_id = NEW.access_id AND u.voided_at IS NULL
         AND (vat.date_latest(u.from_date, u.from_date_precision_code) < vat.date_earliest(NEW.placed_date, NEW.placed_date_precision_code)
           OR coalesce(u.to_date, vat.date_earliest(u.from_date, u.from_date_precision_code)) > vat.date_latest(NEW.ended_date, NEW.ended_date_precision_code))) THEN
    RAISE EXCEPTION 'The access has a period in use outside these dates' USING ERRCODE = 'check_violation', TABLE = 'access';
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_access_check() IS 'Rules of an access that look at other rows: what it replaced, its periods in use, and voiding.';

CREATE FUNCTION vat.trg_access_use_check() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF NEW.voided_at IS NULL AND EXISTS (
       SELECT 1 FROM vat.access a
       WHERE a.access_id = NEW.access_id
         AND (vat.date_latest(NEW.from_date, NEW.from_date_precision_code) < vat.date_earliest(a.placed_date, a.placed_date_precision_code)
           OR coalesce(NEW.to_date, vat.date_earliest(NEW.from_date, NEW.from_date_precision_code)) > vat.date_latest(a.ended_date, a.ended_date_precision_code))) THEN
    RAISE EXCEPTION 'The period in use is outside the dates of the access' USING ERRCODE = 'check_violation', TABLE = 'access_use';
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_access_use_check() IS 'A period in use has to lie between the date placed and the end date of the access.';

-- When HIM voids the open period, the access is no longer in use. HIM has no right to the status itself.
CREATE FUNCTION vat.trg_access_use_voided() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF OLD.voided_at IS NULL AND NEW.voided_at IS NOT NULL AND NEW.to_date IS NULL THEN
    UPDATE vat.access SET access_status_code = 'READY'
    WHERE access_id = NEW.access_id AND access_status_code = 'IN_USE';
  END IF;
  RETURN NULL;
END
$$;
COMMENT ON FUNCTION vat.trg_access_use_voided() IS 'Sets the access back to Ready when its open period in use is voided.';

-- Checked at commit, so that status and period can be saved one after the other within one transaction.
CREATE FUNCTION vat.trg_status_agrees() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
DECLARE
  v_access_id bigint[] := ARRAY[NEW.access_id];
BEGIN
  IF TG_OP = 'UPDATE' THEN
    v_access_id := v_access_id || OLD.access_id;
  END IF;
  IF EXISTS (
       SELECT 1 FROM vat.access a
       WHERE a.access_id = ANY (v_access_id) AND a.voided_at IS NULL
         AND (a.access_status_code = 'IN_USE') <>
             EXISTS (SELECT 1 FROM vat.access_use u
                     WHERE u.access_id = a.access_id AND u.voided_at IS NULL AND u.to_date IS NULL)) THEN
    RAISE EXCEPTION 'Status In use and the open period in use have to go together'
      USING ERRCODE = 'check_violation', TABLE = 'access', COLUMN = 'access_status_code';
  END IF;
  RETURN NULL;
END
$$;
COMMENT ON FUNCTION vat.trg_status_agrees() IS 'At commit: an access has status In use exactly when it has an open period in access_use.';

CREATE FUNCTION vat.trg_access_procedure_check() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF NEW.access_id IS NULL
     AND EXISTS (SELECT 1 FROM vat.procedure_type t WHERE t.procedure_type_code = NEW.procedure_type_code AND t.access_required) THEN
    RAISE EXCEPTION 'This type of procedure needs the access it was done on'
      USING ERRCODE = 'check_violation', TABLE = 'access_procedure', COLUMN = 'access_id';
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_access_procedure_check() IS 'Every procedure names its access, except types that do not need one (vein mapping).';

CREATE FUNCTION vat.trg_flow_result_check() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF (SELECT m.result_kind FROM vat.measurement_method m WHERE m.measurement_method_code = NEW.measurement_method_code)
     IS DISTINCT FROM (CASE WHEN NEW.flow_ml_min IS NOT NULL THEN 'FLOW' ELSE 'RATIO' END) THEN
    RAISE EXCEPTION 'The result does not suit the method'
      USING ERRCODE = 'check_violation', TABLE = 'flow_result', COLUMN = 'measurement_method_code';
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_flow_result_check() IS 'A flow method gives mL/min, a pressure method gives a ratio.';

CREATE FUNCTION vat.trg_infection_event_check() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF NEW.voided_at IS NOT NULL THEN
    IF OLD.voided_at IS NULL AND EXISTS (
         SELECT 1 FROM vat.infection_event x
         WHERE x.earlier_infection_event_id = NEW.infection_event_id AND x.voided_at IS NULL) THEN
      RAISE EXCEPTION 'Later events belong to this one. Correct them first' USING ERRCODE = 'check_violation', TABLE = 'infection_event';
    END IF;
    RETURN NEW;
  END IF;
  IF NEW.earlier_infection_event_id IS NOT NULL AND NOT EXISTS (
       SELECT 1 FROM vat.infection_event x
       WHERE x.infection_event_id = NEW.earlier_infection_event_id AND x.voided_at IS NULL AND x.is_new_event
         AND x.infection_kind_code = NEW.infection_kind_code AND x.event_date <= NEW.event_date) THEN
    RAISE EXCEPTION 'The earlier event has to be a new event of the same kind, on or before this date'
      USING ERRCODE = 'check_violation', TABLE = 'infection_event', COLUMN = 'earlier_infection_event_id';
  END IF;
  IF TG_OP = 'UPDATE' AND EXISTS (
       SELECT 1 FROM vat.infection_event x
       WHERE x.earlier_infection_event_id = NEW.infection_event_id AND x.voided_at IS NULL
         AND (NOT NEW.is_new_event OR x.infection_kind_code <> NEW.infection_kind_code OR x.event_date < NEW.event_date)) THEN
    RAISE EXCEPTION 'Later events belong to this one. Correct them first' USING ERRCODE = 'check_violation', TABLE = 'infection_event';
  END IF;
  IF TG_OP = 'UPDATE' AND NEW.culture_result_code IN ('NOT_DONE', 'NEGATIVE') AND EXISTS (
       SELECT 1 FROM vat.infection_event_organism o
       WHERE o.infection_event_id = NEW.infection_event_id AND o.voided_at IS NULL) THEN
    RAISE EXCEPTION 'The event has organisms, so its culture was positive'
      USING ERRCODE = 'check_violation', TABLE = 'infection_event', COLUMN = 'culture_result_code';
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_infection_event_check() IS 'Keeps a series of infection events consistent (OI-4).';

CREATE FUNCTION vat.trg_infection_event_organism_check() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF NEW.voided_at IS NULL AND EXISTS (
       SELECT 1 FROM vat.infection_event e
       WHERE e.infection_event_id = NEW.infection_event_id
         AND (e.voided_at IS NOT NULL OR e.culture_result_code IN ('NOT_DONE', 'NEGATIVE'))) THEN
    RAISE EXCEPTION 'The event was voided, or had no positive culture'
      USING ERRCODE = 'check_violation', TABLE = 'infection_event_organism';
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_infection_event_organism_check() IS 'Organisms need a culture that was not negative or left out.';

-- Coordinators may set the status but not the closing date, so the database fills it.
CREATE FUNCTION vat.trg_referral_closed() RETURNS trigger
LANGUAGE plpgsql SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF NEW.referral_status_code IN ('CLOSED', 'CANCELLED') THEN
    NEW.closed_date := coalesce(NEW.closed_date, greatest(vat.latest_today(), NEW.made_date));
  ELSE
    NEW.closed_date := NULL;
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_referral_closed() IS 'Fills closed_date when a referral is closed or cancelled, empties it when it is opened again.';

CREATE FUNCTION vat.trg_access_plan_supersede() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF NEW.superseded_at IS NULL THEN
    UPDATE vat.access_plan SET superseded_at = now()
    WHERE patient_id = NEW.patient_id AND superseded_at IS NULL AND voided_at IS NULL;
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_access_plan_supersede() IS 'A new plan takes the place of the current one, which is kept (BR-11).';

CREATE FUNCTION vat.trg_flow_limit_frozen() RETURNS trigger
LANGUAGE plpgsql SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF (TG_OP = 'UPDATE' AND OLD.effective_date <= vat.latest_today()) OR NEW.effective_date <= vat.latest_today() THEN
    RAISE EXCEPTION 'Limits in force cannot be changed. Add a row with a later start date'
      USING ERRCODE = 'check_violation', TABLE = 'flow_limit', COLUMN = 'effective_date';
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_flow_limit_frozen() IS 'Old results keep the limit that applied on their date, so limits change only from a future date (BR-07).';

CREATE FUNCTION vat.trg_removal_list() RETURNS trigger
LANGUAGE plpgsql SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF TG_OP = 'UPDATE' AND OLD.approved_at IS NOT NULL THEN
    RAISE EXCEPTION 'An approved list cannot be changed' USING ERRCODE = 'check_violation', TABLE = 'removal_list';
  END IF;
  -- Whoever approves is the signed-in user, whatever value was sent.
  NEW.approved_by := CASE WHEN NEW.approved_by IS NOT NULL THEN vat.app_user_id() END;
  NEW.approved_at := CASE WHEN NEW.approved_by IS NOT NULL THEN now() END;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_removal_list() IS 'Records who approved a removal list and freezes it.';

CREATE FUNCTION vat.trg_removal_list_patient() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF EXISTS (SELECT 1 FROM vat.removal_list l WHERE l.removal_list_id = NEW.removal_list_id AND l.approved_at IS NOT NULL) THEN
    RAISE EXCEPTION 'An approved list cannot be changed' USING ERRCODE = 'check_violation', TABLE = 'removal_list_patient';
  END IF;
  IF NOT vat.is_removable(NEW.patient_id) THEN
    RAISE EXCEPTION 'The patient is on legal hold, or was not discharged or dead for ten years'
      USING ERRCODE = 'check_violation', TABLE = 'removal_list_patient', COLUMN = 'patient_id';
  END IF;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_removal_list_patient() IS 'Lets only removable patients onto a list that is not approved yet.';

-- 8.4 Treatments and the access they were given through --------------------------------------------

CREATE FUNCTION vat.match_access(p_patient_id bigint, p_date date, p_feed_access_code text, p_side_code text,
                                 OUT access_id bigint, OUT matches_access_in_use boolean)
LANGUAGE plpgsql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
#variable_conflict use_column
DECLARE
  v_found bigint[];
BEGIN
  -- First the access in use that day.
  SELECT a.access_id INTO access_id
  FROM vat.access_use u
  JOIN vat.access a ON a.access_id = u.access_id AND a.voided_at IS NULL
  JOIN vat.access_type t ON t.access_type_code = a.access_type_code
  WHERE u.patient_id = p_patient_id AND u.voided_at IS NULL
    AND daterange(u.from_date, u.to_date, '[]') @> p_date
    AND t.feed_access_code = p_feed_access_code AND a.side_code = p_side_code;
  matches_access_in_use := access_id IS NOT NULL;

  -- Otherwise another access the patient had that day, for example a fistula being tried (OI-5),
  -- but only when there is exactly one it can be.
  IF access_id IS NULL THEN
    SELECT array_agg(a.access_id) INTO v_found
    FROM vat.access a
    JOIN vat.access_type t ON t.access_type_code = a.access_type_code
    WHERE a.patient_id = p_patient_id AND a.voided_at IS NULL
      AND t.feed_access_code = p_feed_access_code AND a.side_code = p_side_code
      AND (a.placed_date IS NULL OR vat.date_earliest(a.placed_date, a.placed_date_precision_code) <= p_date)
      AND (a.ended_date_precision_code IS NULL OR vat.date_latest(a.ended_date, a.ended_date_precision_code) >= p_date);
    IF cardinality(v_found) = 1 THEN
      access_id := v_found[1];
    END IF;
  END IF;
END
$$;
COMMENT ON FUNCTION vat.match_access(bigint, date, text, text) IS 'Finds the access a treatment was given through, and whether it was the access in use that day.';

CREATE FUNCTION vat.trg_treatment_match() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF TG_OP = 'UPDATE' AND NEW.source_updated_at < OLD.source_updated_at THEN
    RAISE EXCEPTION 'Treatment % is already here in a later version', NEW.treatment_id
      USING ERRCODE = 'check_violation', TABLE = 'treatment', COLUMN = 'source_updated_at';
  END IF;
  SELECT m.access_id, m.matches_access_in_use INTO NEW.access_id, NEW.matches_access_in_use
  FROM vat.match_access(NEW.patient_id, NEW.treatment_date, NEW.feed_access_code, NEW.side_code) m;
  RETURN NEW;
END
$$;
COMMENT ON FUNCTION vat.trg_treatment_match() IS 'Ties a treatment to its access and refuses a version older than the one stored (BR-10).';

CREATE FUNCTION vat.rematch_treatments(p_patient_id bigint, p_from date, p_to date) RETURNS void
LANGUAGE sql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
  UPDATE vat.treatment t
  SET access_id = m.access_id, matches_access_in_use = m.matches_access_in_use
  FROM vat.treatment x
  CROSS JOIN LATERAL vat.match_access(x.patient_id, x.treatment_date, x.feed_access_code, x.side_code) m
  WHERE x.patient_id = p_patient_id
    AND x.treatment_date BETWEEN coalesce(p_from, DATE '2000-01-01') AND coalesce(p_to, DATE '9999-12-31')
    AND t.treatment_id = x.treatment_id AND t.treatment_date = x.treatment_date
    AND (x.access_id, x.matches_access_in_use) IS DISTINCT FROM (m.access_id, m.matches_access_in_use)
$$;
COMMENT ON FUNCTION vat.rematch_treatments(bigint, date, date) IS 'Ties treatments already loaded again after an access or a period in use was entered, changed or voided.';

CREATE FUNCTION vat.trg_rematch() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
BEGIN
  IF TG_TABLE_NAME = 'access_use' THEN
    IF TG_OP = 'INSERT' THEN
      PERFORM vat.rematch_treatments(NEW.patient_id, NEW.from_date, NEW.to_date);
    ELSIF (NEW.access_id, NEW.from_date, NEW.to_date, NEW.voided_at) IS DISTINCT FROM (OLD.access_id, OLD.from_date, OLD.to_date, OLD.voided_at) THEN
      PERFORM vat.rematch_treatments(NEW.patient_id,
        CASE WHEN NEW.from_date IS NOT NULL AND OLD.from_date IS NOT NULL THEN least(NEW.from_date, OLD.from_date) END,
        CASE WHEN NEW.to_date IS NOT NULL AND OLD.to_date IS NOT NULL THEN greatest(NEW.to_date, OLD.to_date) END);
    END IF;
  ELSIF TG_OP = 'INSERT' THEN
    PERFORM vat.rematch_treatments(NEW.patient_id, vat.date_earliest(NEW.placed_date, NEW.placed_date_precision_code), NULL);
  ELSIF (NEW.access_type_code, NEW.side_code, NEW.placed_date, NEW.ended_date, NEW.ended_date_precision_code, NEW.voided_at)
        IS DISTINCT FROM (OLD.access_type_code, OLD.side_code, OLD.placed_date, OLD.ended_date, OLD.ended_date_precision_code, OLD.voided_at) THEN
    PERFORM vat.rematch_treatments(NEW.patient_id,
      CASE WHEN NEW.placed_date IS NOT NULL AND OLD.placed_date IS NOT NULL
           THEN least(vat.date_earliest(NEW.placed_date, NEW.placed_date_precision_code), vat.date_earliest(OLD.placed_date, OLD.placed_date_precision_code)) END,
      NULL);
  END IF;
  RETURN NULL;
END
$$;
COMMENT ON FUNCTION vat.trg_rematch() IS 'Calls rematch_treatments for the dates a change touches.';

CREATE FUNCTION vat.two_needle_run(p_access_id bigint) RETURNS integer
LANGUAGE sql STABLE SET search_path = pg_catalog, vat, pg_temp
AS $$
  SELECT count(*)::int
  FROM (SELECT bool_and(t.needle_gauge_arterial IS NOT NULL AND t.needle_gauge_venous IS NOT NULL)
                 OVER (ORDER BY t.treatment_date DESC, t.started_at DESC) AS unbroken
        FROM (SELECT * FROM vat.treatment
              WHERE access_id = p_access_id AND treatment_status_code <> 'X'
              ORDER BY treatment_date DESC, started_at DESC LIMIT 12) t) q
  WHERE unbroken
$$;
COMMENT ON FUNCTION vat.two_needle_run(bigint) IS 'Latest treatments in a row given through this access with two needles, counted up to 12. At three the nurse may change over from the catheter (OI-5).';

-- 8.5 Audit ----------------------------------------------------------------------------------------

-- Argument: name of the column that holds the patient, or "-" when the table has none.
CREATE FUNCTION vat_audit.trg_change() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
DECLARE
  -- current_user is the function owner here; the setting "role" is still what SET ROLE chose.
  v_role text  := CASE WHEN current_setting('role') = 'none' THEN session_user::text ELSE current_setting('role') END;
  v_old  jsonb := CASE WHEN TG_OP = 'UPDATE' THEN to_jsonb(OLD) END;
  v_new  jsonb := to_jsonb(NEW);
BEGIN
  IF v_role IN ('vat_feed', 'svc_vat_feed') THEN      -- traced by load_id (DPS-014, section 7)
    RETURN NULL;
  END IF;
  INSERT INTO vat_audit.change_log (app_user_id, db_role, table_name, row_id, patient_id, action, old_values, new_values)
  VALUES (vat.app_user_id(), v_role, TG_TABLE_NAME,
          (v_new ->> (TG_TABLE_NAME || '_id'))::bigint,
          coalesce(v_new ->> TG_ARGV[0], v_old ->> TG_ARGV[0])::bigint,
          CASE WHEN TG_OP = 'INSERT' THEN 'INSERT'
               WHEN v_old ->> 'voided_at' IS NULL AND v_new ->> 'voided_at' IS NOT NULL THEN 'VOID'
               ELSE 'UPDATE' END,
          v_old, v_new);
  RETURN NULL;
END
$$;
COMMENT ON FUNCTION vat_audit.trg_change() IS 'Writes one row to change_log for each row a person inserts, updates or voids.';

-- 8.6 Merged charts (HIM) --------------------------------------------------------------------------

CREATE FUNCTION vat.merge_chart(p_chart_merge_id bigint) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
DECLARE
  v_retired   bigint;
  v_surviving bigint;
  v_table     text;
BEGIN
  IF NOT vat.is_signed_in('vat_him_specialist') THEN
    RAISE EXCEPTION 'Only HIM merges charts' USING ERRCODE = 'insufficient_privilege';
  END IF;
  SELECT retired_patient_id, surviving_patient_id INTO v_retired, v_surviving
  FROM vat.chart_merge WHERE chart_merge_id = p_chart_merge_id AND merged_at IS NULL
  FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'This merge does not exist or is done' USING ERRCODE = 'no_data_found';
  END IF;

  SET CONSTRAINTS ALL DEFERRED;

  -- The plan on the chart that stays is the current one.
  UPDATE vat.access_plan SET superseded_at = now()
  WHERE patient_id = v_retired AND superseded_at IS NULL AND voided_at IS NULL
    AND EXISTS (SELECT 1 FROM vat.access_plan s
                WHERE s.patient_id = v_surviving AND s.superseded_at IS NULL AND s.voided_at IS NULL);

  -- A hold moves unless the chart that stays has an open one too; is_removable() looks at both charts.
  UPDATE vat.patient_legal_hold SET patient_id = v_surviving
  WHERE patient_id = v_retired
    AND (released_date IS NOT NULL
         OR NOT EXISTS (SELECT 1 FROM vat.patient_legal_hold s WHERE s.patient_id = v_surviving AND s.released_date IS NULL));

  FOREACH v_table IN ARRAY ARRAY['access', 'access_use', 'referral', 'access_procedure', 'flow_result',
                                 'infection_event', 'infection_event_organism', 'access_plan', 'treatment'] LOOP
    EXECUTE format('UPDATE vat.%I SET patient_id = $1 WHERE patient_id = $2', v_table) USING v_surviving, v_retired;
  END LOOP;

  UPDATE vat.patient_mrn SET patient_id = v_surviving, is_current = false WHERE patient_id = v_retired;
  UPDATE vat.patient SET surviving_patient_id = v_surviving WHERE v_retired IN (patient_id, surviving_patient_id);
  UPDATE vat.chart_merge SET merged_at = now(), merged_by = vat.app_user_id() WHERE chart_merge_id = p_chart_merge_id;
  PERFORM vat.rematch_treatments(v_surviving, NULL, NULL);

  SET CONSTRAINTS ALL IMMEDIATE;
EXCEPTION
  WHEN exclusion_violation THEN
    RAISE EXCEPTION 'The two charts have an access in use on the same date. Void the period that is wrong, then merge'
      USING ERRCODE = 'exclusion_violation';
  WHEN unique_violation THEN
    RAISE EXCEPTION 'The two charts hold the same entry twice. Void one of them, then merge'
      USING ERRCODE = 'unique_violation';
END
$$;
COMMENT ON FUNCTION vat.merge_chart(bigint) IS 'Moves every entry of a retired chart to the chart that stays. The retired MRN then finds that patient. Home clinics and visits stay with the retired row.';

-- 8.7 Removal after ten years ----------------------------------------------------------------------

CREATE FUNCTION vat.is_removable(p_patient_id bigint) RETURNS boolean
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
  SELECT EXISTS (SELECT 1 FROM vat.patient p
                 WHERE p.patient_id = p_patient_id AND p.surviving_patient_id IS NULL
                   AND p.patient_status_code IN ('D', 'X')
                   AND p.status_date + interval '10 years' <= vat.latest_today())
     AND NOT EXISTS (SELECT 1 FROM vat.patient_legal_hold h
                     JOIN vat.patient p ON p.patient_id = h.patient_id
                     WHERE p_patient_id IN (p.patient_id, p.surviving_patient_id) AND h.released_date IS NULL)
$$;
COMMENT ON FUNCTION vat.is_removable(bigint) IS 'True ten years after discharge or death when no legal hold is open.';

CREATE FUNCTION vat.remove_patient(p_removal_list_patient_id bigint) RETURNS void
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp
AS $$
DECLARE
  v_patient bigint;
  v_all     bigint[];
  v_mrns    text[];
BEGIN
  SELECT i.patient_id INTO v_patient
  FROM vat.removal_list_patient i
  JOIN vat.removal_list l ON l.removal_list_id = i.removal_list_id AND l.approved_at IS NOT NULL
  WHERE i.removal_list_patient_id = p_removal_list_patient_id AND i.removed_at IS NULL
  FOR UPDATE OF i;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'Not on an approved list, or already removed' USING ERRCODE = 'no_data_found';
  END IF;
  IF NOT vat.is_removable(v_patient) THEN
    RAISE EXCEPTION 'The patient is on legal hold, or was not discharged or dead for ten years' USING ERRCODE = 'check_violation';
  END IF;

  -- The patient and any chart merged into it.
  SELECT array_agg(patient_id) INTO v_all FROM vat.patient WHERE v_patient IN (patient_id, surviving_patient_id);
  SELECT array_agg(mrn) INTO v_mrns FROM vat.patient_mrn WHERE patient_id = ANY (v_all);

  DELETE FROM vat.infection_event_organism WHERE patient_id = ANY (v_all);
  DELETE FROM vat.infection_event          WHERE patient_id = ANY (v_all);
  DELETE FROM vat.flow_result              WHERE patient_id = ANY (v_all);
  DELETE FROM vat.access_procedure         WHERE patient_id = ANY (v_all);
  DELETE FROM vat.referral                 WHERE patient_id = ANY (v_all);
  DELETE FROM vat.access_plan              WHERE patient_id = ANY (v_all);
  DELETE FROM vat.access_use               WHERE patient_id = ANY (v_all);
  DELETE FROM vat.treatment_finding f USING vat.treatment t
   WHERE t.patient_id = ANY (v_all) AND f.treatment_id = t.treatment_id AND f.treatment_date = t.treatment_date;
  DELETE FROM vat.treatment                WHERE patient_id = ANY (v_all);
  DELETE FROM vat.access                   WHERE patient_id = ANY (v_all);
  DELETE FROM vat.patient_visit            WHERE patient_id = ANY (v_all);
  DELETE FROM vat.patient_home_clinic      WHERE patient_id = ANY (v_all);
  DELETE FROM vat.patient_legal_hold       WHERE patient_id = ANY (v_all);
  DELETE FROM vat.chart_merge              WHERE surviving_patient_id = ANY (v_all) OR retired_patient_id = ANY (v_all);
  DELETE FROM vat.patient_mrn              WHERE patient_id = ANY (v_all);
  DELETE FROM vat_stage.patcen             WHERE mrn = ANY (v_mrns) OR prior_mrn = ANY (v_mrns);
  UPDATE vat.removal_list_patient SET patient_id = NULL, removed_at = now() WHERE patient_id = v_patient;
  DELETE FROM vat.patient                  WHERE patient_id = ANY (v_all);

  INSERT INTO vat_audit.change_log (app_user_id, db_role, table_name, row_id, patient_id, action)
  VALUES (vat.app_user_id(), session_user, 'patient', v_patient, v_patient, 'REMOVE');
END
$$;
COMMENT ON FUNCTION vat.remove_patient(bigint) IS 'Removes everything about one patient on an approved list. Run by a DBA. Leaves one audit row.';

-- 8.8 Staging --------------------------------------------------------------------------------------

CREATE FUNCTION vat_stage.purge_staging() RETURNS void
LANGUAGE plpgsql SET search_path = pg_catalog, vat_stage, pg_temp
AS $$
DECLARE
  v_table text;
BEGIN
  FOREACH v_table IN ARRAY ARRAY['patcen', 'txfeed', 'access_log', 'access_log_removed', 'access_log_infection'] LOOP
    EXECUTE format('DELETE FROM vat_stage.%I s USING vat_stage.load l
                    WHERE l.load_id = s.load_id AND l.finished_at < now() - interval ''30 days''', v_table);
  END LOOP;
  -- A rejected row stays until it is dealt with. Census rows need no such care: the next night brings them again.
  DELETE FROM vat_stage.load_reject r USING vat_stage.load l
  WHERE l.load_id = r.load_id
    AND (r.resolved_at < now() - interval '30 days'
         OR (l.file_kind = 'PATCEN' AND l.finished_at < now() - interval '30 days'));
END
$$;
COMMENT ON FUNCTION vat_stage.purge_staging() IS 'Removes staging rows 30 days after their load. Run daily by the loading job.';

CREATE FUNCTION vat_stage.load_facility_list(p_file_name text) RETURNS text
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, vat, vat_stage, pg_temp
AS $$
DECLARE
  v_load bigint;
  v_rows integer;
BEGIN
  SELECT count(*) INTO v_rows FROM vat_stage.facility_list;
  IF v_rows = 0 THEN
    RAISE EXCEPTION 'vat_stage.facility_list is empty. Copy the file into it first';
  END IF;
  INSERT INTO vat_stage.load (file_name, file_kind) VALUES (p_file_name, 'FACILITY') RETURNING load_id INTO v_load;

  INSERT INTO vat.facility (facility_no, facility_name, facility_type_code, region_code, city, state,
                            station_count, opened_date, time_zone, is_active, load_id)
  SELECT facility_no, facility_name, fac_type, region_code, city, state,
         nullif(stations, '')::smallint, nullif(open_date, '')::date, time_zone, true, v_load
  FROM vat_stage.facility_list
  ORDER BY facility_no
  ON CONFLICT (facility_no) DO UPDATE
    SET facility_name = excluded.facility_name, facility_type_code = excluded.facility_type_code,
        region_code = excluded.region_code, city = excluded.city, state = excluded.state,
        station_count = excluded.station_count, opened_date = excluded.opened_date,
        time_zone = excluded.time_zone, is_active = true, load_id = excluded.load_id;

  UPDATE vat.facility SET is_active = false, load_id = v_load WHERE load_id <> v_load AND is_active;
  UPDATE vat_stage.load SET load_status = 'DONE', finished_at = clock_timestamp(),
         rows_read = v_rows, rows_loaded = v_rows, rows_rejected = 0 WHERE load_id = v_load;
  DELETE FROM vat_stage.facility_list;
  RETURN format('%s facilities loaded', v_rows);
END
$$;
COMMENT ON FUNCTION vat_stage.load_facility_list(text) IS 'Loads facility_list.csv from vat_stage.facility_list. Run by a DBA, again whenever the list changes.';

-- ================================================================================================
-- 9. Contents of the code tables
-- ================================================================================================
INSERT INTO vat.region (region_code, description, sort_order) VALUES
    ('R01', 'South Bay', 10),
    ('R02', 'East Bay', 20),
    ('R03', 'Peninsula and North Bay', 30),
    ('R04', 'Central Coast', 40),
    ('R05', 'Sacramento Valley', 50),
    ('R06', 'San Joaquin Valley', 60),
    ('R07', 'Nevada', 70),
    ('R08', 'Arizona', 80);
INSERT INTO vat.facility_type (facility_type_code, description, sort_order) VALUES
    ('CLINIC', 'Dialysis clinic', 10),
    ('ACCESS_CTR', 'Outpatient access center', 20);
INSERT INTO vat.outside_provider_type (outside_provider_type_code, description, sort_order) VALUES
    ('PRACTICE', 'Surgical practice', 10),
    ('HOSPITAL', 'Hospital', 20);
INSERT INTO vat.user_role (user_role_code, description, sort_order, db_role) VALUES
    ('ACCESS_NURSE', 'Clinic access nurse', 10, 'vat_access_nurse'),
    ('CLINIC_VIEWER', 'Clinic viewer', 20, 'vat_clinic_viewer'),
    ('REGION_MANAGER', 'Regional access manager', 30, 'vat_region_manager'),
    ('CENTER_COORD', 'Access center coordinator', 40, 'vat_center_coord'),
    ('QUALITY_ANALYST', 'Quality analyst', 50, 'vat_quality_analyst'),
    ('HIM_SPECIALIST', 'HIM correction specialist', 60, 'vat_him_specialist'),
    ('APP_ADMIN', 'Application administrator', 70, 'vat_app_admin');
INSERT INTO vat.sex (sex_code, description, sort_order) VALUES
    ('F', 'Female', 10),
    ('M', 'Male', 20),
    ('U', 'Unknown', 30);
INSERT INTO vat.patient_status (patient_status_code, description, sort_order) VALUES
    ('A', 'Active', 10),
    ('D', 'Discharged', 20),
    ('X', 'Died', 30);
INSERT INTO vat.modality (modality_code, description, sort_order) VALUES
    ('ICHD', 'In-center hemodialysis', 10),
    ('HHD', 'Home hemodialysis', 20),
    ('PD', 'Peritoneal dialysis', 30);
INSERT INTO vat.side (side_code, description, sort_order) VALUES
    ('L', 'Left', 10),
    ('R', 'Right', 20);
INSERT INTO vat.date_precision (date_precision_code, description, sort_order) VALUES
    ('DAY', 'Full date known', 10),
    ('MONTH', 'Month and year known, stored as the 1st', 20),
    ('YEAR', 'Year known, stored as July 1', 30),
    ('UNKNOWN', 'Date not known, stored empty', 40);
INSERT INTO vat.feed_access (feed_access_code, description, sort_order) VALUES
    ('AVF', 'Fistula', 10),
    ('AVG', 'Graft', 20),
    ('CVC', 'Catheter, tunneled or not', 30);
INSERT INTO vat.treatment_status (treatment_status_code, description, sort_order) VALUES
    ('N', 'New', 10),
    ('C', 'Corrected', 20),
    ('X', 'Cancelled', 30);
INSERT INTO vat.access_type (access_type_code, description, sort_order, is_catheter, feed_access_code) VALUES
    ('AVF', 'Arteriovenous fistula', 10, false, 'AVF'),
    ('AVG', 'Arteriovenous graft', 20, false, 'AVG'),
    ('TDC', 'Tunneled dialysis catheter', 30, true, 'CVC'),
    ('NTC', 'Non-tunneled dialysis catheter', 40, true, 'CVC');
INSERT INTO vat.access_site (access_site_code, description, sort_order) VALUES
    ('RC', 'Radiocephalic, wrist or forearm', 10),
    ('BC', 'Brachiocephalic, upper arm', 20),
    ('BBT', 'Brachiobasilic, transposed', 30),
    ('FA_LOOP', 'Forearm loop', 40),
    ('UA', 'Upper arm', 50),
    ('THIGH', 'Thigh', 60),
    ('IJ', 'Internal jugular vein', 70),
    ('EJ', 'External jugular vein', 80),
    ('SC', 'Subclavian vein', 90),
    ('FEM', 'Femoral vein', 100);
INSERT INTO vat.access_type_site (access_type_code, access_site_code) VALUES
    ('AVF', 'RC'),
    ('AVF', 'BC'),
    ('AVF', 'BBT'),
    ('AVG', 'FA_LOOP'),
    ('AVG', 'UA'),
    ('AVG', 'THIGH'),
    ('TDC', 'IJ'),
    ('TDC', 'EJ'),
    ('TDC', 'SC'),
    ('TDC', 'FEM'),
    ('NTC', 'IJ'),
    ('NTC', 'EJ'),
    ('NTC', 'SC'),
    ('NTC', 'FEM');
INSERT INTO vat.access_status (access_status_code, description, sort_order) VALUES
    ('MATURING', 'Placed, not yet ready', 10),
    ('READY', 'Can be used, not in use', 20),
    ('IN_USE', 'In use', 30),
    ('RESTING', 'Not in use for now', 40),
    ('ENDED', 'Removed or abandoned', 50);
INSERT INTO vat.end_reason (end_reason_code, description, sort_order) VALUES
    ('EXCHANGED', 'Catheter exchanged over a wire', 10),
    ('NOT_NEEDED', 'Catheter out, permanent access working', 20),
    ('INFECTION', 'Infection', 30),
    ('THROMBOSIS', 'Clotted, could not be saved', 40),
    ('NOT_MATURED', 'Never matured', 50),
    ('STEAL', 'Steal syndrome, ligated', 60),
    ('ANEURYSM', 'Aneurysm or overgrowth, ligated', 70),
    ('MALFUNCTION', 'Catheter not working, fell out or cuff exposed', 80),
    ('DIED', 'Patient died', 90),
    ('OTHER', 'Other', 100),
    ('UNKNOWN', 'Not known, old records', 110);
INSERT INTO vat.procedure_type (procedure_type_code, description, sort_order, access_required) VALUES
    ('CREATE', 'Creation of fistula or graft', 10, true),
    ('CATH_IN', 'Catheter placed', 20, true),
    ('CATH_EXCH', 'Catheter exchanged over a wire', 30, true),
    ('CATH_OUT', 'Catheter removed', 40, true),
    ('FGRAM', 'Fistulogram without treatment', 50, true),
    ('PTA', 'Balloon angioplasty', 60, true),
    ('STENT', 'Angioplasty with stent', 70, true),
    ('DECLOT', 'Thrombectomy, with or without angioplasty', 80, true),
    ('REVISE', 'Surgical revision', 90, true),
    ('LIGATE', 'Ligation', 100, true),
    ('MAPPING', 'Vein mapping (before there is an access)', 110, false);
INSERT INTO vat.procedure_result (procedure_result_code, description, sort_order) VALUES
    ('SUCCESS', 'Successful', 10),
    ('PARTIAL', 'Partly successful', 20),
    ('FAILED', 'Not successful', 30),
    ('NA', 'Not applicable', 40);
INSERT INTO vat.infection_kind (infection_kind_code, description, sort_order) VALUES
    ('POS_BC', 'Positive blood culture', 10),
    ('IV_ABX', 'IV antimicrobial started', 20),
    ('LOCAL', 'Pus, redness or increased swelling at the access site', 30);
INSERT INTO vat.culture_result (culture_result_code, description, sort_order) VALUES
    ('NOT_DONE', 'No culture taken', 10),
    ('NEGATIVE', 'Culture negative', 20),
    ('POSITIVE', 'Culture grew one or more organisms', 30);
INSERT INTO vat.organism (organism_code, description, sort_order) VALUES
    ('MSSA', 'Staphylococcus aureus, methicillin susceptible', 10),
    ('MRSA', 'Staphylococcus aureus, methicillin resistant', 20),
    ('CONS', 'Coagulase-negative staphylococci, incl. S. epidermidis', 30),
    ('ENTCOC', 'Enterococcus species', 40),
    ('ECOLI', 'Escherichia coli', 50),
    ('ENTBAC', 'Enterobacter species', 60),
    ('KLEB', 'Klebsiella species', 70),
    ('PSEUD', 'Pseudomonas aeruginosa', 80),
    ('CAND', 'Candida species', 90),
    ('OTHER', 'Other', 100);
INSERT INTO vat.measurement_method (measurement_method_code, description, sort_order, result_kind) VALUES
    ('UDT', 'Ultrasound dilution during treatment, flow', 10, 'FLOW'),
    ('DUPLEX', 'Duplex ultrasound, flow', 20, 'FLOW'),
    ('SVPR', 'Static venous pressure ratio', 30, 'RATIO');
INSERT INTO vat.referral_reason (referral_reason_code, description, sort_order) VALUES
    ('LOW_FLOW', 'Low flow', 10),
    ('HIGH_VP', 'High venous pressure', 20),
    ('NOT_MATURING', 'Fistula not maturing', 30),
    ('CLOTTED', 'Clotted access', 40),
    ('CATH_PROB', 'Catheter problem', 50),
    ('BLEEDING', 'Prolonged bleeding', 60),
    ('ANEURYSM', 'Aneurysm', 70),
    ('NEW_ACCESS', 'New permanent access, incl. vein mapping', 80),
    ('OTHER', 'Other', 90);
INSERT INTO vat.referral_urgency (referral_urgency_code, description, sort_order) VALUES
    ('ROUTINE', 'Routine', 10),
    ('WITHIN_WEEK', 'Within a week', 20),
    ('SAME_DAY', 'Same day', 30);
INSERT INTO vat.referral_status (referral_status_code, description, sort_order) VALUES
    ('MADE', 'Made', 10),
    ('SCHEDULED', 'Appointment made', 20),
    ('SEEN', 'Patient seen', 30),
    ('CLOSED', 'Closed', 40),
    ('CANCELLED', 'Cancelled', 50);
INSERT INTO vat.check_finding (check_finding_code, description, sort_order) VALUES
    ('BRUIT_DIM', 'Bruit or thrill weaker than usual', 10),
    ('BRUIT_ABS', 'No bruit or thrill', 20),
    ('SWELLING', 'Swelling', 30),
    ('REDNESS', 'Redness', 40),
    ('DRAINAGE', 'Drainage', 50),
    ('PAIN', 'Pain', 60),
    ('BLEED_PROLONG', 'Prolonged bleeding after the last treatment', 70);
-- Today's limits (BR-07). The early date lets results from the old spreadsheets be judged by them too.
INSERT INTO vat.flow_limit (access_type_code, effective_date, low_limit_ml_min, drop_percent, drop_ceiling_ml_min) VALUES
    ('AVF', DATE '2000-01-01', 500, 25, 1000),
    ('AVG', DATE '2000-01-01', 600, 25, 1000);

-- ================================================================================================
-- 10. Triggers
-- ================================================================================================
-- Triggers of one table fire in the order of their names.
CREATE TRIGGER tr_region_10_stamp BEFORE INSERT OR UPDATE ON vat.region
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_facility_type_10_stamp BEFORE INSERT OR UPDATE ON vat.facility_type
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_outside_provider_type_10_stamp BEFORE INSERT OR UPDATE ON vat.outside_provider_type
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_user_role_10_stamp BEFORE INSERT OR UPDATE ON vat.user_role
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_sex_10_stamp BEFORE INSERT OR UPDATE ON vat.sex
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_patient_status_10_stamp BEFORE INSERT OR UPDATE ON vat.patient_status
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_modality_10_stamp BEFORE INSERT OR UPDATE ON vat.modality
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_side_10_stamp BEFORE INSERT OR UPDATE ON vat.side
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_date_precision_10_stamp BEFORE INSERT OR UPDATE ON vat.date_precision
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_feed_access_10_stamp BEFORE INSERT OR UPDATE ON vat.feed_access
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_treatment_status_10_stamp BEFORE INSERT OR UPDATE ON vat.treatment_status
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_access_type_10_stamp BEFORE INSERT OR UPDATE ON vat.access_type
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_access_site_10_stamp BEFORE INSERT OR UPDATE ON vat.access_site
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_access_type_site_10_stamp BEFORE INSERT OR UPDATE ON vat.access_type_site
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_access_status_10_stamp BEFORE INSERT OR UPDATE ON vat.access_status
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_end_reason_10_stamp BEFORE INSERT OR UPDATE ON vat.end_reason
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_procedure_type_10_stamp BEFORE INSERT OR UPDATE ON vat.procedure_type
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_procedure_result_10_stamp BEFORE INSERT OR UPDATE ON vat.procedure_result
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_infection_kind_10_stamp BEFORE INSERT OR UPDATE ON vat.infection_kind
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_culture_result_10_stamp BEFORE INSERT OR UPDATE ON vat.culture_result
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_organism_10_stamp BEFORE INSERT OR UPDATE ON vat.organism
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_measurement_method_10_stamp BEFORE INSERT OR UPDATE ON vat.measurement_method
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_referral_reason_10_stamp BEFORE INSERT OR UPDATE ON vat.referral_reason
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_referral_urgency_10_stamp BEFORE INSERT OR UPDATE ON vat.referral_urgency
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_referral_status_10_stamp BEFORE INSERT OR UPDATE ON vat.referral_status
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_check_finding_10_stamp BEFORE INSERT OR UPDATE ON vat.check_finding
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_outside_provider_10_stamp BEFORE INSERT OR UPDATE ON vat.outside_provider
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_app_user_10_stamp BEFORE INSERT OR UPDATE ON vat.app_user
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_app_user_40_center BEFORE INSERT OR UPDATE ON vat.app_user
    FOR EACH ROW EXECUTE FUNCTION vat.trg_facility_type('facility_id', 'ACCESS_CTR');
CREATE TRIGGER tr_app_user_90_audit AFTER INSERT OR UPDATE ON vat.app_user
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('-');
CREATE TRIGGER tr_app_user_clinic_10_stamp BEFORE INSERT OR UPDATE ON vat.app_user_clinic
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_app_user_clinic_40_clinic BEFORE INSERT OR UPDATE ON vat.app_user_clinic
    FOR EACH ROW EXECUTE FUNCTION vat.trg_facility_type('facility_id', 'CLINIC');
CREATE TRIGGER tr_app_user_clinic_90_audit AFTER INSERT OR UPDATE ON vat.app_user_clinic
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('-');
CREATE TRIGGER tr_app_user_region_10_stamp BEFORE INSERT OR UPDATE ON vat.app_user_region
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_app_user_region_90_audit AFTER INSERT OR UPDATE ON vat.app_user_region
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('-');
CREATE TRIGGER tr_flow_limit_10_stamp BEFORE INSERT OR UPDATE ON vat.flow_limit
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_flow_limit_50_frozen BEFORE INSERT OR UPDATE ON vat.flow_limit
    FOR EACH ROW EXECUTE FUNCTION vat.trg_flow_limit_frozen();
CREATE TRIGGER tr_patient_home_clinic_40_clinic BEFORE INSERT OR UPDATE ON vat.patient_home_clinic
    FOR EACH ROW EXECUTE FUNCTION vat.trg_facility_type('facility_id', 'CLINIC');
CREATE TRIGGER tr_patient_visit_40_clinic BEFORE INSERT OR UPDATE ON vat.patient_visit
    FOR EACH ROW EXECUTE FUNCTION vat.trg_facility_type('facility_id', 'CLINIC');
CREATE TRIGGER tr_patient_legal_hold_10_stamp BEFORE INSERT OR UPDATE ON vat.patient_legal_hold
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_patient_legal_hold_30_not_future BEFORE INSERT OR UPDATE ON vat.patient_legal_hold
    FOR EACH ROW EXECUTE FUNCTION vat.trg_not_future('placed_date', 'released_date');
CREATE TRIGGER tr_patient_legal_hold_90_audit AFTER INSERT OR UPDATE ON vat.patient_legal_hold
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');
CREATE TRIGGER tr_chart_merge_90_audit AFTER INSERT OR UPDATE ON vat.chart_merge
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('surviving_patient_id');
CREATE TRIGGER tr_access_10_stamp BEFORE INSERT OR UPDATE ON vat.access
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_access_20_void BEFORE INSERT OR UPDATE ON vat.access
    FOR EACH ROW EXECUTE FUNCTION vat.trg_void();
CREATE TRIGGER tr_access_30_not_future BEFORE INSERT OR UPDATE ON vat.access
    FOR EACH ROW EXECUTE FUNCTION vat.trg_not_future('placed_date:placed_date_precision_code', 'first_used_date:first_used_date_precision_code', 'ended_date:ended_date_precision_code');
CREATE TRIGGER tr_access_40_center BEFORE INSERT OR UPDATE ON vat.access
    FOR EACH ROW EXECUTE FUNCTION vat.trg_facility_type('facility_id', 'ACCESS_CTR');
CREATE TRIGGER tr_access_50_check BEFORE INSERT OR UPDATE ON vat.access
    FOR EACH ROW EXECUTE FUNCTION vat.trg_access_check();
CREATE TRIGGER tr_access_60_rematch AFTER INSERT OR UPDATE ON vat.access
    FOR EACH ROW EXECUTE FUNCTION vat.trg_rematch();
CREATE CONSTRAINT TRIGGER tr_access_70_status_agrees AFTER INSERT OR UPDATE ON vat.access
    DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION vat.trg_status_agrees();
CREATE TRIGGER tr_access_90_audit AFTER INSERT OR UPDATE ON vat.access
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');
CREATE TRIGGER tr_access_use_10_stamp BEFORE INSERT OR UPDATE ON vat.access_use
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_access_use_20_void BEFORE INSERT OR UPDATE ON vat.access_use
    FOR EACH ROW EXECUTE FUNCTION vat.trg_void();
CREATE TRIGGER tr_access_use_30_not_future BEFORE INSERT OR UPDATE ON vat.access_use
    FOR EACH ROW EXECUTE FUNCTION vat.trg_not_future('from_date:from_date_precision_code', 'to_date');
CREATE TRIGGER tr_access_use_40_live BEFORE INSERT OR UPDATE ON vat.access_use
    FOR EACH ROW EXECUTE FUNCTION vat.trg_access_live();
CREATE TRIGGER tr_access_use_50_check BEFORE INSERT OR UPDATE ON vat.access_use
    FOR EACH ROW EXECUTE FUNCTION vat.trg_access_use_check();
CREATE TRIGGER tr_access_use_55_voided AFTER UPDATE ON vat.access_use
    FOR EACH ROW EXECUTE FUNCTION vat.trg_access_use_voided();
CREATE TRIGGER tr_access_use_60_rematch AFTER INSERT OR UPDATE ON vat.access_use
    FOR EACH ROW EXECUTE FUNCTION vat.trg_rematch();
CREATE CONSTRAINT TRIGGER tr_access_use_70_status_agrees AFTER INSERT OR UPDATE ON vat.access_use
    DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION vat.trg_status_agrees();
CREATE TRIGGER tr_access_use_90_audit AFTER INSERT OR UPDATE ON vat.access_use
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');
CREATE TRIGGER tr_referral_10_stamp BEFORE INSERT OR UPDATE ON vat.referral
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_referral_20_void BEFORE INSERT OR UPDATE ON vat.referral
    FOR EACH ROW EXECUTE FUNCTION vat.trg_void();
CREATE TRIGGER tr_referral_25_closed BEFORE INSERT OR UPDATE ON vat.referral
    FOR EACH ROW EXECUTE FUNCTION vat.trg_referral_closed();
CREATE TRIGGER tr_referral_30_not_future BEFORE INSERT OR UPDATE ON vat.referral
    FOR EACH ROW EXECUTE FUNCTION vat.trg_not_future('made_date', 'closed_date');
CREATE TRIGGER tr_referral_40_clinic BEFORE INSERT OR UPDATE ON vat.referral
    FOR EACH ROW EXECUTE FUNCTION vat.trg_facility_type('clinic_facility_id', 'CLINIC');
CREATE TRIGGER tr_referral_41_center BEFORE INSERT OR UPDATE ON vat.referral
    FOR EACH ROW EXECUTE FUNCTION vat.trg_facility_type('center_facility_id', 'ACCESS_CTR');
CREATE TRIGGER tr_referral_90_audit AFTER INSERT OR UPDATE ON vat.referral
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');
CREATE TRIGGER tr_access_procedure_10_stamp BEFORE INSERT OR UPDATE ON vat.access_procedure
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_access_procedure_20_void BEFORE INSERT OR UPDATE ON vat.access_procedure
    FOR EACH ROW EXECUTE FUNCTION vat.trg_void();
CREATE TRIGGER tr_access_procedure_30_not_future BEFORE INSERT OR UPDATE ON vat.access_procedure
    FOR EACH ROW EXECUTE FUNCTION vat.trg_not_future('procedure_date');
CREATE TRIGGER tr_access_procedure_40_center BEFORE INSERT OR UPDATE ON vat.access_procedure
    FOR EACH ROW EXECUTE FUNCTION vat.trg_facility_type('facility_id', 'ACCESS_CTR');
CREATE TRIGGER tr_access_procedure_45_live BEFORE INSERT OR UPDATE ON vat.access_procedure
    FOR EACH ROW EXECUTE FUNCTION vat.trg_access_live();
CREATE TRIGGER tr_access_procedure_50_check BEFORE INSERT OR UPDATE ON vat.access_procedure
    FOR EACH ROW EXECUTE FUNCTION vat.trg_access_procedure_check();
CREATE TRIGGER tr_access_procedure_90_audit AFTER INSERT OR UPDATE ON vat.access_procedure
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');
CREATE TRIGGER tr_flow_result_10_stamp BEFORE INSERT OR UPDATE ON vat.flow_result
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_flow_result_20_void BEFORE INSERT OR UPDATE ON vat.flow_result
    FOR EACH ROW EXECUTE FUNCTION vat.trg_void();
CREATE TRIGGER tr_flow_result_30_not_future BEFORE INSERT OR UPDATE ON vat.flow_result
    FOR EACH ROW EXECUTE FUNCTION vat.trg_not_future('measured_date');
CREATE TRIGGER tr_flow_result_40_live BEFORE INSERT OR UPDATE ON vat.flow_result
    FOR EACH ROW EXECUTE FUNCTION vat.trg_access_live();
CREATE TRIGGER tr_flow_result_50_check BEFORE INSERT OR UPDATE ON vat.flow_result
    FOR EACH ROW EXECUTE FUNCTION vat.trg_flow_result_check();
CREATE TRIGGER tr_flow_result_90_audit AFTER INSERT OR UPDATE ON vat.flow_result
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');
CREATE TRIGGER tr_infection_event_10_stamp BEFORE INSERT OR UPDATE ON vat.infection_event
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_infection_event_20_void BEFORE INSERT OR UPDATE ON vat.infection_event
    FOR EACH ROW EXECUTE FUNCTION vat.trg_void();
CREATE TRIGGER tr_infection_event_30_not_future BEFORE INSERT OR UPDATE ON vat.infection_event
    FOR EACH ROW EXECUTE FUNCTION vat.trg_not_future('event_date');
CREATE TRIGGER tr_infection_event_40_clinic BEFORE INSERT OR UPDATE ON vat.infection_event
    FOR EACH ROW EXECUTE FUNCTION vat.trg_facility_type('facility_id', 'CLINIC');
CREATE TRIGGER tr_infection_event_45_live BEFORE INSERT OR UPDATE ON vat.infection_event
    FOR EACH ROW EXECUTE FUNCTION vat.trg_access_live();
CREATE TRIGGER tr_infection_event_50_check BEFORE INSERT OR UPDATE ON vat.infection_event
    FOR EACH ROW EXECUTE FUNCTION vat.trg_infection_event_check();
CREATE TRIGGER tr_infection_event_90_audit AFTER INSERT OR UPDATE ON vat.infection_event
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');
CREATE TRIGGER tr_infection_event_organism_10_stamp BEFORE INSERT OR UPDATE ON vat.infection_event_organism
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_infection_event_organism_20_void BEFORE INSERT OR UPDATE ON vat.infection_event_organism
    FOR EACH ROW EXECUTE FUNCTION vat.trg_void();
CREATE TRIGGER tr_infection_event_organism_50_check BEFORE INSERT OR UPDATE ON vat.infection_event_organism
    FOR EACH ROW EXECUTE FUNCTION vat.trg_infection_event_organism_check();
CREATE TRIGGER tr_infection_event_organism_90_audit AFTER INSERT OR UPDATE ON vat.infection_event_organism
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');
CREATE TRIGGER tr_access_plan_10_stamp BEFORE INSERT OR UPDATE ON vat.access_plan
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_access_plan_20_void BEFORE INSERT OR UPDATE ON vat.access_plan
    FOR EACH ROW EXECUTE FUNCTION vat.trg_void();
CREATE TRIGGER tr_access_plan_30_not_future BEFORE INSERT OR UPDATE ON vat.access_plan
    FOR EACH ROW EXECUTE FUNCTION vat.trg_not_future('last_discussed_date');
CREATE TRIGGER tr_access_plan_50_supersede BEFORE INSERT ON vat.access_plan
    FOR EACH ROW EXECUTE FUNCTION vat.trg_access_plan_supersede();
CREATE TRIGGER tr_access_plan_90_audit AFTER INSERT OR UPDATE ON vat.access_plan
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');
CREATE TRIGGER tr_treatment_30_not_future BEFORE INSERT OR UPDATE ON vat.treatment
    FOR EACH ROW EXECUTE FUNCTION vat.trg_not_future('treatment_date');
CREATE TRIGGER tr_treatment_50_match BEFORE INSERT OR UPDATE ON vat.treatment
    FOR EACH ROW EXECUTE FUNCTION vat.trg_treatment_match();
CREATE TRIGGER tr_removal_list_10_stamp BEFORE INSERT OR UPDATE ON vat.removal_list
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_removal_list_50_approve BEFORE INSERT OR UPDATE ON vat.removal_list
    FOR EACH ROW EXECUTE FUNCTION vat.trg_removal_list();
CREATE TRIGGER tr_removal_list_patient_10_stamp BEFORE INSERT OR UPDATE ON vat.removal_list_patient
    FOR EACH ROW EXECUTE FUNCTION vat.trg_stamp();
CREATE TRIGGER tr_removal_list_patient_50_check BEFORE INSERT ON vat.removal_list_patient
    FOR EACH ROW EXECUTE FUNCTION vat.trg_removal_list_patient();
CREATE TRIGGER tr_removal_list_patient_90_audit AFTER INSERT OR UPDATE ON vat.removal_list_patient
    FOR EACH ROW EXECUTE FUNCTION vat_audit.trg_change('patient_id');

-- ================================================================================================
-- 11. Row-level security
-- ================================================================================================
-- Enabled and forced on every table that holds patient rows, partitions included. A role without a policy
-- on a table sees none of its rows. Functions in a policy run once per query, not once per row.
-- The policies for vat_owner let the functions and reporting views above work; nobody can connect as vat_owner.
ALTER TABLE vat.patient ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.patient FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.patient_mrn ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.patient_mrn FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.patient_home_clinic ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.patient_home_clinic FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.patient_visit ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.patient_visit FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.access ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.access FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.access_use ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.access_use FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.referral ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.referral FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.access_procedure ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.access_procedure FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.flow_result ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.flow_result FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.infection_event ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.infection_event FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.infection_event_organism ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.infection_event_organism FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.access_plan ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.access_plan FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.treatment ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.treatment FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.treatment_finding ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.treatment_finding FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.patient_legal_hold ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.patient_legal_hold FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.chart_merge ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.chart_merge FORCE ROW LEVEL SECURITY;
ALTER TABLE vat.removal_list_patient ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat.removal_list_patient FORCE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.load_reject ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.load_reject FORCE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.patcen ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.patcen FORCE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.txfeed ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.txfeed FORCE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.access_log ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.access_log FORCE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.access_log_removed ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.access_log_removed FORCE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.access_log_infection ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat_stage.access_log_infection FORCE ROW LEVEL SECURITY;
ALTER TABLE vat_audit.change_log ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat_audit.change_log FORCE ROW LEVEL SECURITY;
ALTER TABLE vat_audit.view_log ENABLE ROW LEVEL SECURITY;
ALTER TABLE vat_audit.view_log FORCE ROW LEVEL SECURITY;

-- Partitions have no policies of their own, so they can only be reached through their parent table.
DO $$
DECLARE
  v_part regclass;
BEGIN
  FOR v_part IN SELECT inhrelid::regclass FROM pg_inherits
                WHERE inhparent IN ('vat.treatment'::regclass, 'vat.treatment_finding'::regclass, 'vat_audit.change_log'::regclass, 'vat_audit.view_log'::regclass)
                  AND inhrelid IN (SELECT oid FROM pg_class WHERE relkind = 'r') LOOP
    EXECUTE format('ALTER TABLE %s ENABLE ROW LEVEL SECURITY', v_part);
    EXECUTE format('ALTER TABLE %s FORCE ROW LEVEL SECURITY', v_part);
  END LOOP;
END
$$;

-- 11.1 Owner and loading job ----------------------------------------------------------------------
CREATE POLICY p_patient_owner ON vat.patient FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_patient_mrn_owner ON vat.patient_mrn FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_patient_home_clinic_owner ON vat.patient_home_clinic FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_patient_visit_owner ON vat.patient_visit FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_access_owner ON vat.access FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_access_use_owner ON vat.access_use FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_referral_owner ON vat.referral FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_access_procedure_owner ON vat.access_procedure FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_flow_result_owner ON vat.flow_result FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_infection_event_owner ON vat.infection_event FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_infection_event_organism_owner ON vat.infection_event_organism FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_access_plan_owner ON vat.access_plan FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_treatment_owner ON vat.treatment FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_treatment_finding_owner ON vat.treatment_finding FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_patient_legal_hold_owner ON vat.patient_legal_hold FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_chart_merge_owner ON vat.chart_merge FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_removal_list_patient_owner ON vat.removal_list_patient FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_load_reject_owner ON vat_stage.load_reject FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_patcen_owner ON vat_stage.patcen FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_txfeed_owner ON vat_stage.txfeed FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_access_log_owner ON vat_stage.access_log FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_access_log_removed_owner ON vat_stage.access_log_removed FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_access_log_infection_owner ON vat_stage.access_log_infection FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_change_log_owner ON vat_audit.change_log FOR ALL TO vat_owner USING (true) WITH CHECK (true);
CREATE POLICY p_view_log_owner ON vat_audit.view_log FOR ALL TO vat_owner USING (true) WITH CHECK (true);

CREATE POLICY p_patient_feed ON vat.patient FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_patient_mrn_feed ON vat.patient_mrn FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_patient_home_clinic_feed ON vat.patient_home_clinic FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_patient_visit_feed ON vat.patient_visit FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_treatment_feed ON vat.treatment FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_treatment_finding_feed ON vat.treatment_finding FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_chart_merge_feed ON vat.chart_merge FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_load_reject_feed ON vat_stage.load_reject FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_patcen_feed ON vat_stage.patcen FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_txfeed_feed ON vat_stage.txfeed FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_access_log_feed ON vat_stage.access_log FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_access_log_removed_feed ON vat_stage.access_log_removed FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_access_log_infection_feed ON vat_stage.access_log_infection FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_access_feed ON vat.access FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_access_use_feed ON vat.access_use FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_referral_feed ON vat.referral FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_access_procedure_feed ON vat.access_procedure FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_flow_result_feed ON vat.flow_result FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_infection_event_feed ON vat.infection_event FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_infection_event_organism_feed ON vat.infection_event_organism FOR ALL TO vat_feed USING (true) WITH CHECK (true);
CREATE POLICY p_access_plan_feed ON vat.access_plan FOR ALL TO vat_feed USING (true) WITH CHECK (true);

-- 11.2 Reading ------------------------------------------------------------------------------------
CREATE POLICY p_patient_read ON vat.patient FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_patient_mrn_read ON vat.patient_mrn FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_patient_home_clinic_read ON vat.patient_home_clinic FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_patient_visit_read ON vat.patient_visit FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_access_read ON vat.access FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_access_use_read ON vat.access_use FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_referral_read ON vat.referral FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_access_procedure_read ON vat.access_procedure FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_flow_result_read ON vat.flow_result FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_infection_event_read ON vat.infection_event FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_infection_event_organism_read ON vat.infection_event_organism FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_access_plan_read ON vat.access_plan FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_treatment_read ON vat.treatment FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    USING (patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_treatment_finding_read ON vat.treatment_finding FOR SELECT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist
    USING (EXISTS (SELECT 1 FROM vat.treatment t       -- under the policies of vat.treatment
                   WHERE t.treatment_id = treatment_finding.treatment_id AND t.treatment_date = treatment_finding.treatment_date));
CREATE POLICY p_patient_him_read ON vat.patient FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_patient_mrn_him_read ON vat.patient_mrn FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_patient_home_clinic_him_read ON vat.patient_home_clinic FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_patient_visit_him_read ON vat.patient_visit FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_access_him_read ON vat.access FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_access_use_him_read ON vat.access_use FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_referral_him_read ON vat.referral FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_access_procedure_him_read ON vat.access_procedure FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_flow_result_him_read ON vat.flow_result FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_infection_event_him_read ON vat.infection_event FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_infection_event_organism_him_read ON vat.infection_event_organism FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_access_plan_him_read ON vat.access_plan FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_treatment_him_read ON vat.treatment FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_patient_legal_hold_him_read ON vat.patient_legal_hold FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_chart_merge_him_read ON vat.chart_merge FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_removal_list_patient_him_read ON vat.removal_list_patient FOR SELECT TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user)));

-- 11.3 Nurses and regional managers: entries and changes ------------------------------------------
CREATE POLICY p_access_add ON vat.access FOR INSERT TO vat_access_nurse, vat_region_manager
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_access_change ON vat.access FOR UPDATE TO vat_access_nurse, vat_region_manager
    USING (patient_id IN (SELECT vat.writable_patient_id(current_user)))
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_access_use_add ON vat.access_use FOR INSERT TO vat_access_nurse, vat_region_manager
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_access_use_change ON vat.access_use FOR UPDATE TO vat_access_nurse, vat_region_manager
    USING (patient_id IN (SELECT vat.writable_patient_id(current_user)))
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_referral_add ON vat.referral FOR INSERT TO vat_access_nurse, vat_region_manager
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_referral_change ON vat.referral FOR UPDATE TO vat_access_nurse, vat_region_manager
    USING (patient_id IN (SELECT vat.writable_patient_id(current_user)))
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_access_procedure_add ON vat.access_procedure FOR INSERT TO vat_access_nurse, vat_region_manager
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_access_procedure_change ON vat.access_procedure FOR UPDATE TO vat_access_nurse, vat_region_manager
    USING (patient_id IN (SELECT vat.writable_patient_id(current_user)))
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_flow_result_add ON vat.flow_result FOR INSERT TO vat_access_nurse, vat_region_manager
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_flow_result_change ON vat.flow_result FOR UPDATE TO vat_access_nurse, vat_region_manager
    USING (patient_id IN (SELECT vat.writable_patient_id(current_user)))
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_infection_event_add ON vat.infection_event FOR INSERT TO vat_access_nurse, vat_region_manager
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_infection_event_change ON vat.infection_event FOR UPDATE TO vat_access_nurse, vat_region_manager
    USING (patient_id IN (SELECT vat.writable_patient_id(current_user)))
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_infection_event_organism_add ON vat.infection_event_organism FOR INSERT TO vat_access_nurse, vat_region_manager
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_infection_event_organism_change ON vat.infection_event_organism FOR UPDATE TO vat_access_nurse, vat_region_manager
    USING (patient_id IN (SELECT vat.writable_patient_id(current_user)))
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_access_plan_add ON vat.access_plan FOR INSERT TO vat_access_nurse, vat_region_manager
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));
CREATE POLICY p_access_plan_change ON vat.access_plan FOR UPDATE TO vat_access_nurse, vat_region_manager
    USING (patient_id IN (SELECT vat.writable_patient_id(current_user)))
    WITH CHECK (patient_id IN (SELECT vat.writable_patient_id(current_user)));

-- 11.4 Access center coordinators: procedures done at, and referrals to, their own center ---------
CREATE POLICY p_access_procedure_center_add ON vat.access_procedure FOR INSERT TO vat_center_coord
    WITH CHECK (facility_id = (SELECT vat.user_center_id(current_user))
      AND patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_access_procedure_center_change ON vat.access_procedure FOR UPDATE TO vat_center_coord
    USING (facility_id = (SELECT vat.user_center_id(current_user))
      AND patient_id IN (SELECT vat.readable_patient_id(current_user)))
    WITH CHECK (facility_id = (SELECT vat.user_center_id(current_user))
      AND patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_referral_center_change ON vat.referral FOR UPDATE TO vat_center_coord
    USING (center_facility_id = (SELECT vat.user_center_id(current_user))
      AND patient_id IN (SELECT vat.readable_patient_id(current_user)))
    WITH CHECK (center_facility_id = (SELECT vat.user_center_id(current_user))
      AND patient_id IN (SELECT vat.readable_patient_id(current_user)));

-- 11.5 HIM: voids, legal holds and removal lists --------------------------------------------------
CREATE POLICY p_access_him_change ON vat.access FOR UPDATE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))) WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_access_use_him_change ON vat.access_use FOR UPDATE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))) WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_referral_him_change ON vat.referral FOR UPDATE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))) WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_access_procedure_him_change ON vat.access_procedure FOR UPDATE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))) WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_flow_result_him_change ON vat.flow_result FOR UPDATE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))) WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_infection_event_him_change ON vat.infection_event FOR UPDATE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))) WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_infection_event_organism_him_change ON vat.infection_event_organism FOR UPDATE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))) WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_access_plan_him_change ON vat.access_plan FOR UPDATE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))) WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_patient_legal_hold_him_change ON vat.patient_legal_hold FOR UPDATE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))) WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_patient_legal_hold_him_add ON vat.patient_legal_hold FOR INSERT TO vat_him_specialist
    WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_removal_list_patient_him_add ON vat.removal_list_patient FOR INSERT TO vat_him_specialist
    WITH CHECK ((SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_removal_list_patient_him_delete ON vat.removal_list_patient FOR DELETE TO vat_him_specialist
    USING ((SELECT vat.is_signed_in(current_user))
      AND EXISTS (SELECT 1 FROM vat.removal_list l WHERE l.removal_list_id = removal_list_patient.removal_list_id AND l.approved_at IS NULL));

-- 11.6 Audit --------------------------------------------------------------------------------------
CREATE POLICY p_view_log_add ON vat_audit.view_log FOR INSERT TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord
    WITH CHECK (app_user_id = (SELECT vat.app_user_id()) AND patient_id IN (SELECT vat.readable_patient_id(current_user)));
CREATE POLICY p_view_log_him_add ON vat_audit.view_log FOR INSERT TO vat_him_specialist
    WITH CHECK (app_user_id = (SELECT vat.app_user_id()) AND (SELECT vat.is_signed_in(current_user)));
CREATE POLICY p_view_log_auditor ON vat_audit.view_log FOR SELECT TO vat_auditor USING (true);
CREATE POLICY p_change_log_auditor ON vat_audit.change_log FOR SELECT TO vat_auditor USING (true);

-- ================================================================================================
-- 12. Views
-- ================================================================================================

-- 12.1 Screens and lists --------------------------------------------------------------------------
-- Views for the screens run with the rights and the row rules of the user (security_invoker).

CREATE VIEW vat.v_patient_now WITH (security_invoker = true) AS
SELECT p.patient_id, m.mrn, p.last_name, p.first_name, p.middle_initial, p.birth_date,
       p.patient_status_code, p.modality_code,
       h.facility_id AS home_facility_id, f.facility_no AS home_facility_no, f.facility_name AS home_facility_name,
       f.region_code AS home_region_code, d.today
FROM vat.patient p
JOIN vat.patient_mrn m ON m.patient_id = p.patient_id AND m.is_current
JOIN vat.patient_home_clinic h ON h.patient_id = p.patient_id
JOIN vat.facility f ON f.facility_id = h.facility_id
CROSS JOIN LATERAL (SELECT (now() AT TIME ZONE f.time_zone)::date AS today) d
WHERE p.surviving_patient_id IS NULL
  AND h.from_date <= d.today AND (h.to_date IS NULL OR h.to_date >= d.today);
COMMENT ON VIEW vat.v_patient_now IS 'Patients with current MRN, present home clinic and today''s date there. Merged charts are left out.';

-- Catheters of a patient in the order they were placed. A catheter belongs to the run of the one
-- before it when it went in within 7 days of the last one coming out, or was exchanged over a wire (OI-1).
CREATE VIEW vat.v_catheter_run WITH (security_invoker = true) AS
WITH catheter AS (
  SELECT a.access_id, a.patient_id, a.placed_date, a.placed_date_precision_code,
         CASE WHEN a.access_status_code = 'ENDED' THEN a.ended_date ELSE DATE '9999-12-31' END AS out_date,
         coalesce(r.end_reason_code = 'EXCHANGED', false) AS was_exchange
  FROM vat.access a
  JOIN vat.access_type t ON t.access_type_code = a.access_type_code AND t.is_catheter
  LEFT JOIN vat.access r ON r.access_id = a.replaced_access_id AND r.voided_at IS NULL
  WHERE a.voided_at IS NULL
), gap AS (
  SELECT c.*, max(c.out_date) OVER (PARTITION BY c.patient_id ORDER BY c.placed_date NULLS FIRST, c.out_date NULLS FIRST, c.access_id
                                    ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS last_out_date
  FROM catheter c
), run AS (
  SELECT g.*, count(*) FILTER (WHERE NOT g.was_exchange AND (g.placed_date - g.last_out_date <= 7) IS NOT TRUE)
                OVER (PARTITION BY g.patient_id ORDER BY g.placed_date NULLS FIRST, g.out_date NULLS FIRST, g.access_id) AS run_no
  FROM gap g
)
SELECT r.access_id, r.patient_id, r.run_no,
       first_value(r.access_id)                  OVER w AS first_access_id,
       first_value(r.placed_date)                OVER w AS run_start_date,
       first_value(r.placed_date_precision_code) OVER w AS run_start_precision_code
FROM run r
WINDOW w AS (PARTITION BY r.patient_id, r.run_no ORDER BY r.placed_date NULLS FIRST, r.out_date NULLS FIRST, r.access_id);
COMMENT ON VIEW vat.v_catheter_run IS 'The run each catheter belongs to and the day the run began. Catheter days on a date = date - run_start_date. Empty start: the first catheter''s date is unknown.';

CREATE VIEW vat.v_flow_status WITH (security_invoker = true) AS
SELECT r.flow_result_id, r.patient_id, r.access_id, r.measured_date, r.measurement_method_code, r.flow_ml_min,
       r.previous_flow_ml_min, r.previous_measured_date,
       l.low_limit_ml_min, l.drop_percent, l.drop_ceiling_ml_min,
       coalesce(r.flow_ml_min < l.low_limit_ml_min, false) AS is_under_limit,
       coalesce(r.flow_ml_min * 100 < r.previous_flow_ml_min * (100 - l.drop_percent)
                AND r.flow_ml_min < l.drop_ceiling_ml_min, false) AS is_dropped,
       coalesce(r.flow_ml_min < l.low_limit_ml_min, false)
         OR coalesce(r.flow_ml_min * 100 < r.previous_flow_ml_min * (100 - l.drop_percent)
                     AND r.flow_ml_min < l.drop_ceiling_ml_min, false) AS is_low
FROM (SELECT f.*, lag(f.flow_ml_min)   OVER w AS previous_flow_ml_min,
                  lag(f.measured_date) OVER w AS previous_measured_date
      FROM vat.flow_result f
      WHERE f.voided_at IS NULL AND f.flow_ml_min IS NOT NULL
      WINDOW w AS (PARTITION BY f.access_id ORDER BY f.measured_date, f.flow_result_id)) r
JOIN vat.access a ON a.access_id = r.access_id
LEFT JOIN LATERAL (SELECT x.low_limit_ml_min, x.drop_percent, x.drop_ceiling_ml_min
                   FROM vat.flow_limit x
                   WHERE x.access_type_code = a.access_type_code AND x.effective_date <= r.measured_date
                   ORDER BY x.effective_date DESC LIMIT 1) l ON true;
COMMENT ON VIEW vat.v_flow_status IS 'Every flow result with the previous one, the limits that applied on its date, and whether it is low (BR-07).';

CREATE VIEW vat.v_clinic_roster WITH (security_invoker = true) AS
SELECT n.home_facility_id AS facility_id, n.home_region_code AS region_code, n.patient_id, n.mrn, n.last_name, n.first_name, n.middle_initial,
       n.birth_date, n.modality_code,
       u.access_use_id, u.from_date AS in_use_from_date, u.from_date_precision_code AS in_use_from_precision_code,
       a.access_id, a.access_type_code, a.access_site_code, a.side_code, t.is_catheter,
       n.today - c.run_start_date AS catheter_days, c.run_start_date, c.run_start_precision_code,
       l.measured_date AS last_flow_date, l.flow_ml_min AS last_flow_ml_min
FROM vat.v_patient_now n
LEFT JOIN vat.access_use u ON u.patient_id = n.patient_id AND u.to_date IS NULL AND u.voided_at IS NULL
LEFT JOIN vat.access a ON a.access_id = u.access_id
LEFT JOIN vat.access_type t ON t.access_type_code = a.access_type_code
LEFT JOIN vat.v_catheter_run c ON c.access_id = a.access_id
LEFT JOIN LATERAL (SELECT f.measured_date, f.flow_ml_min
                   FROM vat.flow_result f
                   WHERE f.access_id = a.access_id AND f.voided_at IS NULL AND f.flow_ml_min IS NOT NULL
                   ORDER BY f.measured_date DESC, f.flow_result_id DESC LIMIT 1) l ON true
WHERE n.patient_status_code = 'A';
COMMENT ON VIEW vat.v_clinic_roster IS 'S1. Every active patient of a clinic with the access in use, catheter days and latest flow. Filter by facility_id.';

CREATE VIEW vat.v_catheter_list WITH (security_invoker = true) AS
SELECT n.home_facility_id AS facility_id, n.home_region_code AS region_code, n.home_facility_no, n.patient_id, n.mrn, n.last_name, n.first_name,
       a.access_id, a.access_type_code, a.access_site_code, a.side_code,
       n.today - c.run_start_date AS catheter_days, c.run_start_date, c.run_start_precision_code,
       CASE WHEN n.today - c.run_start_date >= 90 THEN 90
            WHEN n.today - c.run_start_date >= 60 THEN 60 END AS day_mark
FROM vat.v_patient_now n
JOIN vat.access_use u ON u.patient_id = n.patient_id AND u.to_date IS NULL AND u.voided_at IS NULL
JOIN vat.access a ON a.access_id = u.access_id
JOIN vat.v_catheter_run c ON c.access_id = a.access_id
WHERE n.patient_status_code = 'A';
COMMENT ON VIEW vat.v_catheter_list IS 'S3. Catheters in use. Filter by facility_id or region_code, order by catheter_days DESC NULLS FIRST. day_mark is 60 or 90; 90 is long-term.';

CREATE VIEW vat.v_flow_list WITH (security_invoker = true) AS
SELECT n.home_facility_id AS facility_id, n.home_region_code AS region_code, n.home_facility_no, n.patient_id, n.mrn, n.last_name, n.first_name,
       a.access_id, a.access_type_code, a.access_site_code, a.side_code,
       s.flow_result_id AS last_flow_result_id, s.measured_date AS last_flow_date, s.flow_ml_min AS last_flow_ml_min,
       s.previous_flow_ml_min, s.low_limit_ml_min,
       coalesce(s.is_under_limit, false) AS is_under_limit, coalesce(s.is_dropped, false) AS is_dropped,
       (s.measured_date >= n.today - 35) IS NOT TRUE AS is_overdue
FROM vat.v_patient_now n
JOIN vat.access_use u ON u.patient_id = n.patient_id AND u.to_date IS NULL AND u.voided_at IS NULL
JOIN vat.access a ON a.access_id = u.access_id
JOIN vat.access_type t ON t.access_type_code = a.access_type_code AND NOT t.is_catheter
LEFT JOIN LATERAL (SELECT v.* FROM vat.v_flow_status v
                   WHERE v.access_id = a.access_id
                   ORDER BY v.measured_date DESC, v.flow_result_id DESC LIMIT 1) s ON true
WHERE n.patient_status_code = 'A'
  AND (s.is_low OR (s.measured_date >= n.today - 35) IS NOT TRUE);
COMMENT ON VIEW vat.v_flow_list IS 'S4. Fistulas and grafts in use whose last flow is low, or that have none in the past 35 days. Filter by facility_id or region_code.';

CREATE VIEW vat.v_infection_log WITH (security_invoker = true) AS
SELECT e.facility_id, e.event_date, e.infection_event_id, e.patient_id, m.mrn, p.last_name, p.first_name,
       a.access_id, a.access_type_code, a.access_site_code, a.side_code,
       e.infection_kind_code, e.culture_result_code, o.organism_codes, e.was_hospitalized,
       e.is_new_event, e.earlier_infection_event_id, e.note, e.row_version
FROM vat.infection_event e
JOIN vat.patient p ON p.patient_id = e.patient_id
JOIN vat.patient_mrn m ON m.patient_id = e.patient_id AND m.is_current
JOIN vat.access a ON a.access_id = e.access_id
LEFT JOIN LATERAL (SELECT string_agg(x.organism_code, ', ' ORDER BY x.organism_code) AS organism_codes
                   FROM vat.infection_event_organism x
                   WHERE x.infection_event_id = e.infection_event_id AND x.voided_at IS NULL) o ON true
WHERE e.voided_at IS NULL;
COMMENT ON VIEW vat.v_infection_log IS 'S5. Infection events with organisms. Filter by facility_id and a range of event_date.';

CREATE VIEW vat.v_open_referral WITH (security_invoker = true) AS
SELECT r.referral_id, r.clinic_facility_id, r.center_facility_id, r.outside_provider_id, r.made_date,
       r.referral_reason_code, r.referral_urgency_code, r.referral_status_code, r.appointment_date,
       r.patient_id, m.mrn, p.last_name, p.first_name, r.row_version
FROM vat.referral r
JOIN vat.patient p ON p.patient_id = r.patient_id
JOIN vat.patient_mrn m ON m.patient_id = r.patient_id AND m.is_current
WHERE r.closed_date IS NULL AND r.voided_at IS NULL;
COMMENT ON VIEW vat.v_open_referral IS 'S7. Referrals not closed or cancelled. Filter by clinic_facility_id or center_facility_id, order by made_date.';

CREATE VIEW vat.v_treatment_mismatch WITH (security_invoker = true) AS
SELECT t.facility_id, t.treatment_date, t.treatment_id, t.patient_id, m.mrn, p.last_name, p.first_name,
       t.started_at, t.feed_access_code, t.side_code,
       u.access_id AS in_use_access_id, ua.access_type_code AS in_use_access_type_code, ua.side_code AS in_use_side_code,
       t.access_id AS given_through_access_id, ga.access_status_code AS given_through_status_code
FROM vat.treatment t
JOIN vat.patient p ON p.patient_id = t.patient_id
JOIN vat.patient_mrn m ON m.patient_id = t.patient_id AND m.is_current
LEFT JOIN vat.access_use u ON u.patient_id = t.patient_id AND u.voided_at IS NULL
                          AND daterange(u.from_date, u.to_date, '[]') @> t.treatment_date
LEFT JOIN vat.access ua ON ua.access_id = u.access_id
LEFT JOIN vat.access ga ON ga.access_id = t.access_id
WHERE NOT t.matches_access_in_use AND t.treatment_status_code <> 'X';
COMMENT ON VIEW vat.v_treatment_mismatch IS 'S8. Treatments whose type and side are not those of the access in use that day. given_through_* shows another access it was tied to, such as a fistula being tried. Filter by facility_id and treatment_date.';

-- 12.2 Reporting ----------------------------------------------------------------------------------
-- Reporting views run with the rights of vat_owner, because analysts have none on the tables.
-- They leave out names, MRNs, dates of birth, free text and voided entries.

-- The screens' views check the caller, even inside another view. These two functions hand their rules to
-- the reporting views, so that catheter days and low flows are defined in one place only.
CREATE FUNCTION vat_report.catheter_run()
RETURNS TABLE (access_id bigint, first_access_id bigint, run_start_date date)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp ROWS 50000
AS $$ SELECT r.access_id, r.first_access_id, r.run_start_date FROM vat.v_catheter_run r $$;
COMMENT ON FUNCTION vat_report.catheter_run() IS 'vat.v_catheter_run for the reporting views.';

CREATE FUNCTION vat_report.flow_status()
RETURNS TABLE (flow_result_id bigint, previous_flow_ml_min integer, previous_measured_date date, low_limit_ml_min integer,
               is_under_limit boolean, is_dropped boolean, is_low boolean)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, vat, pg_temp ROWS 800000
AS $$
  SELECT s.flow_result_id, s.previous_flow_ml_min, s.previous_measured_date, s.low_limit_ml_min,
         s.is_under_limit, s.is_dropped, s.is_low
  FROM vat.v_flow_status s
$$;
COMMENT ON FUNCTION vat_report.flow_status() IS 'vat.v_flow_status for the reporting views.';

CREATE VIEW vat_report.patient AS
SELECT p.patient_id, p.sex_code,
       least(extract(year FROM age((now() AT TIME ZONE 'America/Los_Angeles')::date, p.birth_date))::int, 90) AS age_years,
       p.patient_status_code, p.status_date, p.modality_code, p.first_dialysis_date,
       h.facility_id AS home_facility_id, f.facility_no AS home_facility_no, f.facility_name AS home_facility_name,
       f.region_code AS home_region_code, h.from_date AS home_from_date
FROM vat.patient p
LEFT JOIN vat.patient_home_clinic h ON h.patient_id = p.patient_id
      AND daterange(h.from_date, h.to_date, '[]') @> (now() AT TIME ZONE 'America/Los_Angeles')::date
LEFT JOIN vat.facility f ON f.facility_id = h.facility_id
WHERE p.surviving_patient_id IS NULL;
COMMENT ON VIEW vat_report.patient IS 'Patients with present home clinic. age_years is age today; 90 means 90 or older.';

CREATE VIEW vat_report.home_clinic_period AS
SELECT h.patient_id, h.facility_id, f.facility_no, f.facility_name, f.region_code, h.from_date, h.to_date
FROM vat.patient_home_clinic h
JOIN vat.facility f ON f.facility_id = h.facility_id
JOIN vat.patient p ON p.patient_id = h.patient_id AND p.surviving_patient_id IS NULL;
COMMENT ON VIEW vat_report.home_clinic_period IS 'Home clinics over time. Join on patient_id and the date to assign an event or a day to a clinic.';

CREATE VIEW vat_report.access_use_period AS
SELECT u.access_use_id, u.patient_id, u.access_id, a.access_type_code, a.access_site_code, a.side_code, t.is_catheter,
       a.placed_date, a.placed_date_precision_code, a.access_status_code, a.end_reason_code,
       u.from_date, u.from_date_precision_code, u.to_date, d.through_date,
       d.through_date - u.from_date + 1 AS days_in_use,
       c.first_access_id AS run_first_access_id, c.run_start_date,
       u.from_date    - c.run_start_date AS catheter_days_at_start,
       d.through_date - c.run_start_date AS catheter_days_at_end,
       d.through_date - c.run_start_date >= 90 AS is_long_term_catheter
FROM vat.access_use u
JOIN vat.access a ON a.access_id = u.access_id
JOIN vat.access_type t ON t.access_type_code = a.access_type_code
LEFT JOIN vat_report.catheter_run() c ON c.access_id = u.access_id
CROSS JOIN LATERAL (SELECT coalesce(u.to_date, (now() AT TIME ZONE 'America/Los_Angeles')::date) AS through_date) d
WHERE u.voided_at IS NULL;
COMMENT ON VIEW vat_report.access_use_period IS 'Periods of access in use with catheter days. through_date is the last day, or today while it runs. Catheter days on any date X in the period = X - run_start_date.';

CREATE VIEW vat_report.access_procedure AS
SELECT x.access_procedure_id, x.patient_id, x.access_id, a.access_type_code, a.access_site_code, a.side_code,
       x.procedure_type_code, x.procedure_date, x.procedure_result_code, x.referral_id,
       x.facility_id AS center_facility_id, f.facility_no AS center_facility_no, f.facility_name AS center_facility_name,
       x.outside_provider_id, o.provider_name AS outside_provider_name
FROM vat.access_procedure x
LEFT JOIN vat.access a ON a.access_id = x.access_id
LEFT JOIN vat.facility f ON f.facility_id = x.facility_id
LEFT JOIN vat.outside_provider o ON o.outside_provider_id = x.outside_provider_id
WHERE x.voided_at IS NULL;
COMMENT ON VIEW vat_report.access_procedure IS 'Procedures with the access and where they were done.';

CREATE VIEW vat_report.flow_result AS
SELECT r.flow_result_id, r.patient_id, r.access_id, a.access_type_code, a.access_site_code, a.side_code,
       r.measured_date, r.measurement_method_code, r.flow_ml_min, r.venous_pressure_ratio,
       s.previous_flow_ml_min, s.previous_measured_date, s.low_limit_ml_min, s.is_under_limit, s.is_dropped, s.is_low
FROM vat.flow_result r
JOIN vat.access a ON a.access_id = r.access_id
LEFT JOIN vat_report.flow_status() s ON s.flow_result_id = r.flow_result_id
WHERE r.voided_at IS NULL;
COMMENT ON VIEW vat_report.flow_result IS 'Flow and pressure results. The low flags use the limits that applied on the date; they are empty for pressure ratios.';

CREATE VIEW vat_report.infection_event AS
SELECT e.infection_event_id, e.patient_id, e.access_id, a.access_type_code, a.access_site_code, a.side_code,
       e.facility_id, f.facility_no, f.facility_name, f.region_code,
       e.event_date, e.infection_kind_code, e.culture_result_code, o.organism_count, o.organism_codes,
       e.was_hospitalized, e.is_new_event, e.earlier_infection_event_id
FROM vat.infection_event e
JOIN vat.access a ON a.access_id = e.access_id
JOIN vat.facility f ON f.facility_id = e.facility_id
CROSS JOIN LATERAL (SELECT count(*)::int AS organism_count, string_agg(x.organism_code, ', ' ORDER BY x.organism_code) AS organism_codes
                    FROM vat.infection_event_organism x
                    WHERE x.infection_event_id = e.infection_event_id AND x.voided_at IS NULL) o
WHERE e.voided_at IS NULL;
COMMENT ON VIEW vat_report.infection_event IS 'Infection events, one row each. Count new events with is_new_event.';

CREATE VIEW vat_report.infection_organism AS
SELECT x.infection_event_id, x.patient_id, x.organism_code, o.description AS organism
FROM vat.infection_event_organism x
JOIN vat.infection_event e ON e.infection_event_id = x.infection_event_id AND e.voided_at IS NULL
JOIN vat.organism o ON o.organism_code = x.organism_code
WHERE x.voided_at IS NULL;
COMMENT ON VIEW vat_report.infection_organism IS 'One row for each organism of an infection event.';

-- ================================================================================================
-- 13. Rights
-- ================================================================================================
-- Nothing is granted to PUBLIC. Columns the database fills itself (standard columns, load_id) are in no grant.
GRANT USAGE ON SCHEMA vat TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist, vat_app_admin, vat_quality_analyst, vat_feed, vat_auditor;
GRANT USAGE ON SCHEMA vat_stage TO vat_feed, vat_app_admin;
GRANT USAGE ON SCHEMA vat_audit TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist, vat_auditor;
GRANT USAGE ON SCHEMA vat_report TO vat_quality_analyst;

-- 13.1 Code lists and reference data (C0): every role ---------------------------------------------
GRANT SELECT ON
    vat.region, vat.facility_type, vat.outside_provider_type, vat.user_role, vat.sex, vat.patient_status,
    vat.modality, vat.side, vat.date_precision, vat.feed_access, vat.treatment_status, vat.access_type,
    vat.access_site, vat.access_type_site, vat.access_status, vat.end_reason, vat.procedure_type,
    vat.procedure_result, vat.infection_kind, vat.culture_result, vat.organism, vat.measurement_method,
    vat.referral_reason, vat.referral_urgency, vat.referral_status, vat.check_finding, vat.facility,
    vat.outside_provider, vat.flow_limit
  TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist, vat_app_admin, vat_quality_analyst, vat_feed, vat_auditor;

-- 13.2 Patient data: reading ----------------------------------------------------------------------
GRANT SELECT ON
    vat.patient, vat.patient_mrn, vat.patient_home_clinic, vat.patient_visit, vat.access, vat.access_use,
    vat.referral, vat.access_procedure, vat.flow_result, vat.infection_event, vat.infection_event_organism,
    vat.access_plan, vat.treatment, vat.treatment_finding
  TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist;
GRANT SELECT ON
    vat.v_patient_now, vat.v_catheter_run, vat.v_flow_status, vat.v_clinic_roster, vat.v_catheter_list,
    vat.v_flow_list, vat.v_infection_log, vat.v_open_referral, vat.v_treatment_mismatch
  TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist;
GRANT SELECT (app_user_id, first_name, last_name) ON vat.app_user TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist;      -- "entered by"

-- 13.3 Nurses and regional managers ---------------------------------------------------------------
GRANT INSERT (
      patient_id, access_type_code, access_site_code, side_code, placed_date, placed_date_precision_code,
      facility_id, outside_provider_id, first_used_date, first_used_date_precision_code, access_status_code,
      ended_date, ended_date_precision_code, end_reason_code, replaced_access_id, note)
  ON vat.access TO vat_access_nurse, vat_region_manager;
GRANT UPDATE (
      access_type_code, access_site_code, side_code, placed_date, placed_date_precision_code, facility_id,
      outside_provider_id, first_used_date, first_used_date_precision_code, access_status_code, ended_date,
      ended_date_precision_code, end_reason_code, replaced_access_id, note)
  ON vat.access TO vat_access_nurse, vat_region_manager;
GRANT INSERT (
      patient_id, access_id, from_date, from_date_precision_code, to_date)
  ON vat.access_use TO vat_access_nurse, vat_region_manager;
GRANT UPDATE (
      access_id, from_date, from_date_precision_code, to_date)
  ON vat.access_use TO vat_access_nurse, vat_region_manager;
GRANT INSERT (
      patient_id, clinic_facility_id, made_date, referral_reason_code, referral_urgency_code,
      center_facility_id, outside_provider_id, referral_status_code, appointment_date, closed_date, outcome)
  ON vat.referral TO vat_access_nurse, vat_region_manager;
GRANT UPDATE (
      made_date, referral_reason_code, referral_urgency_code, center_facility_id, outside_provider_id,
      referral_status_code, appointment_date, closed_date, outcome)
  ON vat.referral TO vat_access_nurse, vat_region_manager;
GRANT INSERT (
      patient_id, access_id, procedure_type_code, procedure_date, facility_id, outside_provider_id, referral_id,
      procedure_result_code, note)
  ON vat.access_procedure TO vat_access_nurse, vat_region_manager;
GRANT UPDATE (
      access_id, procedure_type_code, procedure_date, facility_id, outside_provider_id, referral_id,
      procedure_result_code, note)
  ON vat.access_procedure TO vat_access_nurse, vat_region_manager;
GRANT INSERT (
      patient_id, access_id, measured_date, measurement_method_code, flow_ml_min, venous_pressure_ratio)
  ON vat.flow_result TO vat_access_nurse, vat_region_manager;
GRANT UPDATE (
      access_id, measured_date, measurement_method_code, flow_ml_min, venous_pressure_ratio)
  ON vat.flow_result TO vat_access_nurse, vat_region_manager;
GRANT INSERT (
      patient_id, access_id, facility_id, event_date, infection_kind_code, culture_result_code,
      was_hospitalized, is_new_event, earlier_infection_event_id, note)
  ON vat.infection_event TO vat_access_nurse, vat_region_manager;
GRANT UPDATE (
      access_id, facility_id, event_date, infection_kind_code, culture_result_code, was_hospitalized,
      is_new_event, earlier_infection_event_id, note)
  ON vat.infection_event TO vat_access_nurse, vat_region_manager;
GRANT INSERT (
      infection_event_id, patient_id, organism_code)
  ON vat.infection_event_organism TO vat_access_nurse, vat_region_manager;
GRANT UPDATE (organism_code, void_reason) ON vat.infection_event_organism TO vat_access_nurse, vat_region_manager;
GRANT INSERT (
      patient_id, access_type_code, next_step, target_date, last_discussed_date, patient_declines)
  ON vat.access_plan TO vat_access_nurse, vat_region_manager;
GRANT UPDATE (
      access_type_code, next_step, target_date, last_discussed_date, patient_declines)
  ON vat.access_plan TO vat_access_nurse, vat_region_manager;

-- 13.4 Access center coordinators -----------------------------------------------------------------
GRANT INSERT (
      patient_id, access_id, procedure_type_code, procedure_date, facility_id, outside_provider_id, referral_id,
      procedure_result_code, note)
  ON vat.access_procedure TO vat_center_coord;
GRANT UPDATE (
      access_id, procedure_type_code, procedure_date, facility_id, outside_provider_id, referral_id,
      procedure_result_code, note)
  ON vat.access_procedure TO vat_center_coord;
GRANT UPDATE (referral_status_code, appointment_date, outcome) ON vat.referral TO vat_center_coord;

-- 13.5 HIM correction specialists -----------------------------------------------------------------
GRANT UPDATE (void_reason) ON vat.access TO vat_him_specialist;
GRANT UPDATE (void_reason) ON vat.access_use TO vat_him_specialist;
GRANT UPDATE (void_reason) ON vat.referral TO vat_him_specialist;
GRANT UPDATE (void_reason) ON vat.access_procedure TO vat_him_specialist;
GRANT UPDATE (void_reason) ON vat.flow_result TO vat_him_specialist;
GRANT UPDATE (void_reason) ON vat.infection_event TO vat_him_specialist;
GRANT UPDATE (void_reason) ON vat.infection_event_organism TO vat_him_specialist;
GRANT UPDATE (void_reason) ON vat.access_plan TO vat_him_specialist;
GRANT SELECT ON vat.patient_legal_hold, vat.chart_merge, vat.removal_list, vat.removal_list_patient TO vat_him_specialist;
GRANT INSERT (patient_id, hold_reason, placed_date, released_date) ON vat.patient_legal_hold TO vat_him_specialist;
GRANT UPDATE (hold_reason, released_date) ON vat.patient_legal_hold TO vat_him_specialist;
GRANT INSERT (list_name) ON vat.removal_list TO vat_him_specialist;
GRANT UPDATE (list_name, approved_by) ON vat.removal_list TO vat_him_specialist;
GRANT INSERT (removal_list_id, patient_id) ON vat.removal_list_patient TO vat_him_specialist;
GRANT DELETE ON vat.removal_list_patient TO vat_him_specialist;      -- only before the list is approved, see the policy

-- 13.6 Application administrators -----------------------------------------------------------------
GRANT SELECT ON vat.app_user, vat.app_user_clinic, vat.app_user_region, vat_stage.load TO vat_app_admin;
GRANT INSERT (
      network_login, first_name, last_name, email, user_role_code, facility_id, is_active)
  ON vat.app_user TO vat_app_admin;
GRANT UPDATE (
      network_login, first_name, last_name, email, user_role_code, facility_id, is_active)
  ON vat.app_user TO vat_app_admin;
GRANT INSERT (app_user_id, facility_id, from_date, to_date) ON vat.app_user_clinic TO vat_app_admin;
GRANT UPDATE (facility_id, from_date, to_date) ON vat.app_user_clinic TO vat_app_admin;
GRANT INSERT (app_user_id, region_code, from_date, to_date) ON vat.app_user_region TO vat_app_admin;
GRANT UPDATE (region_code, from_date, to_date) ON vat.app_user_region TO vat_app_admin;
GRANT INSERT (
      provider_name, outside_provider_type_code, city, state, is_active)
  ON vat.outside_provider TO vat_app_admin;
GRANT UPDATE (
      provider_name, outside_provider_type_code, city, state, is_active)
  ON vat.outside_provider TO vat_app_admin;
GRANT INSERT (
      access_type_code, effective_date, low_limit_ml_min, drop_percent, drop_ceiling_ml_min)
  ON vat.flow_limit TO vat_app_admin;
GRANT UPDATE (
      access_type_code, effective_date, low_limit_ml_min, drop_percent, drop_ceiling_ml_min)
  ON vat.flow_limit TO vat_app_admin;
-- Every list: wording, order, active or not. New codes only where nothing in the database depends on the list.
GRANT UPDATE (description, sort_order, is_active) ON vat.region TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.facility_type TO vat_app_admin;
GRANT INSERT (
      outside_provider_type_code, description, sort_order, is_active)
  ON vat.outside_provider_type TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.outside_provider_type TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.user_role TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.sex TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.patient_status TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.modality TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.side TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.date_precision TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.feed_access TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.treatment_status TO vat_app_admin;
GRANT INSERT (
      access_type_code, description, sort_order, is_active, is_catheter, feed_access_code)
  ON vat.access_type TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.access_type TO vat_app_admin;
GRANT INSERT (access_site_code, description, sort_order, is_active) ON vat.access_site TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.access_site TO vat_app_admin;
GRANT INSERT (access_type_code, access_site_code, is_active) ON vat.access_type_site TO vat_app_admin;
GRANT UPDATE (is_active) ON vat.access_type_site TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.access_status TO vat_app_admin;
GRANT INSERT (end_reason_code, description, sort_order, is_active) ON vat.end_reason TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.end_reason TO vat_app_admin;
GRANT INSERT (
      procedure_type_code, description, sort_order, is_active, access_required)
  ON vat.procedure_type TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.procedure_type TO vat_app_admin;
GRANT INSERT (procedure_result_code, description, sort_order, is_active) ON vat.procedure_result TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.procedure_result TO vat_app_admin;
GRANT INSERT (infection_kind_code, description, sort_order, is_active) ON vat.infection_kind TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.infection_kind TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.culture_result TO vat_app_admin;
GRANT INSERT (organism_code, description, sort_order, is_active) ON vat.organism TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.organism TO vat_app_admin;
GRANT INSERT (
      measurement_method_code, description, sort_order, is_active, result_kind)
  ON vat.measurement_method TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.measurement_method TO vat_app_admin;
GRANT INSERT (referral_reason_code, description, sort_order, is_active) ON vat.referral_reason TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.referral_reason TO vat_app_admin;
GRANT INSERT (referral_urgency_code, description, sort_order, is_active) ON vat.referral_urgency TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.referral_urgency TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.referral_status TO vat_app_admin;
GRANT INSERT (check_finding_code, description, sort_order, is_active) ON vat.check_finding TO vat_app_admin;
GRANT UPDATE (description, sort_order, is_active) ON vat.check_finding TO vat_app_admin;

-- 13.7 Loading job --------------------------------------------------------------------------------
GRANT SELECT, INSERT, UPDATE ON
    vat.patient, vat.patient_mrn, vat.patient_home_clinic, vat.patient_visit, vat.treatment, vat_stage.load,
    vat_stage.load_reject
  TO vat_feed;
GRANT SELECT, INSERT, DELETE ON vat.treatment_finding TO vat_feed;      -- a corrected treatment brings its findings again
GRANT SELECT, INSERT ON vat.chart_merge TO vat_feed;
GRANT SELECT, INSERT, DELETE ON
    vat_stage.patcen, vat_stage.txfeed, vat_stage.access_log, vat_stage.access_log_removed,
    vat_stage.access_log_infection
  TO vat_feed;
GRANT DELETE ON vat_stage.load_reject TO vat_feed;

-- For the old spreadsheets only. Take the INSERT rights back when the last clinic has been brought over:
--   REVOKE INSERT ON vat.access, vat.access_use, vat.referral, vat.access_procedure,
--     vat.flow_result, vat.infection_event, vat.infection_event_organism, vat.access_plan FROM vat_feed;
GRANT SELECT, INSERT ON
    vat.access, vat.access_use, vat.referral, vat.access_procedure, vat.flow_result, vat.infection_event,
    vat.infection_event_organism, vat.access_plan
  TO vat_feed;

-- 13.8 Audit --------------------------------------------------------------------------------------
-- change_log is written by the trigger alone. Of view_log the application sends only patient and screen.
GRANT INSERT (patient_id, screen_code) ON vat_audit.view_log TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist;
GRANT SELECT ON vat_audit.change_log, vat_audit.view_log TO vat_auditor;
GRANT SELECT (app_user_id, network_login, first_name, last_name, user_role_code) ON vat.app_user TO vat_auditor;

-- 13.9 Reporting ----------------------------------------------------------------------------------
GRANT SELECT ON
    vat_report.patient, vat_report.home_clinic_period, vat_report.access_use_period,
    vat_report.access_procedure, vat_report.flow_result, vat_report.infection_event,
    vat_report.infection_organism
  TO vat_quality_analyst;

-- 13.10 Functions ---------------------------------------------------------------------------------
GRANT EXECUTE ON FUNCTION vat.app_user_id(), vat.latest_today(), vat.date_fits(date, text), vat.date_earliest(date, text),
    vat.date_latest(date, text), vat.date_as_known(date, text)
  TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist, vat_app_admin, vat_quality_analyst, vat_feed;
GRANT EXECUTE ON FUNCTION vat.sign_in(text), vat.my_facility() TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist, vat_app_admin;
GRANT EXECUTE ON FUNCTION vat.is_signed_in(name), vat.readable_patient_id(name), vat.two_needle_run(bigint) TO vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist;
GRANT EXECUTE ON FUNCTION vat.writable_patient_id(name) TO vat_access_nurse, vat_region_manager;
GRANT EXECUTE ON FUNCTION vat.user_center_id(name) TO vat_center_coord;
GRANT EXECUTE ON FUNCTION vat.merge_chart(bigint), vat.is_removable(bigint) TO vat_him_specialist;
GRANT EXECUTE ON FUNCTION vat_stage.purge_staging() TO vat_feed;
GRANT EXECUTE ON FUNCTION vat_report.catheter_run(), vat_report.flow_status() TO vat_quality_analyst;

RESET ROLE;
DO $$
BEGIN
  EXECUTE format('GRANT CONNECT ON DATABASE %I TO svc_vat_app, svc_vat_feed, vat_quality_analyst, vat_auditor', current_database());
END
$$;

-- ================================================================================================
-- 14. Final check
-- ================================================================================================
-- Stops the build if one of the rules of DPS-014 that can be read from the catalog is broken.
DO $$
DECLARE
  v_bad text;
BEGIN
  SELECT string_agg(c.oid::regclass::text, ', ') INTO v_bad
  FROM pg_class c
  WHERE c.relnamespace IN ('vat'::regnamespace, 'vat_stage'::regnamespace, 'vat_audit'::regnamespace) AND c.relkind IN ('r', 'p')
    AND EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND (a.attname IN ('patient_id', 'mrn', 'raw_line') OR col_description(c.oid, a.attnum) LIKE '[C3]%'))
    AND NOT (c.relrowsecurity AND c.relforcerowsecurity);
  IF v_bad IS NOT NULL THEN RAISE EXCEPTION 'Row-level security is missing on %', v_bad; END IF;

  SELECT string_agg(c.oid::regclass::text, ', ') INTO v_bad
  FROM pg_class c
  WHERE c.relnamespace IN ('vat'::regnamespace, 'vat_stage'::regnamespace, 'vat_audit'::regnamespace) AND c.relkind IN ('r', 'p')
    AND obj_description(c.oid, 'pg_class') IS NULL;
  IF v_bad IS NOT NULL THEN RAISE EXCEPTION 'No comment on %', v_bad; END IF;

  SELECT string_agg(x.what, ', ') INTO v_bad
  FROM (SELECT p.oid::regprocedure::text AS what
        FROM pg_proc p, aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) g
        WHERE p.pronamespace IN ('vat'::regnamespace, 'vat_stage'::regnamespace, 'vat_audit'::regnamespace, 'vat_report'::regnamespace, 'public'::regnamespace) AND g.grantee = 0
        UNION ALL
        SELECT c.oid::regclass::text FROM pg_class c, aclexplode(c.relacl) g
        WHERE c.relnamespace IN ('vat'::regnamespace, 'vat_stage'::regnamespace, 'vat_audit'::regnamespace, 'vat_report'::regnamespace) AND g.grantee = 0) x;
  IF v_bad IS NOT NULL THEN RAISE EXCEPTION 'Granted to PUBLIC: %', v_bad; END IF;
END
$$;

COMMIT;
