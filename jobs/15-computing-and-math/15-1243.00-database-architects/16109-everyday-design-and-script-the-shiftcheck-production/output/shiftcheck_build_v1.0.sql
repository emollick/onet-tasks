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
COMMENT ON COLUMN sc.exam_condition.corrected_by_user_id IS 'Empty if the person is not a ShiftCheck user.';
COMMENT ON COLUMN sc.exam_condition.row_version IS 'Goes up by one on each change. Compare it when updating.';


CREATE TABLE sc.photo_ref (
    photo_ref_id       bigint        GENERATED ALWAYS AS IDENTITY,
    defect_id          bigint,
    exam_condition_id  bigint,
    taken_at           timestamptz   NOT NULL,
    created_at         timestamptz   NOT NULL DEFAULT now(),
    size_bytes         int           NOT NULL,
    sha256             bytea         NOT NULL,
    content_type       varchar(30)   NOT NULL,
    object_key         varchar(74)   NOT NULL,
    CONSTRAINT pk_photo_ref PRIMARY KEY (photo_ref_id),
    CONSTRAINT ux_photo_ref_object_key UNIQUE (object_key),
    CONSTRAINT fk_photo_ref_defect FOREIGN KEY (defect_id)
        REFERENCES sc.defect (defect_id) ON DELETE CASCADE,
    CONSTRAINT fk_photo_ref_exam_condition FOREIGN KEY (exam_condition_id)
        REFERENCES sc.exam_condition (exam_condition_id) ON DELETE CASCADE,
    CONSTRAINT ck_photo_ref_one_parent CHECK (num_nonnulls(defect_id, exam_condition_id) = 1),
    CONSTRAINT ck_photo_ref_size_bytes CHECK (size_bytes > 0),
    CONSTRAINT ck_photo_ref_sha256 CHECK (octet_length(sha256) = 32)
);
COMMENT ON TABLE  sc.photo_ref IS 'Where a photo is in DocStore. It belongs to one defect or one condition and is purged with it. The image is not here.';
COMMENT ON COLUMN sc.photo_ref.object_key IS 'DocStore object key, up to 74 characters.';
COMMENT ON COLUMN sc.photo_ref.sha256 IS 'Hash of the image, as 32 raw bytes.';


-- ============================================================================
-- 6  OPS - RUN CONTROL
--    As given in Appendix A. Do not change: the purge job depends on it.
-- ============================================================================

CREATE TABLE ops.retention_policy (
    schema_name   varchar(63) NOT NULL,
    table_name    varchar(63) NOT NULL,
    date_column   varchar(63) NOT NULL,
    keep_months   int         NOT NULL,
    records_code  varchar(12) NOT NULL,     -- records schedule number
    batch_rows    int         NOT NULL DEFAULT 2000,
    is_enabled    boolean     NOT NULL DEFAULT true,
    CONSTRAINT pk_retention_policy PRIMARY KEY (schema_name, table_name),
    CONSTRAINT ck_retention_policy_months CHECK (keep_months > 0)
);
COMMENT ON TABLE  ops.retention_policy IS 'Tables for the DBA Operations purge job. Parent tables only. Dependent rows go with them.';
COMMENT ON COLUMN ops.retention_policy.date_column IS 'Retention counts from this date. A row where it is null is not deleted.';
COMMENT ON COLUMN ops.retention_policy.records_code IS 'Records schedule number.';


-- ============================================================================
-- 7  FUNCTIONS AND TRIGGERS
-- ============================================================================

-- 7.1  Who is signed in -------------------------------------------------------
-- After a transaction that used SET LOCAL, the setting reads as '' on that
-- connection and not as null. PgBouncer reuses connections, so '' has to count
-- as not set.
CREATE FUNCTION sec.current_user_id() RETURNS int
LANGUAGE sql STABLE PARALLEL SAFE
SET search_path = pg_catalog
AS $$
    SELECT nullif(current_setting('app.user_id', true), '')::int
