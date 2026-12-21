# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## shiftcheck\_build\_v1.0.sql

[Open the file](output/shiftcheck_build_v1.0.sql) · SQL code, 65 KB

```
/* ============================================================================
   ShiftCheck production database - build script

   Application : ShiftCheck
   Version     : 1.0
   Date        : 13 August 2026
   Author      : Olga Dunn
   Change no.  : CHG0048812
   Standard    : JVM-DBS-014 rev 3
   Built to    : ShiftCheck production requirements 1.2
                 Access matrix SEC-REQ-2291

   TO RUN
     psql -X -d <database> -f shiftcheck_build_v1.0.sql
     Connect as a superuser, to an empty PostgreSQL 16 database. The script is
     one transaction. It stops at the first error and leaves nothing behind,
     roles included.

   CONTENTS
     Part 1  Changes from the pilot, table by table
     Part 2  Notes for the data layer: submit, resend, update, transfer, load
     Part 3  Departures from the standard
     Part 4  Assumptions
     Then the build: 1 roles, 2 schemas, 3 ref, 4 sec, 5 sc, 6 ops,
     7 functions and triggers, 8 indexes, 9 row-level security, 10 grants,
     11 code lists and retention rows, 12 database and public schema


   ============================================================================
   PART 1  CHANGES FROM THE PILOT
   ============================================================================

   ALL TABLES
     - Nothing is in public. Reference data is in ref, users in sec, ShiftCheck's
       own records in sc, the retention list in ops.
     - Table names are singular. id becomes <table>_id.
     - uuid keys are gone. Keys are identity columns: int in ref and sec,
       bigint in sc. The tablet's uuid is kept once, as client_uuid, on the
       inspection, exam, defect and condition. The database does not make it.
     - timestamp becomes timestamptz. shift_date is a date, not text.
     - Meter readings are numeric(9,1), not double precision.
     - varchar(255) is replaced by real lengths.
     - Codes are upper case and checked: Open is now OPEN, Closed is CLOSED.
     - Required columns are NOT NULL and every relationship has a foreign key.
     - updated_at and row_version are set by triggers. The app need not send them.

   sites -> ref.site
     id -> site_id. code -> site_no (four digits, unique). name -> site_name.
     site_type -> site_type_cd (QRY, SND, ASP, YRD). state -> state_cd.
     msha_id -> msha_mine_id: seven digits, unique, required for QRY and SND.
     timezone -> time_zone, three IANA names allowed. active -> is_active.

   (new) ref.equipment_class
     The 14 class codes. equipment.class and checklists.equipment_class were
     free text and are now foreign keys to it.

   equipment -> ref.equipment
     id -> equipment_id. unit_no is varchar(10) and unique.
     class -> equipment_class_cd. status -> status_cd (ACTIVE, DOWN, RETIRED).
     meter -> meter_reading. meter_unit -> meter_unit_cd (H, M).
     Changing site_id moves the unit's open defects. See part 2.

   work_areas -> ref.work_area
     id -> work_area_id. name -> work_area_name. active -> is_active.

   checklists -> ref.checklist
     id -> checklist_id. equipment_class -> equipment_class_cd.
     version -> version_no, unique within the class.
     active is replaced by published_at and retired_at. In force means
     retired_at is null, and only one version of a class can be in force.
     The app can retire a version. It cannot change one or bring it back.

   checklist_items -> ref.checklist_line
     id is gone. The key is (checklist_id, line_no). seq -> line_no.
     critical -> is_critical. updated_at is gone: a line is never edited.
     Lines go in with their checklist, in the same transaction.

   users -> sec.app_user
     id (uuid) -> app_user_id (int). full_name -> display_name.
     phone -> mobile_phone. active -> is_active.
     New: is_all_sites, from the identity feed.
     Removed: pin_hash, role. site_id is replaced by sec.user_site.

   (new) sec.user_site
     One row per user per site, from the identity feed. Row-level security
     reads it.

   inspections -> sc.inspection
     id (uuid) -> client_uuid, with a new bigint inspection_id.
     user_id -> inspected_by_user_id. user_name -> inspected_by_name, kept
     because a display name can change and the record must not.
     shift -> shift_cd (D, E, N). meter -> meter_reading.
     result -> result_cd (PASS, REPAIR, HOLD).
     device_info -> tablet_tag (TAB-00417). Null from a browser.
     created_at is now the time the record reached the database.
     Removed: unit_no (join to ref.equipment), signature, updated_at.
     Insert only.

   inspection_answers -> sc.inspection_answer
     id is gone. The key is (inspection_id, line_no), so a line cannot be
     answered twice. item_id -> checklist_id and line_no.
     answer -> answer_cd (OK, DEF, NA).
     checklist_id must be the inspection's own checklist.
     Removed: item_text (join to ref.checklist_line, which never changes),
     created_at, updated_at.
     Insert only, in the same transaction as the inspection.

   defects -> sc.defect
     id (uuid) -> client_uuid, with a new bigint defect_id.
     inspection_id is empty for a walk-up defect, and is emptied when the
     inspection is purged. item_id -> checklist_id and line_no, which stay.
     severity -> severity_cd (A, B, C).
     status -> status_cd (OPEN, DEFERRED, CLOSED).
     reported_by -> reported_by_user_id and reported_by_name.
     corrected_by -> corrected_by_user_id and corrected_by_name.
     sap_order_no is 12 digits. It is not unique.
     CLOSED needs corrected_at and corrected_by_name. Any other status must
     have neither. Clear them when a defect is reopened.
     New: row_version.

   (new) sc.defect_history
     One row for each change, holding the values before it, when, and the user
     or login that made it. A trigger writes it. No account can.

   exams -> sc.workplace_exam
     id (uuid) -> client_uuid, with a new bigint workplace_exam_id.
     user_id -> examined_by_user_id. user_name -> examined_by_name.
     shift -> shift_cd. New: work_area_name, the name at the time, because the
     app can rename an area and the exam must not change with it.
     One exam per work area, shift date and shift.
     Removed: signature, updated_at. Insert only.

   exam_conditions -> sc.exam_condition
     id (uuid) -> client_uuid, with a new bigint exam_condition_id.
     exam_id -> workplace_exam_id. miners_notified -> is_miners_notified,
     required. corrected_by -> corrected_by_user_id and corrected_by_name.
     corrected_at and corrected_by_name are filled in together.
     New: row_version.

   photos -> sc.photo_ref
     id (uuid) -> photo_ref_id. parent_type and parent_id are replaced by
     defect_id and exam_condition_id. Exactly one is filled.
     New: object_key (unique), size_bytes, sha256.
     Removed: image (now in DocStore), filename, updated_at.

   app_log
     Removed. Goes to Splunk.

   (new) ops.retention_policy
     Read by the DBA Operations purge job. The app has no access.


   ============================================================================
   PART 2  NOTES FOR THE DATA LAYER
   ============================================================================

   EVERY TRANSACTION, READS INCLUDED
     BEGIN;  SET LOCAL app.user_id = '<app_user_id>';  ...  COMMIT;
     Without it the app sees no inspections, exams, defects, history,
     conditions or photos, and cannot add any.

   SENDING AN INSPECTION (an exam works the same way)
     1. INSERT INTO sc.inspection (...) VALUES (...)
        ON CONFLICT (client_uuid) DO NOTHING RETURNING inspection_id;
     2. A row came back: insert the answers, then COMMIT.
        No row came back: it is already stored. Skip the answers and tell the
        tablet it was received.
     Send the inspection and the answers as separate statements. Row-level
     security cannot see a parent inserted by the same statement.
     The database does not check that every line was answered, so that a fault
     in the app cannot leave a HOLD stuck on a tablet. Check it before submit.

   A SECOND EXAM FOR THE SAME AREA AND SHIFT
     It fails on ux_workplace_exam_site_shift_area. Show the first exam and add
     anything found to it as a condition.

   UPDATING A DEFECT OR A CONDITION
     UPDATE ... WHERE defect_id = :id AND row_version = :version_read
     No row updated means someone else changed it first. Read it again.

   NEW CHECKLIST VERSION
     One transaction: set retired_at on the old version, insert the new one,
     insert its lines.

   PHOTOS
     Fix the object key before the first send, so that a resend repeats it and
     ON CONFLICT (object_key) DO NOTHING stores the photo once.

   TRANSFERS (SAP interface)
     Update ref.equipment.site_id. The open defects follow in the same
     transaction. Two cases are not caught by that: a defect that arrives late
     from an offline tablet at the old site, and one that is reopened there. The
     interface has the rights to sweep for both on its 5-minute run:
       UPDATE sc.defect d SET site_id = e.site_id FROM ref.equipment e
       WHERE e.equipment_id = d.equipment_id
       AND   d.status_cd <> 'CLOSED' AND d.site_id <> e.site_id;

   LAST INSPECTION (Q3) AFTER A TRANSFER
     Inspections stay with the old site and the access matrix limits them by
     site. An operator who only has the new site sees none for the unit until
     it is inspected there.

   LOADING PILOT RECORDS
     No account in the access matrix may load sites, classes or history. Have
     DBA Operations run the load as a superuser. Put answers in the same
     transaction as their inspections, and lines in the same transaction as
     their checklists, and leave created_at to its default.
     Take out the doubled answers first, about 2% of pilot inspections, and any
     second exam for the same area, shift date and shift. The keys refuse them.

   NEW SITES AND CLASSES AFTER GO-LIVE
     The access matrix gives no account insert or update on ref.site or
     ref.equipment_class. Until it does, DBA Operations makes those changes.


   ============================================================================
   PART 3  DEPARTURES FROM THE STANDARD
   ============================================================================
     One. sc.defect_history.inspection_id has no foreign key (3.1). It must
     keep the value as it was after the inspection is purged. Marked
     DEPARTURE where it occurs.

     Nothing is partitioned (5.1). The largest table, sc.inspection_answer,
     reaches about 143 million rows and 11 GB with its indexes at month 36. The
     limits are 500 million rows and 100 GB.


   ============================================================================
   PART 4  ASSUMPTIONS
   ============================================================================
     - The person who corrects a defect or condition may not be a ShiftCheck
       user, such as a contractor's mechanic. The name is required and the link
       to sec.app_user is optional.
     - A unit number and a site number are never given to another unit or site,
       so they are not copied to records.
     - sec.app_user.username is the short sign-in name. If it were the email
       address, Power BI and Support could read a confidential value.
     - A user made inactive sees no site-limited rows, whatever sites are listed.
     - The app works out shift_date from the site's time zone. The database
       cannot check it.
     - The requirements give no lengths for names, make, model and similar
       columns. The lengths here are estimates. Check them against the source.
   ============================================================================ */

\set ON_ERROR_STOP on

BEGIN;

SET LOCAL client_min_messages = warning;
SET LOCAL search_path = pg_catalog;

DO $$
BEGIN
    IF current_setting('server_version_num')::int / 10000 <> 16 THEN
        RAISE EXCEPTION 'This script is for PostgreSQL 16. This server is %.',
                        current_setting('server_version');
    END IF;
    IF current_setting('is_superuser') <> 'on' THEN
        RAISE EXCEPTION 'Run this script as a superuser.';
    END IF;
END
$$;


-- ============================================================================
-- 1  GROUP ROLES
--    Made if they are not there. Roles belong to the server, not the database,
--    so one left by an earlier build is kept, after checking it is safe to use.
-- ============================================================================

DO $$
DECLARE
    v_role text;
    v_bad  text;
BEGIN
    FOREACH v_role IN ARRAY ARRAY[
        'shiftcheck_owner',      -- owns every object, no account uses it
        'shiftcheck_app',        -- svc_shiftcheck_app
        'shiftcheck_sap',        -- svc_sap_pm
        'shiftcheck_identity',   -- svc_hr_feed
        'shiftcheck_report',     -- svc_powerbi
        'shiftcheck_purge',      -- svc_pgpurge
        'shiftcheck_support'     -- named admins
    ]
    LOOP
        IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = v_role) THEN
            EXECUTE format('CREATE ROLE %I NOLOGIN NOSUPERUSER NOCREATEDB '
                           'NOCREATEROLE NOREPLICATION NOBYPASSRLS', v_role);
        END IF;
    END LOOP;

    SELECT string_agg(rolname, ', ') INTO v_bad
    FROM   pg_roles
    WHERE  rolname IN ('shiftcheck_owner', 'shiftcheck_app', 'shiftcheck_sap',
                       'shiftcheck_identity', 'shiftcheck_report',
                       'shiftcheck_purge', 'shiftcheck_support')
    AND    (rolcanlogin OR rolsuper OR rolbypassrls);

    IF v_bad IS NOT NULL THEN
        RAISE EXCEPTION 'Existing role(s) % can log in, or have SUPERUSER or BYPASSRLS. '
                        'Correct them and run again.', v_bad;
    END IF;
END
$$;


-- ============================================================================
-- 2  SCHEMAS
-- ============================================================================

CREATE SCHEMA ref AUTHORIZATION shiftcheck_owner;
CREATE SCHEMA sec AUTHORIZATION shiftcheck_owner;
CREATE SCHEMA sc  AUTHORIZATION shiftcheck_owner;
CREATE SCHEMA ops AUTHORIZATION shiftcheck_owner;

COMMENT ON SCHEMA ref IS 'Reference and master data: sites, units, work areas, checklists.';
COMMENT ON SCHEMA sec IS 'Users and the sites they may see.';
COMMENT ON SCHEMA sc  IS 'ShiftCheck records: inspections, exams, defects, conditions, photo references.';
COMMENT ON SCHEMA ops IS 'Run control.';

-- Everything from here is made and owned by shiftcheck_owner.
SET LOCAL ROLE shiftcheck_owner;

-- New functions give EXECUTE to PUBLIC unless this is set first.
ALTER DEFAULT PRIVILEGES REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;


-- ============================================================================
-- 3  REF - REFERENCE AND MASTER DATA
-- ============================================================================

CREATE TABLE ref.site (
    site_id         int          GENERATED ALWAYS AS IDENTITY,
    site_no         varchar(4)   NOT NULL,
    site_name       varchar(80)  NOT NULL,
    site_type_cd    varchar(3)   NOT NULL,
    region          varchar(40)  NOT NULL,
    state_cd        varchar(2)   NOT NULL,
    msha_mine_id    varchar(7),
    time_zone       varchar(20)  NOT NULL,
    is_active       boolean      NOT NULL DEFAULT true,
    created_at      timestamptz  NOT NULL DEFAULT now(),
    updated_at      timestamptz  NOT NULL DEFAULT now(),
    CONSTRAINT pk_site PRIMARY KEY (site_id),
    CONSTRAINT ux_site_site_no UNIQUE (site_no),
    CONSTRAINT ux_site_msha_mine_id UNIQUE (msha_mine_id),
    CONSTRAINT ck_site_site_no CHECK (site_no ~ '^[0-9]{4}$'),
    CONSTRAINT ck_site_site_type_cd CHECK (site_type_cd IN ('QRY', 'SND', 'ASP', 'YRD')),
    CONSTRAINT ck_site_state_cd CHECK (state_cd ~ '^[A-Z]{2}$'),
    CONSTRAINT ck_site_msha_mine_id CHECK (msha_mine_id ~ '^[0-9]{7}$'),
    CONSTRAINT ck_site_msha_required CHECK (site_type_cd NOT IN ('QRY', 'SND')
                                            OR msha_mine_id IS NOT NULL),
    CONSTRAINT ck_site_time_zone CHECK (time_zone IN ('America/New_York',
                                                      'America/Chicago',
                                                      'America/Denver'))
);
COMMENT ON TABLE  ref.site IS 'A quarry, plant or yard. Made inactive, never deleted.';
COMMENT ON COLUMN ref.site.site_no IS 'Company site number, four digits.';
COMMENT ON COLUMN ref.site.site_type_cd IS 'QRY quarry, SND sand and gravel, ASP asphalt plant, YRD rail or sales yard.';
COMMENT ON COLUMN ref.site.msha_mine_id IS 'MSHA mine ID. Required for QRY and SND. Normally empty for ASP and YRD.';
COMMENT ON COLUMN ref.site.time_zone IS 'IANA name. Screens show times in this zone, and the shift date is the local date in it.';


CREATE TABLE ref.equipment_class (
    equipment_class_cd  varchar(2)   NOT NULL,
    class_name          varchar(60)  NOT NULL,
    CONSTRAINT pk_equipment_class PRIMARY KEY (equipment_class_cd),
    CONSTRAINT ux_equipment_class_class_name UNIQUE (class_name),
    CONSTRAINT ck_equipment_class_cd CHECK (equipment_class_cd ~ '^[A-Z]{2}$')
);
COMMENT ON TABLE ref.equipment_class IS 'Equipment classes. A table, not a check, because the business adds to it.';


CREATE TABLE ref.equipment (
    equipment_id        int           GENERATED ALWAYS AS IDENTITY,
    unit_no             varchar(10)   NOT NULL,
    equipment_class_cd  varchar(2)    NOT NULL,
    site_id             int           NOT NULL,
    make                varchar(40),
    model               varchar(40),
    serial_no           varchar(40),
    status_cd           varchar(7)    NOT NULL DEFAULT 'ACTIVE',
    meter_reading       numeric(9,1),
    meter_unit_cd       varchar(1),
    created_at          timestamptz   NOT NULL DEFAULT now(),
    updated_at          timestamptz   NOT NULL DEFAULT now(),
    CONSTRAINT pk_equipment PRIMARY KEY (equipment_id),
    CONSTRAINT ux_equipment_unit_no UNIQUE (unit_no),
    CONSTRAINT fk_equipment_class FOREIGN KEY (equipment_class_cd)
        REFERENCES ref.equipment_class (equipment_class_cd),
    CONSTRAINT fk_equipment_site FOREIGN KEY (site_id) REFERENCES ref.site (site_id),
    CONSTRAINT ck_equipment_status_cd CHECK (status_cd IN ('ACTIVE', 'DOWN', 'RETIRED')),
    CONSTRAINT ck_equipment_meter_unit_cd CHECK (meter_unit_cd IN ('H', 'M')),
    CONSTRAINT ck_equipment_meter_reading CHECK (meter_reading >= 0),
    CONSTRAINT ck_equipment_meter_has_unit CHECK (meter_reading IS NULL
                                                  OR meter_unit_cd IS NOT NULL)
);
COMMENT ON TABLE  ref.equipment IS 'A unit, kept by the SAP interface. Set to RETIRED, never deleted.';
COMMENT ON COLUMN ref.equipment.unit_no IS 'Company unit number. Unique across the company.';
COMMENT ON COLUMN ref.equipment.site_id IS 'Where the unit is now. A change moves its open defects with it.';
COMMENT ON COLUMN ref.equipment.status_cd IS 'ACTIVE, DOWN, RETIRED.';
COMMENT ON COLUMN ref.equipment.meter_reading IS 'Can go down when a meter is replaced. Empty if the unit has no meter.';
COMMENT ON COLUMN ref.equipment.meter_unit_cd IS 'H hours, M miles.';


CREATE TABLE ref.work_area (
    work_area_id    int          GENERATED ALWAYS AS IDENTITY,
    site_id         int          NOT NULL,
    work_area_name  varchar(80)  NOT NULL,
    is_active       boolean      NOT NULL DEFAULT true,
    created_at      timestamptz  NOT NULL DEFAULT now(),
    updated_at      timestamptz  NOT NULL DEFAULT now(),
    CONSTRAINT pk_work_area PRIMARY KEY (work_area_id),
    -- Lets an exam prove that its area is at its site. Also finds a site's areas (Q7).
    CONSTRAINT ux_work_area_site_work_area UNIQUE (site_id, work_area_id),
    CONSTRAINT fk_work_area_site FOREIGN KEY (site_id) REFERENCES ref.site (site_id)
);
COMMENT ON TABLE ref.work_area IS 'A place at a site that needs a workplace exam each shift. Made inactive, never deleted.';


CREATE TABLE ref.checklist (
    checklist_id        int          GENERATED ALWAYS AS IDENTITY,
    equipment_class_cd  varchar(2)   NOT NULL,
    version_no          int          NOT NULL,
    title               varchar(80)  NOT NULL,
    published_at        timestamptz  NOT NULL DEFAULT now(),
    retired_at          timestamptz,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    CONSTRAINT pk_checklist PRIMARY KEY (checklist_id),
    CONSTRAINT ux_checklist_class_version UNIQUE (equipment_class_cd, version_no),
    CONSTRAINT fk_checklist_class FOREIGN KEY (equipment_class_cd)
        REFERENCES ref.equipment_class (equipment_class_cd),
    CONSTRAINT ck_checklist_version_no CHECK (version_no > 0),
    CONSTRAINT ck_checklist_retired_at CHECK (retired_at >= published_at)
);
COMMENT ON TABLE  ref.checklist IS 'One published version of a class''s checklist. Never edited or deleted, so old inspections reprint as the operator saw them.';
COMMENT ON COLUMN ref.checklist.retired_at IS 'Empty while the version is in force. Once set it stays set.';


CREATE TABLE ref.checklist_line (
    checklist_id    int          NOT NULL,
    line_no         smallint     NOT NULL,
    is_critical     boolean      NOT NULL DEFAULT false,
    item_text       text         NOT NULL,
    created_at      timestamptz  NOT NULL DEFAULT now(),
    CONSTRAINT pk_checklist_line PRIMARY KEY (checklist_id, line_no),
    CONSTRAINT fk_checklist_line_checklist FOREIGN KEY (checklist_id)
        REFERENCES ref.checklist (checklist_id),
    CONSTRAINT ck_checklist_line_line_no CHECK (line_no > 0)
);
COMMENT ON TABLE  ref.checklist_line IS 'The lines of one checklist version. Goes in with the checklist and is never changed.';
COMMENT ON COLUMN ref.checklist_line.line_no IS 'Place on the checklist, from 1. Part of the key.';
COMMENT ON COLUMN ref.checklist_line.item_text IS 'The wording the operator sees. The only copy.';


-- ============================================================================
-- 4  SEC - USERS AND THEIR SITES
-- ============================================================================

CREATE TABLE sec.app_user (
    app_user_id     int           GENERATED ALWAYS AS IDENTITY,
    username        varchar(64)   NOT NULL,
    display_name    varchar(80)   NOT NULL,
    employee_no     varchar(12)   NOT NULL,
    email           varchar(120),
    mobile_phone    varchar(20),
    is_all_sites    boolean       NOT NULL DEFAULT false,
    is_active       boolean       NOT NULL DEFAULT true,
    created_at      timestamptz   NOT NULL DEFAULT now(),
    updated_at      timestamptz   NOT NULL DEFAULT now(),
    CONSTRAINT pk_app_user PRIMARY KEY (app_user_id),
    CONSTRAINT ux_app_user_username UNIQUE (username),
    CONSTRAINT ux_app_user_employee_no UNIQUE (employee_no)
);
COMMENT ON TABLE  sec.app_user IS 'ShiftCheck users, from the nightly identity feed. Made inactive, never deleted.';
COMMENT ON COLUMN sec.app_user.app_user_id IS 'The value the app puts in app.user_id.';
COMMENT ON COLUMN sec.app_user.username IS 'Single sign-on name. Not the email address, which is confidential.';
COMMENT ON COLUMN sec.app_user.display_name IS 'Can change. Records keep the name as it was.';
COMMENT ON COLUMN sec.app_user.employee_no IS 'CONFIDENTIAL. Not readable by Power BI or Support.';
COMMENT ON COLUMN sec.app_user.email IS 'CONFIDENTIAL. Not readable by Power BI or Support.';
COMMENT ON COLUMN sec.app_user.mobile_phone IS 'CONFIDENTIAL. Not readable by Power BI or Support.';
COMMENT ON COLUMN sec.app_user.is_all_sites IS 'Sees every site, such as Corporate Safety and Internal Audit.';


CREATE TABLE sec.user_site (
    app_user_id     int          NOT NULL,
    site_id         int          NOT NULL,
    created_at      timestamptz  NOT NULL DEFAULT now(),
    CONSTRAINT pk_user_site PRIMARY KEY (app_user_id, site_id),
    CONSTRAINT fk_user_site_app_user FOREIGN KEY (app_user_id)
        REFERENCES sec.app_user (app_user_id),
    CONSTRAINT fk_user_site_site FOREIGN KEY (site_id) REFERENCES ref.site (site_id)
);
COMMENT ON TABLE sec.user_site IS 'The sites a user is assigned to. Area and region managers arrive already expanded. Row-level security reads it.';


-- ============================================================================
-- 5  SC - SHIFTCHECK RECORDS
--    Fixed-width columns come first, widest first, so rows carry no padding.
-- ============================================================================

CREATE TABLE sc.inspection (
    inspection_id         bigint        GENERATED ALWAYS AS IDENTITY,
    client_uuid           uuid          NOT NULL,
    started_at            timestamptz   NOT NULL,
    submitted_at          timestamptz   NOT NULL,
    created_at            timestamptz   NOT NULL DEFAULT now(),
    equipment_id          int           NOT NULL,
    site_id               int           NOT NULL,
    checklist_id          int           NOT NULL,
    inspected_by_user_id  int           NOT NULL,
    shift_date            date          NOT NULL,
    shift_cd              varchar(1)    NOT NULL,
    result_cd             varchar(6)    NOT NULL,
    meter_reading         numeric(9,1),
    inspected_by_name     varchar(80)   NOT NULL,
    tablet_tag            varchar(9),
    notes                 text,
    CONSTRAINT pk_inspection PRIMARY KEY (inspection_id),
    -- A resend is stored once. Also answers Q1.
    CONSTRAINT ux_inspection_client_uuid UNIQUE (client_uuid),
    -- Lets an answer prove that its line is on this inspection's checklist.
    CONSTRAINT ux_inspection_inspection_checklist UNIQUE (inspection_id, checklist_id),
    CONSTRAINT fk_inspection_equipment FOREIGN KEY (equipment_id)
        REFERENCES ref.equipment (equipment_id),
    CONSTRAINT fk_inspection_site FOREIGN KEY (site_id) REFERENCES ref.site (site_id),
    CONSTRAINT fk_inspection_checklist FOREIGN KEY (checklist_id)
        REFERENCES ref.checklist (checklist_id),
    CONSTRAINT fk_inspection_inspected_by FOREIGN KEY (inspected_by_user_id)
        REFERENCES sec.app_user (app_user_id),
    CONSTRAINT ck_inspection_shift_cd CHECK (shift_cd IN ('D', 'E', 'N')),
    CONSTRAINT ck_inspection_result_cd CHECK (result_cd IN ('PASS', 'REPAIR', 'HOLD')),
    CONSTRAINT ck_inspection_meter_reading CHECK (meter_reading >= 0)
);
COMMENT ON TABLE  sc.inspection IS 'One inspection of a unit before use. Insert only. A unit can have several in a shift. Kept 36 months from shift_date (SAF-210).';
COMMENT ON COLUMN sc.inspection.client_uuid IS 'Made by the tablet when the operator taps Start. Stops a resend being stored twice.';
COMMENT ON COLUMN sc.inspection.submitted_at IS 'When the operator submitted it. With the user, stands as the signature.';
COMMENT ON COLUMN sc.inspection.created_at IS 'When it reached the database. Later than submitted_at if the tablet was offline. Leave it to the default.';
COMMENT ON COLUMN sc.inspection.site_id IS 'Where the unit was when inspected. Does not change if the unit moves.';
COMMENT ON COLUMN sc.inspection.shift_date IS 'Local date on which the shift began. A night shift keeps it past midnight.';
COMMENT ON COLUMN sc.inspection.shift_cd IS 'D day, E evening, N night.';
COMMENT ON COLUMN sc.inspection.result_cd IS 'PASS, REPAIR may run but needs repair, HOLD do not operate.';
COMMENT ON COLUMN sc.inspection.inspected_by_name IS 'Display name at the time of the inspection. Kept because the user''s name can change.';
COMMENT ON COLUMN sc.inspection.tablet_tag IS 'Asset tag, such as TAB-00417. Empty if sent from a browser.';


CREATE TABLE sc.inspection_answer (
    inspection_id   bigint      NOT NULL,
    checklist_id    int         NOT NULL,
    line_no         smallint    NOT NULL,
    answer_cd       varchar(3)  NOT NULL,
    comment         text,
    -- One answer to a line. Also serves Q4 and the cascade from the purge.
    CONSTRAINT pk_inspection_answer PRIMARY KEY (inspection_id, line_no),
    CONSTRAINT fk_inspection_answer_inspection FOREIGN KEY (inspection_id, checklist_id)
        REFERENCES sc.inspection (inspection_id, checklist_id) ON DELETE CASCADE,
    CONSTRAINT fk_inspection_answer_line FOREIGN KEY (checklist_id, line_no)
        REFERENCES ref.checklist_line (checklist_id, line_no),
    CONSTRAINT ck_inspection_answer_answer_cd CHECK (answer_cd IN ('OK', 'DEF', 'NA'))
);
COMMENT ON TABLE  sc.inspection_answer IS 'The answer to each checklist line. Goes in with the inspection, is never changed, and is purged with it.';
COMMENT ON COLUMN sc.inspection_answer.checklist_id IS 'Same as the inspection''s. The foreign keys use it to refuse a line from another checklist.';
COMMENT ON COLUMN sc.inspection_answer.answer_cd IS 'OK, DEF defect, NA not applicable.';


CREATE TABLE sc.defect (
    defect_id             bigint        GENERATED ALWAYS AS IDENTITY,
    client_uuid           uuid          NOT NULL,
    inspection_id         bigint,
    reported_at           timestamptz   NOT NULL,
    corrected_at          timestamptz,
    created_at            timestamptz   NOT NULL DEFAULT now(),
    updated_at            timestamptz   NOT NULL DEFAULT now(),
    equipment_id          int           NOT NULL,
    site_id               int           NOT NULL,
    reported_by_user_id   int           NOT NULL,
    corrected_by_user_id  int,
    row_version           int           NOT NULL DEFAULT 1,
    checklist_id          int,
    line_no               smallint,
    severity_cd           varchar(1)    NOT NULL,
    status_cd             varchar(8)    NOT NULL DEFAULT 'OPEN',
    sap_order_no          varchar(12),
    reported_by_name      varchar(80)   NOT NULL,
    corrected_by_name     varchar(80),
    description           text          NOT NULL,
    correction            text,
    CONSTRAINT pk_defect PRIMARY KEY (defect_id),
    CONSTRAINT ux_defect_client_uuid UNIQUE (client_uuid),
    -- The defect is kept longer than the inspection, so the link is emptied.
    CONSTRAINT fk_defect_inspection FOREIGN KEY (inspection_id)
        REFERENCES sc.inspection (inspection_id) ON DELETE SET NULL,
    CONSTRAINT fk_defect_equipment FOREIGN KEY (equipment_id)
        REFERENCES ref.equipment (equipment_id),
    CONSTRAINT fk_defect_site FOREIGN KEY (site_id) REFERENCES ref.site (site_id),
    CONSTRAINT fk_defect_checklist_line FOREIGN KEY (checklist_id, line_no)
        REFERENCES ref.checklist_line (checklist_id, line_no),
    CONSTRAINT fk_defect_reported_by FOREIGN KEY (reported_by_user_id)
        REFERENCES sec.app_user (app_user_id),
    CONSTRAINT fk_defect_corrected_by FOREIGN KEY (corrected_by_user_id)
        REFERENCES sec.app_user (app_user_id),
    CONSTRAINT ck_defect_severity_cd CHECK (severity_cd IN ('A', 'B', 'C')),
    CONSTRAINT ck_defect_status_cd CHECK (status_cd IN ('OPEN', 'DEFERRED', 'CLOSED')),
    CONSTRAINT ck_defect_sap_order_no CHECK (sap_order_no ~ '^[0-9]{12}$'),
    CONSTRAINT ck_defect_description CHECK (btrim(description) <> ''),
    CONSTRAINT ck_defect_line_whole CHECK ((checklist_id IS NULL) = (line_no IS NULL)),
    CONSTRAINT ck_defect_closed CHECK (
        CASE WHEN status_cd = 'CLOSED'
             THEN corrected_at IS NOT NULL AND corrected_by_name IS NOT NULL
             ELSE corrected_at IS NULL AND corrected_by_name IS NULL
                  AND corrected_by_user_id IS NULL
        END)
);
COMMENT ON TABLE  sc.defect IS 'A defect on a unit, from an inspection or reported on its own. Kept 60 months from corrected_at (MNT-140). Kept without limit while not closed.';
COMMENT ON COLUMN sc.defect.client_uuid IS 'Made by the tablet or browser. Stops a resend being stored twice. Cannot be changed.';
COMMENT ON COLUMN sc.defect.inspection_id IS 'Empty for a walk-up defect, and after the inspection is purged.';
COMMENT ON COLUMN sc.defect.site_id IS 'Follows the unit while the defect is not closed. Fixed once it is closed.';
COMMENT ON COLUMN sc.defect.row_version IS 'Goes up by one on each change. Compare it when updating.';
COMMENT ON COLUMN sc.defect.checklist_id IS 'With line_no, the checklist line that raised it, if there was one. Stays after the inspection is purged.';
COMMENT ON COLUMN sc.defect.severity_cd IS 'A tag out, B repair within 7 days, C repair at next service.';
COMMENT ON COLUMN sc.defect.status_cd IS 'OPEN, DEFERRED, CLOSED. OPEN and DEFERRED both count as open.';
COMMENT ON COLUMN sc.defect.sap_order_no IS 'SAP order, 12 digits. One order can cover several defects.';
COMMENT ON COLUMN sc.defect.reported_by_name IS 'Display name at the time.';
COMMENT ON COLUMN sc.defect.corrected_by_name IS 'Who corrected it. Required when closed, whether or not they are a ShiftCheck user.';
COMMENT ON COLUMN sc.defect.corrected_by_user_id IS 'Empty if the person is not a ShiftCheck user.';


CREATE TABLE sc.defect_history (
    defect_id             bigint        NOT NULL,
    -- DEPARTURE from 3.1: no foreign key. This is the value before the change
    -- and has to stay after the inspection is purged. A foreign key would
    -- either block the purge or empty the column.
    inspection_id         bigint,
    changed_at            timestamptz   NOT NULL DEFAULT now(),
    reported_at           timestamptz   NOT NULL,
    corrected_at          timestamptz,
    row_version           int           NOT NULL,
    changed_by_user_id    int,
    equipment_id          int           NOT NULL,
    site_id               int           NOT NULL,
    reported_by_user_id   int           NOT NULL,
    corrected_by_user_id  int,
    checklist_id          int,
    line_no               smallint,
    severity_cd           varchar(1)    NOT NULL,
    status_cd             varchar(8)    NOT NULL,
    sap_order_no          varchar(12),
    changed_by_login      varchar(63)   NOT NULL,
    reported_by_name      varchar(80)   NOT NULL,
    corrected_by_name     varchar(80),
    description           text          NOT NULL,
    correction            text,
    -- Also serves the cascade from the purge.
    CONSTRAINT pk_defect_history PRIMARY KEY (defect_id, row_version),
    CONSTRAINT fk_defect_history_defect FOREIGN KEY (defect_id)
        REFERENCES sc.defect (defect_id) ON DELETE CASCADE,
    CONSTRAINT fk_defect_history_changed_by FOREIGN KEY (changed_by_user_id)
        REFERENCES sec.app_user (app_user_id),
    CONSTRAINT fk_defect_history_equipment FOREIGN KEY (equipment_id)
        REFERENCES ref.equipment (equipment_id),
    CONSTRAINT fk_defect_history_site FOREIGN KEY (site_id) REFERENCES ref.site (site_id),
    CONSTRAINT fk_defect_history_checklist_line FOREIGN KEY (checklist_id, line_no)
        REFERENCES ref.checklist_line (checklist_id, line_no),
    CONSTRAINT fk_defect_history_reported_by FOREIGN KEY (reported_by_user_id)
        REFERENCES sec.app_user (app_user_id),
    CONSTRAINT fk_defect_history_corrected_by FOREIGN KEY (corrected_by_user_id)
        REFERENCES sec.app_user (app_user_id)
);
COMMENT ON TABLE  sc.defect_history IS 'One row for each change to a defect, with the values BEFORE the change. Written by a trigger. Purged with the defect.';
COMMENT ON COLUMN sc.defect_history.row_version IS 'The version of the defect that this row holds.';
COMMENT ON COLUMN sc.defect_history.inspection_id IS 'Value before the change. Can name an inspection that has been purged.';
COMMENT ON COLUMN sc.defect_history.changed_at IS 'When the change was made.';
COMMENT ON COLUMN sc.defect_history.changed_by_user_id IS 'The signed-in user. Empty if an interface or the purge made the change.';
COMMENT ON COLUMN sc.defect_history.changed_by_login IS 'The login that made the change, such as svc_shiftcheck_app or svc_sap_pm.';


CREATE TABLE sc.workplace_exam (
    workplace_exam_id    bigint        GENERATED ALWAYS AS IDENTITY,
    client_uuid          uuid          NOT NULL,
    started_at           timestamptz   NOT NULL,
    submitted_at         timestamptz   NOT NULL,
    created_at           timestamptz   NOT NULL DEFAULT now(),
    site_id              int           NOT NULL,
    work_area_id         int           NOT NULL,
    examined_by_user_id  int           NOT NULL,
    shift_date           date          NOT NULL,
    shift_cd             varchar(1)    NOT NULL,
    work_area_name       varchar(80)   NOT NULL,
    examined_by_name     varchar(80)   NOT NULL,
    notes                text,
    CONSTRAINT pk_workplace_exam PRIMARY KEY (workplace_exam_id),
    CONSTRAINT ux_workplace_exam_client_uuid UNIQUE (client_uuid),
    -- One exam per area, shift date and shift. An area has one site, so the
    -- site adds nothing to the rule. It leads so that the same index answers
    -- Q7 and Q8.
    CONSTRAINT ux_workplace_exam_site_shift_area
        UNIQUE (site_id, shift_date, shift_cd, work_area_id),
    -- The area must be at the site on the exam.
    CONSTRAINT fk_workplace_exam_work_area FOREIGN KEY (site_id, work_area_id)
        REFERENCES ref.work_area (site_id, work_area_id),
    CONSTRAINT fk_workplace_exam_site FOREIGN KEY (site_id) REFERENCES ref.site (site_id),
    CONSTRAINT fk_workplace_exam_examined_by FOREIGN KEY (examined_by_user_id)
        REFERENCES sec.app_user (app_user_id),
    CONSTRAINT ck_workplace_exam_shift_cd CHECK (shift_cd IN ('D', 'E', 'N'))
);
COMMENT ON TABLE  sc.workplace_exam IS 'The exam of one work area for one shift. Insert only. Kept 36 months from shift_date (SAF-215).';
COMMENT ON COLUMN sc.workplace_exam.client_uuid IS 'Made by the tablet. Stops a resend being stored twice.';
COMMENT ON COLUMN sc.workplace_exam.submitted_at IS 'When the examiner submitted it. With the user, stands as the signature.';
COMMENT ON COLUMN sc.workplace_exam.created_at IS 'When it reached the database.';
COMMENT ON COLUMN sc.workplace_exam.shift_date IS 'Local date on which the shift began. A night shift keeps it past midnight.';
COMMENT ON COLUMN sc.workplace_exam.shift_cd IS 'D day, E evening, N night.';
COMMENT ON COLUMN sc.workplace_exam.work_area_name IS 'Name of the area at the time. Kept because the app can rename an area.';
COMMENT ON COLUMN sc.workplace_exam.examined_by_name IS 'Display name at the time. Kept because the user''s name can change.';


CREATE TABLE sc.exam_condition (
    exam_condition_id     bigint        GENERATED ALWAYS AS IDENTITY,
    client_uuid           uuid          NOT NULL,
    workplace_exam_id     bigint        NOT NULL,
    corrected_at          timestamptz,
    created_at            timestamptz   NOT NULL DEFAULT now(),
    updated_at            timestamptz   NOT NULL DEFAULT now(),
    corrected_by_user_id  int,
    row_version           int           NOT NULL DEFAULT 1,
    is_miners_notified    boolean       NOT NULL,
    corrected_by_name     varchar(80),
    description           text          NOT NULL,
    correction            text,
    CONSTRAINT pk_exam_condition PRIMARY KEY (exam_condition_id),
    CONSTRAINT ux_exam_condition_client_uuid UNIQUE (client_uuid),
    CONSTRAINT fk_exam_condition_exam FOREIGN KEY (workplace_exam_id)
        REFERENCES sc.workplace_exam (workplace_exam_id) ON DELETE CASCADE,
    CONSTRAINT fk_exam_condition_corrected_by FOREIGN KEY (corrected_by_user_id)
        REFERENCES sec.app_user (app_user_id),
    CONSTRAINT ck_exam_condition_description CHECK (btrim(description) <> ''),
    CONSTRAINT ck_exam_condition_corrected CHECK (
        (corrected_at IS NULL) = (corrected_by_name IS NULL)
        AND (corrected_by_user_id IS NULL OR corrected_by_name IS NOT NULL))
);
COMMENT ON TABLE  sc.exam_condition IS 'Something found in a workplace exam, then or later in the shift. Purged with the exam.';
COMMENT ON COLUMN sc.exam_condition.client_uuid IS 'Made by the tablet. Stops a resend being stored twice.';
COMMENT ON COLUMN sc.exam_condition.is_miners_notified IS 'Whether the miners affected were told.';
COMMENT ON COLUMN sc.exam_condition.corrected_by_name IS 'Who corrected it. Filled in together with corrected_at.';

… (the rest is in the original file)
```