$$;
COMMENT ON FUNCTION sec.current_user_id() IS 'The user in app.user_id, or null if it is not set.';

CREATE FUNCTION sec.current_site_ids() RETURNS int[]
LANGUAGE sql STABLE PARALLEL SAFE
SET search_path = pg_catalog
AS $$
    SELECT ARRAY(
        SELECT s.site_id
        FROM   sec.app_user u
        JOIN   ref.site s
               ON u.is_all_sites
               OR EXISTS (SELECT 1 FROM sec.user_site us
                          WHERE  us.app_user_id = u.app_user_id
                          AND    us.site_id = s.site_id)
        WHERE  u.app_user_id = sec.current_user_id()
        AND    u.is_active)
$$;
COMMENT ON FUNCTION sec.current_site_ids() IS 'The sites the signed-in user may see. Empty if no user is set. Used by the row-level security policies.';


-- 7.2  updated_at and row_version ---------------------------------------------
CREATE FUNCTION sc.set_updated_at() RETURNS trigger
LANGUAGE plpgsql
SET search_path = pg_catalog
AS $$
BEGIN
    NEW.updated_at := now();
    RETURN NEW;
END
$$;
COMMENT ON FUNCTION sc.set_updated_at() IS 'Stamps updated_at.';

CREATE FUNCTION sc.set_row_version() RETURNS trigger
LANGUAGE plpgsql
SET search_path = pg_catalog
AS $$
BEGIN
    NEW.updated_at  := now();
    NEW.row_version := OLD.row_version + 1;
    RETURN NEW;
END
$$;
COMMENT ON FUNCTION sc.set_row_version() IS 'Stamps updated_at and raises row_version by one.';

CREATE TRIGGER tr_site_updated BEFORE UPDATE ON ref.site
    FOR EACH ROW EXECUTE FUNCTION sc.set_updated_at();
CREATE TRIGGER tr_equipment_updated BEFORE UPDATE ON ref.equipment
    FOR EACH ROW EXECUTE FUNCTION sc.set_updated_at();
CREATE TRIGGER tr_work_area_updated BEFORE UPDATE ON ref.work_area
    FOR EACH ROW EXECUTE FUNCTION sc.set_updated_at();
CREATE TRIGGER tr_app_user_updated BEFORE UPDATE ON sec.app_user
    FOR EACH ROW EXECUTE FUNCTION sc.set_updated_at();
CREATE TRIGGER tr_exam_condition_updated BEFORE UPDATE ON sc.exam_condition
    FOR EACH ROW EXECUTE FUNCTION sc.set_row_version();


-- 7.3  Published checklists do not change (rule 1) ----------------------------
-- Column grants stop the app changing anything but retired_at. These stop it
-- bringing a retired version back, or adding a line to a published one.
CREATE FUNCTION ref.guard_checklist() RETURNS trigger
LANGUAGE plpgsql
SET search_path = pg_catalog
AS $$
BEGIN
    IF OLD.retired_at IS NOT NULL AND NEW.retired_at IS DISTINCT FROM OLD.retired_at THEN
        RAISE EXCEPTION 'Checklist % is retired and cannot be brought back. Publish a new version.',
                        OLD.checklist_id
              USING ERRCODE = 'restrict_violation';
    END IF;
    NEW.updated_at := now();
    RETURN NEW;
END
$$;
COMMENT ON FUNCTION ref.guard_checklist() IS 'Keeps a retired checklist retired. Stamps updated_at.';

CREATE TRIGGER tr_checklist_guard BEFORE UPDATE ON ref.checklist
    FOR EACH ROW EXECUTE FUNCTION ref.guard_checklist();

-- now() is the start of the transaction, so created_at = now() only for a
-- parent that went in with this transaction.
CREATE FUNCTION ref.guard_checklist_line() RETURNS trigger
LANGUAGE plpgsql
SET search_path = pg_catalog
AS $$
BEGIN
    IF EXISTS (SELECT 1
               FROM   new_rows n
               JOIN   ref.checklist c ON c.checklist_id = n.checklist_id
               WHERE  c.created_at <> now()) THEN
        RAISE EXCEPTION 'Lines can only be added in the transaction that publishes the checklist.'
              USING ERRCODE = 'restrict_violation';
    END IF;
    RETURN NULL;
END
$$;
COMMENT ON FUNCTION ref.guard_checklist_line() IS 'Refuses a new line on a checklist that is already published.';

CREATE TRIGGER tr_checklist_line_guard AFTER INSERT ON ref.checklist_line
    REFERENCING NEW TABLE AS new_rows
    FOR EACH STATEMENT EXECUTE FUNCTION ref.guard_checklist_line();


-- 7.4  A submitted inspection does not change (rule 5) ------------------------
-- No account has UPDATE. This stops answers being added later.
CREATE FUNCTION sc.guard_inspection_answer() RETURNS trigger
LANGUAGE plpgsql
SET search_path = pg_catalog
AS $$
BEGIN
    IF EXISTS (SELECT 1
               FROM  (SELECT DISTINCT inspection_id FROM new_rows) n
               JOIN   sc.inspection i ON i.inspection_id = n.inspection_id
               WHERE  i.created_at <> now()) THEN
        RAISE EXCEPTION 'Answers can only be added in the transaction that submits the inspection.'
              USING ERRCODE = 'restrict_violation';
    END IF;
    RETURN NULL;
END
$$;
COMMENT ON FUNCTION sc.guard_inspection_answer() IS 'Refuses an answer to an inspection that is already submitted.';

CREATE TRIGGER tr_inspection_answer_guard AFTER INSERT ON sc.inspection_answer
    REFERENCING NEW TABLE AS new_rows
    FOR EACH STATEMENT EXECUTE FUNCTION sc.guard_inspection_answer();


-- 7.5  Defects: version, fixed values, history (rules 9 and 10) ----------------
CREATE FUNCTION sc.before_defect_update() RETURNS trigger
LANGUAGE plpgsql
SET search_path = pg_catalog
AS $$
BEGIN
    IF NEW.client_uuid <> OLD.client_uuid THEN
        RAISE EXCEPTION 'client_uuid of defect % cannot be changed.', OLD.defect_id
              USING ERRCODE = 'restrict_violation';
    END IF;

    IF OLD.status_cd = 'CLOSED' AND NEW.status_cd = 'CLOSED'
       AND NEW.site_id <> OLD.site_id THEN
        RAISE EXCEPTION 'Defect % is closed and stays with its site.', OLD.defect_id
              USING ERRCODE = 'restrict_violation';
    END IF;

    -- An update that changes nothing is not a change: no new version, no history.
    NEW.updated_at  := OLD.updated_at;
    NEW.row_version := OLD.row_version;
    IF NEW IS DISTINCT FROM OLD THEN
        NEW.updated_at  := now();
        NEW.row_version := OLD.row_version + 1;
    END IF;
    RETURN NEW;
END
$$;
COMMENT ON FUNCTION sc.before_defect_update() IS 'Raises the version when something changed. Refuses a new client_uuid, or a new site on a closed defect.';

CREATE TRIGGER tr_defect_before_update BEFORE UPDATE ON sc.defect
    FOR EACH ROW EXECUTE FUNCTION sc.before_defect_update();