## ShiftCheck\_sizing.xlsx

[Open the file](output/ShiftCheck_sizing.xlsx) · Excel workbook, 32 KB

**Sheet: Order**

| ShiftCheck production database: disk and DocStore sizing |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| CHG0048812. Sized to JVM-DBS-014 rev 3, section 8. All 372 sites live from day one. 1 GB = 1,024 x 1,024 x 1,024 bytes. |   |   |   |   |   |   |   |   |
| To order |   |   |   |   |   |   |   |   |
| Item | Order or allow | Working |   |   |   |   |   |   |
| Database disk, for each server that holds a copy | 32 | 23.4 GB needed at month 36, rounded up to the next disk size |   |   |   |   |   |   |
| DocStore at month 12 | 232.711 | 170,212 photos |   |   |   |   |   |   |
| DocStore at month 36 | 719.288 | 526,107 photos |   |   |   |   |   |   |
| The standby, the read replica and TEST each hold their own copy. Walter sets how many servers. Backups are not in this figure. |   |   |   |   |   |   |   |   |
| Rows and storage by table |   |   |   |   |   |   |   |   |
| Table | Rows, month 12 | Rows, month 36 | Table GB, month 12 | Index GB, month 12 | Total GB, month 12 | Table GB, month 36 | Index GB, month 36 | Total GB, month 36 |
| sc.inspection | 1,835,810.80 | 5,674,307.60 | 0.2667 | 0.2888 | 0.5555 | 0.8244 | 0.8925 | 1.7169 |
| sc.inspection\_answer | 46,365,005.20 | 143,309,594.57 | 2.2454 | 1.3479 | 3.5933 | 6.9403 | 4.1663 | 11.1066 |
| sc.defect | 156044 | 482316 | 0.0448 | 0.0146 | 0.0594 | 0.1384 | 0.0443 | 0.1827 |
| sc.defect\_history | 499341 | 1,543,411.67 | 0.106 | 0.0145 | 0.1205 | 0.3277 | 0.0447 | 0.3724 |
| sc.workplace\_exam | 1,110,764.60 | 3,433,262.30 | 0.1531 | 0.1103 | 0.2634 | 0.4732 | 0.3411 | 0.8143 |
| sc.exam\_condition | 67756.6 | 209429 | 0.0159 | 0.0048 | 0.0207 | 0.0492 | 0.0147 | 0.0639 |
| sc.photo\_ref | 170212 | 526107 | 0.0298 | 0.0232 | 0.0531 | 0.0921 | 0.0719 | 0.164 |
| 9 tables under 10,000 rows | 21061 | 22512 | 0.0039 | 0.002 | 0.0059 | 0.0042 | 0.0021 | 0.0063 |
| Total | 50,225,994.42 | 155,200,940.70 | 2.8656 | 1.8061 | 4.6717 | 8.8495 | 5.5776 | 14.4271 |
| The nine small tables are taken at 200 bytes a row and 100 bytes of index. They are too small to affect the order. They are listed on the Rows sheet. |   |   |   |   |   |   |   |   |
| Disk to order |   |   |   |   |   |   |   |   |
| Tables and indexes at month 36, GB | 14.4271 |   |   |   |   |   |   |   |
| x 1.30 for bloat and free space | 18.7552 |   |   |   |   |   |   |   |
| x 1.25 for WAL and temporary files | 23.4441 |   |   |   |   |   |   |   |
| Next disk size, GB | 32 | Sizes in 8.4: 32, 64, 128, 256, 512, 1,024 |   |   |   |   |   |   |
| DocStore: photos |   |   |   |   |   |   |   |   |
|   | Files, month 12 | Files, month 36 | GB, month 12 | GB, month 36 |   |   |   |   |
| Photos of defects | 109231 | 337621 | 149.339 | 461.592 |   |   |   |   |
| Photos of conditions | 60981 | 188486 | 83.3724 | 257.696 |   |   |   |   |
| Total | 170212 | 526107 | 232.711 | 719.288 |   |   |   |   |
| Files x 1.4 MB. No allowance is added: section 8.5 asks for the count and volume only. |   |   |   |   |   |   |   |   |
| After month 36 |   |   |   |   |   |   |   |   |
| Inspections and exams level off at month 36, when the 36-month purge starts to remove as much as arrives, apart from 3% growth a year. |   |   |   |   |   |   |   |   |
| Defects and their photos are kept 60 months from correction, so they keep growing to about month 61. DocStore grows with them. |   |   |   |   |   |   |   |   |
| The purge deletes the photo reference in the database. It does not delete the file in DocStore. DocStore needs its own rule, or the files stay. |   |   |   |   |   |   |   |   |
| Pilot records that Igor decides to load are not included. They come from 12 sites over 8 months at most and would not change the disk size. |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue figures are typed in, from ShiftCheck\_volumes.xlsx and JVM-DBS-014. Black figures are formulas, on this and every other sheet. |   |   |   |   |   |   |   |
| Planning rates |   |   |   |   |   |   |   |
| Rate | Value | Source |   |   |   |   |   |
| Defects per 100 inspections | 8.5 | Planning rates. Includes walk-up defects |   |   |   |   |   |
| Changes per defect over its life | 3.2 | Planning rates. One history row each |   |   |   |   |   |
| Photos per defect | 0.7 | Planning rates |   |   |   |   |   |
| Conditions per 100 workplace exams | 6.1 | Planning rates |   |   |   |   |   |
| Photos per condition | 0.9 | Planning rates |   |   |   |   |   |
| Average photo size, MB | 1.4 | Planning rates. 1 MB taken as 1,048,576 bytes |   |   |   |   |   |
| Average defect life, days | 19 | Planning rates |   |   |   |   |   |
| Growth in units and work areas a year | 0.03 | Planning rates. First applies in year 2 |   |   |   |   |   |
| Users | 4300 | Planning rates |   |   |   |   |   |
| User and site pairs | 6100 | Planning rates |   |   |   |   |   |
| Sizing rules, JVM-DBS-014 section 8 |   |   |   |   |   |   |   |
| Rule | Value | Source |   |   |   |   |   |
| Row overhead, bytes | 28 | 8.2 |   |   |   |   |   |
| Index entry overhead, bytes | 12 | 8.3 |   |   |   |   |   |
| Index fill | 0.9 | 8.3 |   |   |   |   |   |
| Bloat and free space | 1.3 | 8.4 |   |   |   |   |   |
| WAL and temporary files | 1.25 | 8.4 |   |   |   |   |   |
| Bytes in a GB | 1073741824 | 8.4 |   |   |   |   |   |
| Disk sizes, GB | 32 | 64 | 128 | 256 | 512 | 1024 | 8.4 |
| Fleet |   |   |   |   |   |   |   |
| Class | Units in service | Operating days a year | Shifts per operating day | Checklist lines | Inspections a year | Answers a year |   |
| HT Haul truck, rigid frame | 742 | 248 | 1.45 | 34 | 266823 | 9,071,988.80 |   |
| WL Wheel loader | 1186 | 251 | 1.4 | 31 | 416760 | 12,919,572.40 |   |
| EX Excavator | 318 | 236 | 1.3 | 29 | 97562.4 | 2,829,309.60 |   |
| DZ Dozer | 274 | 205 | 1.15 | 28 | 64595.5 | 1808674 |   |
| MG Motor grader | 88 | 190 | 1.05 | 27 | 17556 | 474012 |   |
| WT Water truck | 361 | 228 | 1.2 | 30 | 98769.6 | 2963088 |   |
| DR Blasthole drill | 69 | 214 | 1.2 | 36 | 17719.2 | 637891 |   |
| PC Portable crusher or screen | 156 | 196 | 1.25 | 33 | 38220 | 1261260 |   |
| SS Skid steer | 402 | 187 | 1.1 | 22 | 82691.4 | 1,819,210.80 |   |
| FL Forklift or telehandler | 447 | 221 | 1.1 | 20 | 108666 | 2173314 |   |
| CR Mobile crane | 64 | 118 | 1 | 38 | 7552 | 286976 |   |
| ST Service or lube truck | 392 | 232 | 1.15 | 26 | 104586 | 2,719,225.60 |   |
| RM Railcar mover or locomotive | 41 | 226 | 1.2 | 32 | 11119.2 | 355814 |   |
| LV Light vehicle | 1914 | 239 | 1.1 | 14 | 503191 | 7,044,668.40 |   |
| Total | 6454 |   |   | 400 | 1,835,810.80 | 46,365,005.20 |   |
| Sites and work areas |   |   |   |   |   |   |   |
| Site type | Sites | Work areas per site | Operating days a year | Shifts per operating day | Work areas | Exams a year |   |
| QRY Quarry, large | 61 | 17 | 271 | 1.6 | 1037 | 449643 |   |
| QRY Quarry, standard | 148 | 10 | 252 | 1.15 | 1480 | 428904 |   |
| SND Sand and gravel plant | 57 | 7 | 246 | 1.1 | 399 | 107969 |   |
| ASP Asphalt plant | 64 | 5 | 212 | 1.2 | 320 | 81408 |   |
| YRD Rail or sales yard | 42 | 4 | 255 | 1 | 168 | 42840 |   |
| Total | 372 |   |   |   | 3404 | 1,110,764.60 |   |