-- SECURITY DEFINER because no account may write to the history table.
-- session_user is the login. current_user would be shiftcheck_owner here.
CREATE FUNCTION sc.write_defect_history() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER
SET search_path = pg_catalog
AS $$
BEGIN
    INSERT INTO sc.defect_history (
        defect_id, row_version, changed_at, changed_by_user_id, changed_by_login,
        inspection_id, equipment_id, site_id, checklist_id, line_no,
        severity_cd, status_cd, sap_order_no,
        reported_at, reported_by_user_id, reported_by_name,
        corrected_at, corrected_by_user_id, corrected_by_name,
        description, correction)
    VALUES (
        OLD.defect_id, OLD.row_version, now(), sec.current_user_id(), session_user,
        OLD.inspection_id, OLD.equipment_id, OLD.site_id, OLD.checklist_id, OLD.line_no,
        OLD.severity_cd, OLD.status_cd, OLD.sap_order_no,
        OLD.reported_at, OLD.reported_by_user_id, OLD.reported_by_name,
        OLD.corrected_at, OLD.corrected_by_user_id, OLD.corrected_by_name,
        OLD.description, OLD.correction);
    RETURN NULL;
END
$$;
COMMENT ON FUNCTION sc.write_defect_history() IS 'Saves the values before the change, when, and who.';

CREATE TRIGGER tr_defect_history AFTER UPDATE ON sc.defect
    FOR EACH ROW WHEN (OLD.row_version <> NEW.row_version)
    EXECUTE FUNCTION sc.write_defect_history();


-- 7.6  Open defects move with the unit (rule 10) ------------------------------
-- Runs with the caller's own rights. The SAP interface may update
-- sc.defect.site_id, and its login goes on the history row. If this were left
-- out and the interface missed the defects, row-level security would hide a
-- tagged-out unit's defects from the site that received it.
CREATE FUNCTION sc.move_open_defects() RETURNS trigger
LANGUAGE plpgsql
SET search_path = pg_catalog
AS $$
BEGIN
    UPDATE sc.defect
    SET    site_id = NEW.site_id
    WHERE  equipment_id = NEW.equipment_id
    AND    status_cd <> 'CLOSED'
    AND    site_id <> NEW.site_id;
    RETURN NULL;
END
$$;
COMMENT ON FUNCTION sc.move_open_defects() IS 'Moves a unit''s open defects to its new site.';

CREATE TRIGGER tr_equipment_move_defects AFTER UPDATE OF site_id ON ref.equipment
    FOR EACH ROW WHEN (OLD.site_id <> NEW.site_id)
    EXECUTE FUNCTION sc.move_open_defects();


-- ============================================================================
-- 8  INDEXES
--    Keys and unique constraints are with the tables. Q numbers are from the
--    query workload of 7 August 2026. Foreign keys to ref and sec have no index
--    because those rows are never deleted (4.4).
-- ============================================================================

-- Unique rule: one version of a class's checklist in force (rule 1).
CREATE UNIQUE INDEX ux_checklist_in_force
    ON ref.checklist (equipment_class_cd) WHERE retired_at IS NULL;

-- Q2: the site's units, joined to its inspections on the shift board.
CREATE INDEX ix_equipment_site ON ref.equipment (site_id);

-- sc.inspection: 3 of 5
-- Q2, and the inspection form of Q8.
CREATE INDEX ix_inspection_site_shift ON sc.inspection (site_id, shift_date, shift_cd);
-- Q3: last inspection on a unit.
CREATE INDEX ix_inspection_equipment_last ON sc.inspection (equipment_id, submitted_at DESC);
-- Purge. Also the month range in Q10.
CREATE INDEX ix_inspection_shift_date ON sc.inspection (shift_date);

-- sc.inspection_answer: 1 of 5
-- Q10. Covers DEF answers only, so it stays small on the largest table.
CREATE INDEX ix_inspection_answer_def
    ON sc.inspection_answer (inspection_id) INCLUDE (checklist_id, line_no)
    WHERE answer_cd = 'DEF';

-- sc.defect: 5 of 5. Another index needs one of these to go (4.2).
-- Q5: open defects at a site, in the order shown.
CREATE INDEX ix_defect_open_site
    ON sc.defect (site_id, severity_cd, reported_at) WHERE status_cd <> 'CLOSED';
-- Q6: open defects on a unit. Also finds the defects to move with a unit.
CREATE INDEX ix_defect_open_equipment
    ON sc.defect (equipment_id) WHERE status_cd <> 'CLOSED';
-- Q9: severity A and B with no SAP order yet.
CREATE INDEX ix_defect_awaiting_order
    ON sc.defect (reported_at)
    WHERE status_cd <> 'CLOSED' AND severity_cd IN ('A', 'B') AND sap_order_no IS NULL;
-- Foreign key with a parent that gets deleted: empties inspection_id at purge.
CREATE INDEX ix_defect_inspection
    ON sc.defect (inspection_id) WHERE inspection_id IS NOT NULL;
-- Purge. Defects that are not closed have no date and are never purged.
CREATE INDEX ix_defect_corrected_at
    ON sc.defect (corrected_at) WHERE corrected_at IS NOT NULL;

-- sc.workplace_exam: 1 of 5. Q7 and Q8 use ux_workplace_exam_site_shift_area.
-- Purge.
CREATE INDEX ix_workplace_exam_shift_date ON sc.workplace_exam (shift_date);

-- sc.exam_condition: 1 of 5
-- Q8, and foreign key with a parent that gets deleted.
CREATE INDEX ix_exam_condition_exam ON sc.exam_condition (workplace_exam_id);

-- sc.photo_ref: 2 of 5
-- Foreign keys with parents that get deleted. Also finds the photos of a record.
CREATE INDEX ix_photo_ref_defect
    ON sc.photo_ref (defect_id) WHERE defect_id IS NOT NULL;
CREATE INDEX ix_photo_ref_exam_condition
    ON sc.photo_ref (exam_condition_id) WHERE exam_condition_id IS NOT NULL;


-- ============================================================================
-- 9  ROW-LEVEL SECURITY
--    The seven tables marked Yes on the Site scope sheet of the access matrix.
--    Policies say which rows. The grants in section 10 say which actions.
--
--    The (SELECT ...) around sec.current_site_ids() makes PostgreSQL work it
--    out once per query and not once per row. Keep it.
--
--    Child tables look up their parent. The parent's own policy applies to that
--    lookup, so a child is visible when its parent is.
-- ============================================================================

ALTER TABLE sc.inspection        ENABLE ROW LEVEL SECURITY;
ALTER TABLE sc.inspection        FORCE  ROW LEVEL SECURITY;
ALTER TABLE sc.inspection_answer ENABLE ROW LEVEL SECURITY;
ALTER TABLE sc.inspection_answer FORCE  ROW LEVEL SECURITY;
ALTER TABLE sc.defect            ENABLE ROW LEVEL SECURITY;
ALTER TABLE sc.defect            FORCE  ROW LEVEL SECURITY;
ALTER TABLE sc.defect_history    ENABLE ROW LEVEL SECURITY;
ALTER TABLE sc.defect_history    FORCE  ROW LEVEL SECURITY;
ALTER TABLE sc.workplace_exam    ENABLE ROW LEVEL SECURITY;
ALTER TABLE sc.workplace_exam    FORCE  ROW LEVEL SECURITY;
ALTER TABLE sc.exam_condition    ENABLE ROW LEVEL SECURITY;
ALTER TABLE sc.exam_condition    FORCE  ROW LEVEL SECURITY;
ALTER TABLE sc.photo_ref         ENABLE ROW LEVEL SECURITY;
ALTER TABLE sc.photo_ref         FORCE  ROW LEVEL SECURITY;

-- 9.1  App: the signed-in user's sites ----------------------------------------
CREATE POLICY pl_inspection_app ON sc.inspection TO shiftcheck_app
    USING      (site_id = ANY ((SELECT sec.current_site_ids())::int[]))
    WITH CHECK (site_id = ANY ((SELECT sec.current_site_ids())::int[]));

CREATE POLICY pl_defect_app ON sc.defect TO shiftcheck_app
    USING      (site_id = ANY ((SELECT sec.current_site_ids())::int[]))
    WITH CHECK (site_id = ANY ((SELECT sec.current_site_ids())::int[]));