**Sheet: Rows**

| Rows |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All 372 sites live from day one. Nothing reaches its purge date before month 36, so rows only add up. |   |   |   |   |   |   |
|   | Year 1 | Year 2 | Year 3 | Month 12 | Month 36 | How |
| Growth factor | 1 | 1.03 | 1.0609 |   |   | 3% more units and work areas from year 2 |
| Record tables: rows added each year, and rows held |   |   |   |   |   |   |
| sc.inspection | 1,835,810.80 | 1,890,885.12 | 1,947,611.68 | 1,835,810.80 | 5,674,307.60 | One per unit per shift worked |
| sc.inspection\_answer | 46,365,005.20 | 47,755,955.36 | 49,188,634.02 | 46,365,005.20 | 143,309,594.57 | Inspections x lines, class by class |
| sc.defect | 156044 | 160725 | 165547 | 156044 | 482316 | 8.5 per 100 inspections |
| sc.defect\_history | 499341 | 514321 | 529750 | 499341 | 1,543,411.67 | 3.2 per defect |
| sc.workplace\_exam | 1,110,764.60 | 1,144,087.54 | 1,178,410.16 | 1,110,764.60 | 3,433,262.30 | One per area per shift worked |
| sc.exam\_condition | 67756.6 | 69789.3 | 71883 | 67756.6 | 209429 | 6.1 per 100 exams |
| Photos of defects | 109231 | 112508 | 115883 | 109231 | 337621 | 0.7 per defect |
| Photos of conditions | 60981 | 62810.4 | 64694.7 | 60981 | 188486 | 0.9 per condition |
| sc.photo\_ref | 170212 | 175318 | 180578 | 170212 | 526107 | Both kinds |
| Part of a table, for partial indexes |   |   |   |   |   |   |
| Defects not closed |   |   |   | 8122.83 | 8617.51 | Defects a day x 19 days, at that year's rate |
| Defects closed |   |   |   | 147921 | 473699 | The rest |
| Share of defects closed |   |   |   | 0.9479 | 0.9821 | Month 36 share is used for the optional columns |
| Answers marked DEF |   |   |   | 156044 | 482316 | No more than the defects, which include walk-ups |
| Tables under 10,000 rows |   |   |   |   |   |   |
| ref.site |   |   |   | 372 | 394.655 | Grows with the fleet |
| ref.equipment\_class |   |   |   | 14 | 14 |   |
| ref.equipment |   |   |   | 6454 | 6847.05 |   |
| ref.work\_area |   |   |   | 3404 | 3611.3 |   |
| ref.checklist |   |   |   | 14 | 42 | Assumes a new version of every checklist each year |
| ref.checklist\_line |   |   |   | 400 | 1200 | Same |
| sec.app\_user |   |   |   | 4300 | 4300 |   |
| sec.user\_site |   |   |   | 6100 | 6100 |   |
| ops.retention\_policy |   |   |   | 3 | 3 |   |
| Total, shown as one line |   |   |   | 21061 | 22512 |   |