CREATE POLICY pl_workplace_exam_app ON sc.workplace_exam TO shiftcheck_app
    USING      (site_id = ANY ((SELECT sec.current_site_ids())::int[]))
    WITH CHECK (site_id = ANY ((SELECT sec.current_site_ids())::int[]));

CREATE POLICY pl_inspection_answer_app ON sc.inspection_answer TO shiftcheck_app
    USING      (EXISTS (SELECT 1 FROM sc.inspection i
                        WHERE  i.inspection_id = inspection_answer.inspection_id))
    WITH CHECK (EXISTS (SELECT 1 FROM sc.inspection i
                        WHERE  i.inspection_id = inspection_answer.inspection_id));

CREATE POLICY pl_exam_condition_app ON sc.exam_condition TO shiftcheck_app
    USING      (EXISTS (SELECT 1 FROM sc.workplace_exam e
                        WHERE  e.workplace_exam_id = exam_condition.workplace_exam_id))
    WITH CHECK (EXISTS (SELECT 1 FROM sc.workplace_exam e
                        WHERE  e.workplace_exam_id = exam_condition.workplace_exam_id));

CREATE POLICY pl_photo_ref_app ON sc.photo_ref TO shiftcheck_app
    USING      (EXISTS (SELECT 1 FROM sc.defect d
                        WHERE  d.defect_id = photo_ref.defect_id)
             OR EXISTS (SELECT 1 FROM sc.exam_condition c
                        WHERE  c.exam_condition_id = photo_ref.exam_condition_id))
    WITH CHECK (EXISTS (SELECT 1 FROM sc.defect d
                        WHERE  d.defect_id = photo_ref.defect_id)
             OR EXISTS (SELECT 1 FROM sc.exam_condition c
                        WHERE  c.exam_condition_id = photo_ref.exam_condition_id));

-- By the site on the history row or its defect. The site that has the unit now
-- sees the whole history. The site it came from still sees its own part.
CREATE POLICY pl_defect_history_app ON sc.defect_history FOR SELECT TO shiftcheck_app
    USING (site_id = ANY ((SELECT sec.current_site_ids())::int[])
           OR EXISTS (SELECT 1 FROM sc.defect d
                      WHERE  d.defect_id = defect_history.defect_id));

-- 9.2  SAP interface: all sites, defects only ---------------------------------
CREATE POLICY pl_defect_sap ON sc.defect TO shiftcheck_sap USING (true) WITH CHECK (true);

-- 9.3  Power BI: all sites ----------------------------------------------------
CREATE POLICY pl_inspection_report        ON sc.inspection        FOR SELECT TO shiftcheck_report USING (true);
CREATE POLICY pl_inspection_answer_report ON sc.inspection_answer FOR SELECT TO shiftcheck_report USING (true);
CREATE POLICY pl_defect_report            ON sc.defect            FOR SELECT TO shiftcheck_report USING (true);
CREATE POLICY pl_defect_history_report    ON sc.defect_history    FOR SELECT TO shiftcheck_report USING (true);
CREATE POLICY pl_workplace_exam_report    ON sc.workplace_exam    FOR SELECT TO shiftcheck_report USING (true);
CREATE POLICY pl_exam_condition_report    ON sc.exam_condition    FOR SELECT TO shiftcheck_report USING (true);
CREATE POLICY pl_photo_ref_report         ON sc.photo_ref         FOR SELECT TO shiftcheck_report USING (true);

-- 9.4  Support: all sites, read only ------------------------------------------
CREATE POLICY pl_inspection_support        ON sc.inspection        FOR SELECT TO shiftcheck_support USING (true);
CREATE POLICY pl_inspection_answer_support ON sc.inspection_answer FOR SELECT TO shiftcheck_support USING (true);
CREATE POLICY pl_defect_support            ON sc.defect            FOR SELECT TO shiftcheck_support USING (true);
CREATE POLICY pl_defect_history_support    ON sc.defect_history    FOR SELECT TO shiftcheck_support USING (true);
CREATE POLICY pl_workplace_exam_support    ON sc.workplace_exam    FOR SELECT TO shiftcheck_support USING (true);
CREATE POLICY pl_exam_condition_support    ON sc.exam_condition    FOR SELECT TO shiftcheck_support USING (true);
CREATE POLICY pl_photo_ref_support         ON sc.photo_ref         FOR SELECT TO shiftcheck_support USING (true);

-- 9.5  Purge job: all sites, the three parent tables --------------------------
-- Rows that fall with a parent are removed by the foreign keys, which row-level
-- security does not stop.
CREATE POLICY pl_inspection_purge     ON sc.inspection     TO shiftcheck_purge USING (true);
CREATE POLICY pl_defect_purge         ON sc.defect         TO shiftcheck_purge USING (true);
CREATE POLICY pl_workplace_exam_purge ON sc.workplace_exam TO shiftcheck_purge USING (true);

-- 9.6  History trigger --------------------------------------------------------
-- It runs as the owner, and FORCE applies to the owner too. Insert only, so the
-- owner still reads no rows.
CREATE POLICY pl_defect_history_write ON sc.defect_history FOR INSERT TO shiftcheck_owner
    WITH CHECK (true);


-- ============================================================================
-- 10  GRANTS - ACCESS MATRIX SEC-REQ-2291
-- ============================================================================

REVOKE ALL ON SCHEMA ref, sec, sc, ops FROM PUBLIC;
REVOKE ALL ON ALL TABLES    IN SCHEMA ref, sec, sc, ops FROM PUBLIC;
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA ref, sec, sc, ops FROM PUBLIC;

-- 10.1  App
GRANT USAGE ON SCHEMA ref, sec, sc TO shiftcheck_app;
GRANT SELECT                 ON ref.site, ref.equipment_class, ref.equipment TO shiftcheck_app;
GRANT SELECT, INSERT, UPDATE ON ref.work_area         TO shiftcheck_app;
GRANT SELECT, INSERT         ON ref.checklist         TO shiftcheck_app;
GRANT UPDATE (retired_at, updated_at) ON ref.checklist TO shiftcheck_app;   -- retire only
GRANT SELECT, INSERT         ON ref.checklist_line    TO shiftcheck_app;
GRANT SELECT                 ON sec.app_user, sec.user_site TO shiftcheck_app;
GRANT SELECT, INSERT         ON sc.inspection         TO shiftcheck_app;
GRANT SELECT, INSERT         ON sc.inspection_answer  TO shiftcheck_app;
GRANT SELECT, INSERT, UPDATE ON sc.defect             TO shiftcheck_app;
GRANT SELECT                 ON sc.defect_history     TO shiftcheck_app;
GRANT SELECT, INSERT         ON sc.workplace_exam     TO shiftcheck_app;
GRANT SELECT, INSERT, UPDATE ON sc.exam_condition     TO shiftcheck_app;
GRANT SELECT, INSERT         ON sc.photo_ref          TO shiftcheck_app;
-- The app's policies call these.
GRANT EXECUTE ON FUNCTION sec.current_user_id(), sec.current_site_ids() TO shiftcheck_app;

-- 10.2  SAP interface
GRANT USAGE ON SCHEMA ref, sc TO shiftcheck_sap;
GRANT SELECT                 ON ref.site, ref.equipment_class TO shiftcheck_sap;
GRANT SELECT, INSERT, UPDATE ON ref.equipment         TO shiftcheck_sap;
GRANT SELECT                 ON sc.defect             TO shiftcheck_sap;
GRANT UPDATE (site_id, sap_order_no, updated_at, row_version) ON sc.defect TO shiftcheck_sap;