**Sheet: Row size**

| Row size |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 28 + the columns rounded up to 8 (8.2). A variable column is its average length + 1, times the share of rows filled. Orange = an assumption, not in the volumes workbook. |   |   |   |   |   |   |
| Column | Type | Average length, bytes | Stored, bytes | Share filled | Bytes per row | Source |
| sc.inspection |   |   |   |   |   |   |
| inspection\_id | bigint |   | 8 | 1 | 8 | Fixed width |
| client\_uuid | uuid |   | 16 | 1 | 16 | Fixed width |
| started\_at | timestamptz |   | 8 | 1 | 8 | Fixed width |
| submitted\_at | timestamptz |   | 8 | 1 | 8 | Fixed width |
| created\_at | timestamptz |   | 8 | 1 | 8 | Fixed width |
| equipment\_id | int |   | 4 | 1 | 4 | Fixed width |
| site\_id | int |   | 4 | 1 | 4 | Fixed width |
| checklist\_id | int |   | 4 | 1 | 4 | Fixed width |
| inspected\_by\_user\_id | int |   | 4 | 1 | 4 | Fixed width |
| shift\_date | date |   | 4 | 1 | 4 | Fixed width |
| shift\_cd | varchar(1) | 1 | 2 | 1 | 2 | Code |
| result\_cd | varchar(6) | 5 | 6 | 1 | 6 | Assumed, PASS 4, REPAIR 6 |
| meter\_reading | numeric(9,1) | 8 | 9 | 1 | 9 | Assumed, all rows filled |
| inspected\_by\_name | varchar(80) | 16 | 17 | 1 | 17 | Pilot column widths, users.full\_name |
| tablet\_tag | varchar(9) | 9 | 10 | 1 | 10 | Assumed, all rows filled |
| notes | text | 61 | 62 | 0.22 | 13.64 | Pilot column widths |
| Columns |   |   |   |   | 125.64 |   |
| Rounded up to 8 |   |   |   |   | 128 |   |
| Row size, bytes |   |   |   |   | 156 |   |
| sc.inspection\_answer |   |   |   |   |   |   |
| inspection\_id | bigint |   | 8 | 1 | 8 | Fixed width |
| checklist\_id | int |   | 4 | 1 | 4 | Fixed width |
| line\_no | smallint |   | 2 | 1 | 2 | Fixed width |
| answer\_cd | varchar(3) | 2 | 3 | 1 | 3 | Code. Nearly all are OK |
| comment | text | 43 | 44 | 0.021 | 0.924 | Pilot column widths |
| Columns |   |   |   |   | 17.924 |   |
| Rounded up to 8 |   |   |   |   | 24 |   |
| Row size, bytes |   |   |   |   | 52 |   |
| sc.defect |   |   |   |   |   |   |
| defect\_id | bigint |   | 8 | 1 | 8 | Fixed width |
| client\_uuid | uuid |   | 16 | 1 | 16 | Fixed width |
| inspection\_id | bigint |   | 8 | 1 | 8 | Upper limit: walk-ups have none |
| reported\_at | timestamptz |   | 8 | 1 | 8 | Fixed width |
| corrected\_at | timestamptz |   | 8 | 0.9821 | 7.8571 | Share closed, Rows sheet |
| created\_at | timestamptz |   | 8 | 1 | 8 | Fixed width |
| updated\_at | timestamptz |   | 8 | 1 | 8 | Fixed width |
| equipment\_id | int |   | 4 | 1 | 4 | Fixed width |
| site\_id | int |   | 4 | 1 | 4 | Fixed width |
| reported\_by\_user\_id | int |   | 4 | 1 | 4 | Fixed width |
| corrected\_by\_user\_id | int |   | 4 | 0.9821 | 3.9285 | Share closed |
| row\_version | int |   | 4 | 1 | 4 | Fixed width |
| checklist\_id | int |   | 4 | 1 | 4 | Upper limit |
| line\_no | smallint |   | 2 | 1 | 2 | Upper limit |
| severity\_cd | varchar(1) | 1 | 2 | 1 | 2 | Code |
| status\_cd | varchar(8) | 6 | 7 | 1 | 7 | Code. Nearly all are CLOSED |
| sap\_order\_no | varchar(12) | 12 | 13 | 1 | 13 | 12 digits. Upper limit: all filled |
| reported\_by\_name | varchar(80) | 16 | 17 | 1 | 17 | Pilot column widths, users.full\_name |
| corrected\_by\_name | varchar(80) | 16 | 17 | 0.9821 | 16.6963 | Pilot column widths, share closed |
| description | text | 72 | 73 | 1 | 73 | Pilot column widths |
| correction | text | 58 | 59 | 0.91 | 53.69 | Pilot column widths |
| Columns |   |   |   |   | 272.172 |   |
| Rounded up to 8 |   |   |   |   | 280 |   |
| Row size, bytes |   |   |   |   | 308 |   |
| sc.defect\_history |   |   |   |   |   |   |
| defect\_id | bigint |   | 8 | 1 | 8 | Fixed width |
| inspection\_id | bigint |   | 8 | 1 | 8 | Upper limit |