-- 10.3  Identity feed
GRANT USAGE ON SCHEMA ref, sec TO shiftcheck_identity;
GRANT SELECT                 ON ref.site              TO shiftcheck_identity;
GRANT SELECT, INSERT, UPDATE ON sec.app_user          TO shiftcheck_identity;
GRANT SELECT, INSERT, DELETE ON sec.user_site         TO shiftcheck_identity;

-- 10.4  Power BI
GRANT USAGE ON SCHEMA ref, sec, sc TO shiftcheck_report;
GRANT SELECT ON ref.site, ref.equipment_class, ref.equipment, ref.work_area,
                ref.checklist, ref.checklist_line, sec.user_site,
                sc.inspection, sc.inspection_answer, sc.defect, sc.defect_history,
                sc.workplace_exam, sc.exam_condition, sc.photo_ref
      TO shiftcheck_report;
-- Not employee_no, email or mobile_phone.
GRANT SELECT (app_user_id, username, display_name, is_all_sites, is_active,
              created_at, updated_at) ON sec.app_user TO shiftcheck_report;

-- 10.5  Purge job
GRANT USAGE ON SCHEMA sc, ops TO shiftcheck_purge;
GRANT SELECT, DELETE ON sc.inspection, sc.defect, sc.workplace_exam TO shiftcheck_purge;
GRANT SELECT         ON ops.retention_policy TO shiftcheck_purge;

-- 10.6  Support
GRANT USAGE ON SCHEMA ref, sec, sc, ops TO shiftcheck_support;
GRANT SELECT ON ref.site, ref.equipment_class, ref.equipment, ref.work_area,
                ref.checklist, ref.checklist_line, sec.user_site,
                sc.inspection, sc.inspection_answer, sc.defect, sc.defect_history,
                sc.workplace_exam, sc.exam_condition, sc.photo_ref,
                ops.retention_policy
      TO shiftcheck_support;
-- Not employee_no, email or mobile_phone.
GRANT SELECT (app_user_id, username, display_name, is_all_sites, is_active,
              created_at, updated_at) ON sec.app_user TO shiftcheck_support;


-- ============================================================================
-- 11  CODE LISTS AND RETENTION ROWS
-- ============================================================================

INSERT INTO ref.equipment_class (equipment_class_cd, class_name) VALUES
    ('HT', 'Haul truck, rigid frame'),
    ('WL', 'Wheel loader'),
    ('EX', 'Excavator'),
    ('DZ', 'Dozer'),
    ('MG', 'Motor grader'),
    ('WT', 'Water truck'),
    ('DR', 'Blasthole drill'),
    ('PC', 'Portable crusher or screen'),
    ('SS', 'Skid steer'),
    ('FL', 'Forklift or telehandler'),
    ('CR', 'Mobile crane'),
    ('ST', 'Service or lube truck'),
    ('RM', 'Railcar mover or locomotive'),
    ('LV', 'Light vehicle');

-- Answers go with the inspection, conditions and their photos with the exam,
-- history and photos with the defect. They are not listed (7.2).
INSERT INTO ops.retention_policy (schema_name, table_name, date_column, keep_months, records_code) VALUES
    ('sc', 'inspection',     'shift_date',   36, 'SAF-210'),
    ('sc', 'workplace_exam', 'shift_date',   36, 'SAF-215'),
    ('sc', 'defect',         'corrected_at', 60, 'MNT-140');


-- ============================================================================
-- 12  DATABASE AND PUBLIC SCHEMA
--     As the DBA again. The database name is looked up, not written here.
-- ============================================================================

RESET ROLE;

REVOKE ALL ON SCHEMA public FROM PUBLIC;

DO $$
BEGIN
    EXECUTE format('REVOKE ALL ON DATABASE %I FROM PUBLIC', current_database());
    EXECUTE format('GRANT CONNECT ON DATABASE %I TO shiftcheck_app, shiftcheck_sap, '
                   'shiftcheck_identity, shiftcheck_report, shiftcheck_purge, '
                   'shiftcheck_support', current_database());
END
$$;

COMMIT;

\echo 'ShiftCheck 1.0 build complete.'