… (69 more rows in the original file)

**Sheet: Index size**

| Index size |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Entry = (12 + the key and included columns rounded up to 8) / 0.9 (8.3). A partial index counts only the rows in it. |   |   |   |   |   |   |   |   |   |   |
| Table | Index | Columns | Bytes in columns | Rounded up to 8 | Entry, bytes | Rows, month 12 | Rows, month 36 | GB, month 12 | GB, month 36 | Why it exists |
| sc.inspection | pk\_inspection | inspection\_id | 8 | 8 | 22.2222 | 1,835,810.80 | 5,674,307.60 | 0.038 | 0.1174 | Key |
| sc.inspection | ux\_inspection\_client\_uuid | client\_uuid | 16 | 16 | 31.1111 | 1,835,810.80 | 5,674,307.60 | 0.0532 | 0.1644 | Resends, Q1 |
| sc.inspection | ux\_inspection\_inspection\_checklist | inspection\_id, checklist\_id | 12 | 16 | 31.1111 | 1,835,810.80 | 5,674,307.60 | 0.0532 | 0.1644 | Answers must match the checklist |
| sc.inspection | ix\_inspection\_site\_shift | site\_id, shift\_date, shift\_cd | 10 | 16 | 31.1111 | 1,835,810.80 | 5,674,307.60 | 0.0532 | 0.1644 | Q2, Q8 |
| sc.inspection | ix\_inspection\_equipment\_last | equipment\_id, submitted\_at | 12 | 16 | 31.1111 | 1,835,810.80 | 5,674,307.60 | 0.0532 | 0.1644 | Q3 |
| sc.inspection | ix\_inspection\_shift\_date | shift\_date | 4 | 8 | 22.2222 | 1,835,810.80 | 5,674,307.60 | 0.038 | 0.1174 | Purge, Q10 |
| sc.inspection\_answer | pk\_inspection\_answer | inspection\_id, line\_no | 10 | 16 | 31.1111 | 46,365,005.20 | 143,309,594.57 | 1.3434 | 4.1523 | Key, Q4, purge |
| sc.inspection\_answer | ix\_inspection\_answer\_def | inspection\_id, checklist\_id, line\_no | 14 | 16 | 31.1111 | 156044 | 482316 | 0.0045 | 0.014 | Q10. DEF answers only |
| sc.defect | pk\_defect | defect\_id | 8 | 8 | 22.2222 | 156044 | 482316 | 0.0032 | 0.01 | Key |
| sc.defect | ux\_defect\_client\_uuid | client\_uuid | 16 | 16 | 31.1111 | 156044 | 482316 | 0.0045 | 0.014 | Resends |
| sc.defect | ix\_defect\_open\_site | site\_id, severity\_cd, reported\_at | 14 | 16 | 31.1111 | 8122.83 | 8617.51 | 0.0002 | 0.0002 | Q5. Not closed only |
| sc.defect | ix\_defect\_open\_equipment | equipment\_id | 4 | 8 | 22.2222 | 8122.83 | 8617.51 | 0.0002 | 0.0002 | Q6. Not closed only |
| sc.defect | ix\_defect\_awaiting\_order | reported\_at | 8 | 8 | 22.2222 | 8122.83 | 8617.51 | 0.0002 | 0.0002 | Q9. Upper limit: all not closed |
| sc.defect | ix\_defect\_inspection | inspection\_id | 8 | 8 | 22.2222 | 156044 | 482316 | 0.0032 | 0.01 | Inspection purge. Upper limit |
| sc.defect | ix\_defect\_corrected\_at | corrected\_at | 8 | 8 | 22.2222 | 147921 | 473699 | 0.0031 | 0.0098 | Purge. Closed only |
| sc.defect\_history | pk\_defect\_history | defect\_id, row\_version | 12 | 16 | 31.1111 | 499341 | 1,543,411.67 | 0.0145 | 0.0447 | Key, purge |
| sc.workplace\_exam | pk\_workplace\_exam | workplace\_exam\_id | 8 | 8 | 22.2222 | 1,110,764.60 | 3,433,262.30 | 0.023 | 0.0711 | Key |
| sc.workplace\_exam | ux\_workplace\_exam\_client\_uuid | client\_uuid | 16 | 16 | 31.1111 | 1,110,764.60 | 3,433,262.30 | 0.0322 | 0.0995 | Resends |
| sc.workplace\_exam | ux\_workplace\_exam\_site\_shift\_area | site\_id, shift\_date, shift\_cd, work\_area\_id | 14 | 16 | 31.1111 | 1,110,764.60 | 3,433,262.30 | 0.0322 | 0.0995 | One exam per area per shift, Q7, Q8 |
| sc.workplace\_exam | ix\_workplace\_exam\_shift\_date | shift\_date | 4 | 8 | 22.2222 | 1,110,764.60 | 3,433,262.30 | 0.023 | 0.0711 | Purge |
| sc.exam\_condition | pk\_exam\_condition | exam\_condition\_id | 8 | 8 | 22.2222 | 67756.6 | 209429 | 0.0014 | 0.0043 | Key |
| sc.exam\_condition | ux\_exam\_condition\_client\_uuid | client\_uuid | 16 | 16 | 31.1111 | 67756.6 | 209429 | 0.002 | 0.0061 | Resends |
| sc.exam\_condition | ix\_exam\_condition\_exam | workplace\_exam\_id | 8 | 8 | 22.2222 | 67756.6 | 209429 | 0.0014 | 0.0043 | Q8, purge |
| sc.photo\_ref | pk\_photo\_ref | photo\_ref\_id | 8 | 8 | 22.2222 | 170212 | 526107 | 0.0035 | 0.0109 | Key |
| sc.photo\_ref | ux\_photo\_ref\_object\_key | object\_key | 75 | 80 | 102.222 | 170212 | 526107 | 0.0162 | 0.0501 | Resends |
| sc.photo\_ref | ix\_photo\_ref\_defect | defect\_id | 8 | 8 | 22.2222 | 109231 | 337621 | 0.0023 | 0.007 | Purge. Photos of defects |
| sc.photo\_ref | ix\_photo\_ref\_exam\_condition | exam\_condition\_id | 8 | 8 | 22.2222 | 60981 | 188486 | 0.0013 | 0.0039 | Purge. Photos of conditions |
| Total |   |   |   |   |   |   |   | 1.8041 | 5.5755 |   |

**Sheet: Checks**

| Checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 1. Measured against calculated |   |   |   |   |   |   |   |
| The build was run on PostgreSQL 16 and filled with made-up records at month 36 volume. Table sizes include the free space map and TOAST. Indexes are newly built, so they carry no bloat. |   |   |   |   |   |   |   |
| Table | Rows loaded | Measured table GB | Measured index GB | Measured table bytes a row | Calculated table bytes a row | Measured index bytes a row | Calculated index bytes a row |
| sc.inspection | 5680914 | 0.8592 | 0.7184 | 162.396 | 156 | 135.784 | 168.889 |
| sc.inspection\_answer | 143471746 | 7.1 | 4.2288 | 53.1364 | 52 | 31.6483 | 31.2158 |
| sc.defect | 482763 | 0.1409 | 0.0449 | 313.384 | 308 | 99.8648 | 98.7307 |
| sc.defect\_history | 1545217 | 0.3186 | 0.0454 | 221.389 | 228 | 31.5476 | 31.1111 |
| sc.workplace\_exam | 3439856 | 0.4807 | 0.2968 | 150.049 | 148 | 92.6453 | 106.667 |
| sc.exam\_condition | 209210 | 0.0516 | 0.015 | 264.83 | 252 | 76.9855 | 75.5556 |
| sc.photo\_ref | 526330 | 0.098 | 0.0738 | 199.925 | 188 | 150.556 | 146.667 |
| Total |   | 9.049 | 5.4231 |   |   |   |   |
| Measured tables and indexes, GB | 14.4721 |   |   |   |   |   |   |
| Calculated, GB | 14.4271 |   |   |   |   |   |   |
| Difference | -0.0031 |   |   |   |   |   |   |
| 2. How far the volumes can be wrong before the disk size changes |   |   |   |   |   |   |   |
| Most that fits the disk ordered, GB of tables and indexes | 19.6923 |   |   |   |   |   |   |
| Room above the month 36 figure | 0.365 |   |   |   |   |   |   |
| 3. Inspections a day against the query workload |   |   |   |   |   |   |   |
| Inspections on a day when every unit works | 7871.5 |   |   |   |   |   |   |
| Expected Q1 calls a day, from the query workload | 9500 |   |   |   |   |   |   |
| Q1 calls for each inspection | 1.2069 | Above 1 because tablets resend until they get an answer. The two sources are consistent. |   |   |   |   |   |
| 4. Partitioning, JVM-DBS-014 5.1 |   |   |   |   |   |   |   |
| Largest table at month 36, rows | 143,309,594.57 | Limit 500,000,000 |   |   |   |   |   |
| Largest table at month 36 with indexes, GB | 11.1066 | Limit 100 |   |   |   |   |   |
| Partitioning needed | No |   |   |   |   |   |   |
