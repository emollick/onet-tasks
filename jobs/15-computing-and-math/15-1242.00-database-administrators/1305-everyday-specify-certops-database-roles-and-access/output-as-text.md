# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## certops\_access.sql

[Open the file](output/certops_access.sql) · SQL code, 104 KB

```
-- =====================================================================================
-- CertOps access script: database certops on pgprod02 (PostgreSQL 16)
-- Carries out certops_access_specification.xlsx under DS-07 rev. 4. File the two together.
--
-- Run as a superuser, in psql, connected to certops:
--     psql -X -d certops -f certops_access.sql
--
-- Safe to run again. Sections 1 to 7 are one transaction: any error rolls all of it back.
-- Each run clears the privileges and memberships of the certops_ roles and grants them
-- afresh, so a second run ends where the first did. Anything granted by hand to a login or
-- to PUBLIC that this script does not clear is reported as a FAIL in section 8.
--
-- Dated changes. The script sets access as it should stand on the date in as_of, which is
-- go-live (2026-02-02) unless you say otherwise. Run it again on these two days:
--     2026-02-17   psql -X -d certops -v as_of=2026-02-17 -f certops_access.sql
--                  creates e1291, who starts that day
--     2026-03-09   psql -X -d certops -v as_of=2026-03-09 -f certops_access.sql
--                  ends e1187's cover of accommodations and lets e1118 sign on again
-- From then on keep passing the latest as_of, or change the default below.
--
-- It sets no passwords. It does not touch roles or memberships for other databases.
-- Logins are shared by the whole cluster, so the login settings in section 6 also apply to
-- anyone here who uses AMS or LMS, from the moment this is run.
--
-- Sections: 1 roles   2 PUBLIC   3 access roles   4 objects created later
--           5 job roles   6 logins   7 who holds which job role   8 checks (read only)
-- =====================================================================================

\set ON_ERROR_STOP on
\set QUIET on
\pset pager off
\pset footer off
\if :{?as_of}
\else
  \set as_of 2026-02-02
\endif

SET client_min_messages = warning;
SET search_path = pg_catalog, pg_temp;
SET timezone = 'America/New_York';

SELECT :'as_of'::date >= DATE '2026-02-17' AS e1291_started,
       :'as_of'::date <  DATE '2026-03-09' AS e1118_on_leave \gset

-- Stop here if this is the wrong place to run it.
DO $$
DECLARE missing text;
BEGIN
  IF current_database() <> 'certops' THEN
    RAISE EXCEPTION 'Connected to %, not certops', current_database();
  END IF;
  IF current_setting('server_version_num')::int < 160000 THEN
    RAISE EXCEPTION 'Needs PostgreSQL 16 or later for the membership options';
  END IF;
  IF NOT (SELECT rolsuper FROM pg_roles WHERE rolname = current_user) THEN
    RAISE EXCEPTION '% is not a superuser', current_user;
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'certops_owner' AND NOT rolcanlogin) THEN
    RAISE EXCEPTION 'certops_owner is missing or can log in';
  END IF;
  SELECT string_agg(s, ', ') INTO missing
    FROM unnest(ARRAY['candidate','eligibility','itembank','testing','scoring','credential',
                      'finance','conduct','reporting','ref','audit']) s
   WHERE to_regnamespace(s) IS NULL;
  IF missing IS NOT NULL THEN
    RAISE EXCEPTION 'Segments not in this database: %', missing;
  END IF;
END $$;

-- The cluster as it was before this run, for the checks in section 8.
DROP TABLE IF EXISTS pg_temp.before_role, pg_temp.before_member;
CREATE TEMP TABLE before_role AS
  SELECT rolname, rolcanlogin, rolinherit, rolsuper, rolcreatedb, rolcreaterole,
         rolreplication, rolconnlimit, rolvaliduntil FROM pg_roles;
CREATE TEMP TABLE before_member AS
  SELECT roleid::regrole::text AS role, member::regrole::text AS member,
         inherit_option, set_option, admin_option
    FROM pg_auth_members
   WHERE roleid::regrole::text NOT LIKE 'certops\_%';

BEGIN;

-- =====================================================================================
-- 1. Roles
-- =====================================================================================

-- Access roles (hold the privileges) and job roles. All NOLOGIN.
SELECT format('CREATE ROLE %I NOLOGIN', r)
  FROM unnest(ARRAY[
    'certops_candidate_read', 'certops_candidate_contrib', 'certops_candidate_maint',
    'certops_candidate_accommodation_read', 'certops_candidate_accommodation_contrib',
    'certops_candidate_accommodation_maint', 'certops_candidate_identity_read',
    'certops_candidate_identity_contrib', 'certops_candidate_name_change_contrib',
    'certops_candidate_person_address_read', 'certops_eligibility_read', 'certops_eligibility_contrib',
    'certops_eligibility_maint', 'certops_eligibility_authorization_read', 'certops_itembank_read',
    'certops_itembank_contrib', 'certops_itembank_maint', 'certops_itembank_keys_read',
    'certops_itembank_keys_contrib', 'certops_itembank_item_stat_contrib', 'certops_testing_read',
    'certops_testing_contrib', 'certops_testing_maint', 'certops_testing_booking_read',
    'certops_testing_booking_contrib', 'certops_testing_irregularity_read',
    'certops_testing_irregularity_contrib', 'certops_scoring_read', 'certops_scoring_contrib',
    'certops_scoring_maint', 'certops_scoring_form_analysis_read', 'certops_scoring_score_hold_contrib',
    'certops_scoring_score_result_read', 'certops_credential_read', 'certops_credential_contrib',
    'certops_credential_maint', 'certops_credential_public_registry_read',
    'certops_credential_renewal_read', 'certops_credential_status_history_contrib',
    'certops_finance_read', 'certops_finance_payment_token_read',
    'certops_finance_payment_token_contrib', 'certops_finance_fee_schedule_maint',
    'certops_finance_gl_read', 'certops_finance_invoice_payment_read',
    'certops_finance_invoice_payment_contrib', 'certops_finance_refund_contrib', 'certops_conduct_read',
    'certops_conduct_contrib', 'certops_conduct_maint', 'certops_conduct_counsel_contrib',
    'certops_conduct_complaint_contrib', 'certops_conduct_sanction_read', 'certops_reporting_read',
    'certops_ref_read', 'certops_ref_maint', 'certops_audit_read', 'certops_audit_change_log_read',
    'certops_job_cs_rep', 'certops_job_cs_supervisor', 'certops_job_accommodations',
    'certops_job_cs_director', 'certops_job_eligibility_reviewer', 'certops_job_eligibility_lead',
    'certops_job_test_development', 'certops_job_item_bank_admin', 'certops_job_copy_editor',
    'certops_job_exam_dev_director', 'certops_job_psychometrician', 'certops_job_psychometrician_lead',
    'certops_job_psychometrician_contract', 'certops_job_test_admin_coordinator',
    'certops_job_test_admin_manager', 'certops_job_test_security',
    'certops_job_credentialing_specialist', 'certops_job_credentialing_manager',
    'certops_job_ar_specialist', 'certops_job_staff_accountant', 'certops_job_controller',
    'certops_job_conduct_investigator', 'certops_job_conduct_paralegal', 'certops_job_general_counsel',
    'certops_job_compliance_analyst', 'certops_job_dba', 'certops_job_app_support',
    'certops_job_reporting_analyst', 'certops_job_data_services_manager',
    'certops_job_svc_portal', 'certops_job_svc_sched_feed', 'certops_job_svc_gl_export',
    'certops_job_svc_registry_web', 'certops_job_svc_bi', 'certops_job_svc_backup'
  ]) r
 WHERE to_regrole(r) IS NULL \gexec

SELECT format('ALTER ROLE %I NOLOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION', rolname)
  FROM pg_roles
 WHERE rolname LIKE 'certops\_%' AND rolname <> 'certops_owner' \gexec

-- Clear memberships in the certops_ roles. Sections 5 and 7 grant them again.
SELECT format('REVOKE %s FROM %s GRANTED BY %s', roleid::regrole, member::regrole, grantor::regrole)
  FROM pg_auth_members
 WHERE roleid::regrole::text LIKE 'certops\_%' AND roleid <> 'certops_owner'::regrole \gexec

-- Clear their privileges too. Sections 3 and 5 grant them again.
WITH r AS (
  SELECT string_agg(quote_ident(rolname), ', ') AS roles FROM pg_roles
   WHERE rolname LIKE 'certops\_%' AND rolname <> 'certops_owner'
)
SELECT format('REVOKE ALL ON SCHEMA %I FROM %s', s, roles),
       format('REVOKE ALL ON ALL TABLES IN SCHEMA %I FROM %s', s, roles),
       format('REVOKE ALL ON ALL SEQUENCES IN SCHEMA %I FROM %s', s, roles),
       format('REVOKE ALL ON ALL ROUTINES IN SCHEMA %I FROM %s', s, roles)
  FROM r, unnest(ARRAY['candidate','eligibility','itembank','testing','scoring','credential',
                       'finance','conduct','reporting','ref','audit']) s
UNION ALL
SELECT format('REVOKE ALL ON DATABASE certops FROM %s', roles), null, null, null FROM r \gexec

-- =====================================================================================
-- 2. PUBLIC holds nothing (DS-07 section 7)
-- =====================================================================================

REVOKE ALL ON DATABASE certops FROM PUBLIC;
REVOKE ALL ON SCHEMA public FROM PUBLIC;
REVOKE ALL ON SCHEMA candidate, eligibility, itembank, testing, scoring, credential, finance, conduct, reporting, ref, audit FROM PUBLIC;
REVOKE ALL ON ALL TABLES    IN SCHEMA candidate, eligibility, itembank, testing, scoring, credential, finance, conduct, reporting, ref, audit FROM PUBLIC;
REVOKE ALL ON ALL SEQUENCES IN SCHEMA candidate, eligibility, itembank, testing, scoring, credential, finance, conduct, reporting, ref, audit FROM PUBLIC;
REVOKE ALL ON ALL ROUTINES  IN SCHEMA candidate, eligibility, itembank, testing, scoring, credential, finance, conduct, reporting, ref, audit FROM PUBLIC;

-- =====================================================================================
-- 3. Access roles, by segment
--    read = SELECT.  contrib = read + INSERT, UPDATE + the numbering sequences.
--    maint = contrib + DELETE.
--    Where a table has restricted columns, the remaining columns are granted by name.
-- =====================================================================================

-- ---- candidate : Ashley Perez (e1012) -------------------------------------------------
-- Restricted set identity: person.date_of_birth, person.ssn_last4, identity_document (whole table)
-- Restricted set accommodation: accommodation_request (whole table), accommodation_document (whole table)
GRANT USAGE ON SCHEMA candidate TO
    certops_candidate_read, certops_candidate_contrib, certops_candidate_maint,
    certops_candidate_accommodation_read, certops_candidate_accommodation_contrib,
    certops_candidate_accommodation_maint, certops_candidate_identity_read,
    certops_candidate_identity_contrib, certops_candidate_name_change_contrib,
    certops_candidate_person_address_read;

-- certops_candidate_read: whole segment, less the restricted sets
GRANT SELECT ON candidate.address, candidate.contact_log, candidate.name_change TO certops_candidate_read;
GRANT SELECT (person_id, candidate_no, last_name, first_name, middle_name, email, phone, employer_name,
              portal_user_id, status_code, created_at, updated_at)
   ON candidate.person TO certops_candidate_read;

-- certops_candidate_contrib: whole segment, less the restricted sets
GRANT SELECT, INSERT, UPDATE ON
    candidate.address, candidate.contact_log, candidate.name_change
    TO certops_candidate_contrib;
GRANT SELECT (person_id, candidate_no, last_name, first_name, middle_name, email, phone, employer_name,
              portal_user_id, status_code, created_at, updated_at),
      INSERT (person_id, candidate_no, last_name, first_name, middle_name, email, phone, employer_name,
              portal_user_id, status_code, created_at, updated_at),
      UPDATE (person_id, candidate_no, last_name, first_name, middle_name, email, phone, employer_name,
              portal_user_id, status_code, created_at, updated_at)
   ON candidate.person TO certops_candidate_contrib;
GRANT USAGE ON SEQUENCE
    candidate.address_address_id_seq, candidate.contact_log_contact_id_seq,
    candidate.name_change_name_change_id_seq, candidate.candidate_no_seq, candidate.person_person_id_seq
    TO certops_candidate_contrib;

-- certops_candidate_maint: whole segment, less the restricted sets
GRANT SELECT, INSERT, UPDATE ON
    candidate.address, candidate.contact_log, candidate.name_change
    TO certops_candidate_maint;
GRANT SELECT (person_id, candidate_no, last_name, first_name, middle_name, email, phone, employer_name,
              portal_user_id, status_code, created_at, updated_at),
      INSERT (person_id, candidate_no, last_name, first_name, middle_name, email, phone, employer_name,
              portal_user_id, status_code, created_at, updated_at),
      UPDATE (person_id, candidate_no, last_name, first_name, middle_name, email, phone, employer_name,
              portal_user_id, status_code, created_at, updated_at)
   ON candidate.person TO certops_candidate_maint;
GRANT DELETE ON
    candidate.address, candidate.contact_log, candidate.name_change, candidate.person
    TO certops_candidate_maint;
GRANT USAGE ON SEQUENCE
    candidate.address_address_id_seq, candidate.contact_log_contact_id_seq,
    candidate.name_change_name_change_id_seq, candidate.candidate_no_seq, candidate.person_person_id_seq
    TO certops_candidate_maint;

-- certops_candidate_accommodation_read: restricted set accommodation
GRANT SELECT ON
    candidate.accommodation_request, candidate.accommodation_document
    TO certops_candidate_accommodation_read;

-- certops_candidate_accommodation_contrib: restricted set accommodation
GRANT SELECT, INSERT, UPDATE ON
    candidate.accommodation_request, candidate.accommodation_document
    TO certops_candidate_accommodation_contrib;
GRANT USAGE ON SEQUENCE
    candidate.accommodation_request_request_id_seq, candidate.accommodation_document_document_id_seq
    TO certops_candidate_accommodation_contrib;

-- certops_candidate_accommodation_maint: restricted set accommodation
GRANT SELECT, INSERT, UPDATE ON
    candidate.accommodation_request, candidate.accommodation_document
    TO certops_candidate_accommodation_maint;
GRANT DELETE ON
    candidate.accommodation_request, candidate.accommodation_document
    TO certops_candidate_accommodation_maint;
GRANT USAGE ON SEQUENCE
    candidate.accommodation_request_request_id_seq, candidate.accommodation_document_document_id_seq
    TO certops_candidate_accommodation_maint;

-- certops_candidate_identity_read: restricted set identity
GRANT SELECT ON candidate.identity_document TO certops_candidate_identity_read;
GRANT SELECT (date_of_birth, ssn_last4) ON candidate.person TO certops_candidate_identity_read;

-- certops_candidate_identity_contrib: restricted set identity
GRANT SELECT, INSERT, UPDATE ON candidate.identity_document TO certops_candidate_identity_contrib;
GRANT SELECT (date_of_birth, ssn_last4), INSERT (date_of_birth, ssn_last4), UPDATE (date_of_birth, ssn_last4) ON candidate.person TO certops_candidate_identity_contrib;
GRANT USAGE ON SEQUENCE candidate.identity_document_document_id_seq TO certops_candidate_identity_contrib;

-- certops_candidate_name_change_contrib: part of the segment
GRANT SELECT, INSERT, UPDATE ON candidate.name_change TO certops_candidate_name_change_contrib;
GRANT USAGE ON SEQUENCE candidate.name_change_name_change_id_seq TO certops_candidate_name_change_contrib;

-- certops_candidate_person_address_read: part of the segment
GRANT SELECT ON candidate.address TO certops_candidate_person_address_read;
GRANT SELECT (person_id, candidate_no, last_name, first_name, middle_name, email, phone, employer_name,
              portal_user_id, status_code, created_at, updated_at)
   ON candidate.person TO certops_candidate_person_address_read;

-- ---- eligibility : Curtis Holmes (e1031) ----------------------------------------------
GRANT USAGE ON SCHEMA eligibility TO
    certops_eligibility_read, certops_eligibility_contrib, certops_eligibility_maint,
    certops_eligibility_authorization_read;

-- certops_eligibility_read: whole segment
GRANT SELECT ON
    eligibility.application, eligibility.audit_selection, eligibility.education_record,
    eligibility.eligibility_review, eligibility.exam_authorization, eligibility.work_experience
    TO certops_eligibility_read;

-- certops_eligibility_contrib: whole segment
GRANT SELECT, INSERT, UPDATE ON
    eligibility.application, eligibility.audit_selection, eligibility.education_record,
    eligibility.eligibility_review, eligibility.exam_authorization, eligibility.work_experience
    TO certops_eligibility_contrib;
GRANT USAGE ON SEQUENCE
    eligibility.application_application_id_seq, eligibility.application_no_seq,
    eligibility.audit_selection_selection_id_seq, eligibility.education_record_education_id_seq,
    eligibility.eligibility_review_review_id_seq, eligibility.exam_authorization_authorization_id_seq,
    eligibility.work_experience_experience_id_seq
    TO certops_eligibility_contrib;

-- certops_eligibility_maint: whole segment
GRANT SELECT, INSERT, UPDATE ON
    eligibility.application, eligibility.audit_selection, eligibility.education_record,
    eligibility.eligibility_review, eligibility.exam_authorization, eligibility.work_experience
    TO certops_eligibility_maint;
GRANT DELETE ON
    eligibility.application, eligibility.audit_selection, eligibility.education_record,
    eligibility.eligibility_review, eligibility.exam_authorization, eligibility.work_experience
    TO certops_eligibility_maint;
GRANT USAGE ON SEQUENCE
    eligibility.application_application_id_seq, eligibility.application_no_seq,
    eligibility.audit_selection_selection_id_seq, eligibility.education_record_education_id_seq,
    eligibility.eligibility_review_review_id_seq, eligibility.exam_authorization_authorization_id_seq,
    eligibility.work_experience_experience_id_seq
    TO certops_eligibility_maint;

-- certops_eligibility_authorization_read: part of the segment
GRANT SELECT ON eligibility.exam_authorization TO certops_eligibility_authorization_read;

-- ---- itembank : Vikram Moretti (e1019) ------------------------------------------------
-- Restricted set keys: item.key_rationale, item_option.is_key
GRANT USAGE ON SCHEMA itembank TO
    certops_itembank_read, certops_itembank_contrib, certops_itembank_maint, certops_itembank_keys_read,
    certops_itembank_keys_contrib, certops_itembank_item_stat_contrib;

-- certops_itembank_read: whole segment, less the restricted set
GRANT SELECT ON
    itembank.blueprint, itembank.form, itembank.form_item, itembank.item_review, itembank.item_stat,
    itembank.reference_source
    TO certops_itembank_read;
GRANT SELECT (item_id, item_no, blueprint_id, reference_id, stem, status_code, exposure_count)
   ON itembank.item TO certops_itembank_read;
GRANT SELECT (option_id, item_id, option_label, option_text)
   ON itembank.item_option TO certops_itembank_read;

-- certops_itembank_contrib: whole segment, less the restricted set
GRANT SELECT, INSERT, UPDATE ON
    itembank.blueprint, itembank.form, itembank.form_item, itembank.item_review, itembank.item_stat,
    itembank.reference_source
    TO certops_itembank_contrib;
GRANT SELECT (item_id, item_no, blueprint_id, reference_id, stem, status_code, exposure_count),
      INSERT (item_id, item_no, blueprint_id, reference_id, stem, status_code, exposure_count),
      UPDATE (item_id, item_no, blueprint_id, reference_id, stem, status_code, exposure_count)
   ON itembank.item TO certops_itembank_contrib;
GRANT SELECT (option_id, item_id, option_label, option_text),
      INSERT (option_id, item_id, option_label, option_text),
      UPDATE (option_id, item_id, option_label, option_text)
   ON itembank.item_option TO certops_itembank_contrib;
GRANT USAGE ON SEQUENCE
    itembank.blueprint_blueprint_id_seq, itembank.form_form_id_seq, itembank.item_item_id_seq,
    itembank.item_no_seq, itembank.item_option_option_id_seq, itembank.item_review_review_id_seq,
    itembank.item_stat_stat_id_seq, itembank.reference_source_reference_id_seq
    TO certops_itembank_contrib;

-- certops_itembank_maint: whole segment, less the restricted set
GRANT SELECT, INSERT, UPDATE ON
    itembank.blueprint, itembank.form, itembank.form_item, itembank.item_review, itembank.item_stat,
    itembank.reference_source
    TO certops_itembank_maint;
GRANT SELECT (item_id, item_no, blueprint_id, reference_id, stem, status_code, exposure_count),
      INSERT (item_id, item_no, blueprint_id, reference_id, stem, status_code, exposure_count),
      UPDATE (item_id, item_no, blueprint_id, reference_id, stem, status_code, exposure_count)
   ON itembank.item TO certops_itembank_maint;
GRANT SELECT (option_id, item_id, option_label, option_text),
      INSERT (option_id, item_id, option_label, option_text),
      UPDATE (option_id, item_id, option_label, option_text)
   ON itembank.item_option TO certops_itembank_maint;
GRANT DELETE ON
    itembank.blueprint, itembank.form, itembank.form_item, itembank.item, itembank.item_option,
    itembank.item_review, itembank.item_stat, itembank.reference_source
    TO certops_itembank_maint;
GRANT USAGE ON SEQUENCE
    itembank.blueprint_blueprint_id_seq, itembank.form_form_id_seq, itembank.item_item_id_seq,
    itembank.item_no_seq, itembank.item_option_option_id_seq, itembank.item_review_review_id_seq,
    itembank.item_stat_stat_id_seq, itembank.reference_source_reference_id_seq
    TO certops_itembank_maint;

-- certops_itembank_keys_read: restricted set keys
GRANT SELECT (key_rationale) ON itembank.item TO certops_itembank_keys_read;
GRANT SELECT (is_key) ON itembank.item_option TO certops_itembank_keys_read;

-- certops_itembank_keys_contrib: restricted set keys
GRANT SELECT (key_rationale), INSERT (key_rationale), UPDATE (key_rationale) ON itembank.item TO certops_itembank_keys_contrib;
GRANT SELECT (is_key), INSERT (is_key), UPDATE (is_key) ON itembank.item_option TO certops_itembank_keys_contrib;

-- certops_itembank_item_stat_contrib: part of the segment
GRANT SELECT, INSERT, UPDATE ON itembank.item_stat TO certops_itembank_item_stat_contrib;
GRANT USAGE ON SEQUENCE itembank.item_stat_stat_id_seq TO certops_itembank_item_stat_contrib;

-- ---- testing : Sergio Romero (e1027) --------------------------------------------------
GRANT USAGE ON SCHEMA testing TO
    certops_testing_read, certops_testing_contrib, certops_testing_maint, certops_testing_booking_read,
    certops_testing_booking_contrib, certops_testing_irregularity_read,
    certops_testing_irregularity_contrib;

-- certops_testing_read: whole segment
GRANT SELECT ON
    testing.appointment, testing.exam_session, testing.irregularity, testing.response,
    testing.test_center, testing.vendor_load
    TO certops_testing_read;

-- certops_testing_contrib: whole segment
GRANT SELECT, INSERT, UPDATE ON
    testing.appointment, testing.exam_session, testing.irregularity, testing.response,
    testing.test_center, testing.vendor_load
    TO certops_testing_contrib;
GRANT USAGE ON SEQUENCE
    testing.appointment_appointment_id_seq, testing.exam_session_session_id_seq,
    testing.irregularity_irregularity_id_seq, testing.irregularity_no_seq,
    testing.test_center_center_id_seq, testing.vendor_load_load_id_seq
    TO certops_testing_contrib;

-- certops_testing_maint: whole segment
GRANT SELECT, INSERT, UPDATE ON
    testing.appointment, testing.exam_session, testing.irregularity, testing.response,
    testing.test_center, testing.vendor_load
    TO certops_testing_maint;
GRANT DELETE ON
    testing.appointment, testing.exam_session, testing.irregularity, testing.response,
    testing.test_center, testing.vendor_load
    TO certops_testing_maint;
GRANT USAGE ON SEQUENCE
    testing.appointment_appointment_id_seq, testing.exam_session_session_id_seq,
    testing.irregularity_irregularity_id_seq, testing.irregularity_no_seq,
    testing.test_center_center_id_seq, testing.vendor_load_load_id_seq
    TO certops_testing_maint;

-- certops_testing_booking_read: part of the segment
GRANT SELECT ON testing.test_center, testing.appointment TO certops_testing_booking_read;

-- certops_testing_booking_contrib: part of the segment
GRANT SELECT, INSERT, UPDATE ON testing.test_center, testing.appointment TO certops_testing_booking_contrib;
GRANT USAGE ON SEQUENCE
    testing.test_center_center_id_seq, testing.appointment_appointment_id_seq
    TO certops_testing_booking_contrib;

-- certops_testing_irregularity_read: part of the segment
GRANT SELECT ON testing.irregularity TO certops_testing_irregularity_read;

-- certops_testing_irregularity_contrib: part of the segment
GRANT SELECT, INSERT, UPDATE ON testing.irregularity TO certops_testing_irregularity_contrib;
GRANT USAGE ON SEQUENCE
    testing.irregularity_irregularity_id_seq, testing.irregularity_no_seq
    TO certops_testing_irregularity_contrib;

-- ---- scoring : Dmitri Smith (e1045) ---------------------------------------------------
GRANT USAGE ON SCHEMA scoring TO
    certops_scoring_read, certops_scoring_contrib, certops_scoring_maint,
    certops_scoring_form_analysis_read, certops_scoring_score_hold_contrib,
    certops_scoring_score_result_read;

-- certops_scoring_read: whole segment
GRANT SELECT ON
    scoring.cut_score, scoring.equating_run, scoring.form_analysis, scoring.score_hold,
    scoring.score_result
    TO certops_scoring_read;

-- certops_scoring_contrib: whole segment
GRANT SELECT, INSERT, UPDATE ON
    scoring.cut_score, scoring.equating_run, scoring.form_analysis, scoring.score_hold,
    scoring.score_result
    TO certops_scoring_contrib;
GRANT USAGE ON SEQUENCE
    scoring.cut_score_cut_id_seq, scoring.equating_run_run_id_seq,
    scoring.form_analysis_analysis_id_seq, scoring.score_hold_hold_id_seq,
    scoring.score_result_result_id_seq
    TO certops_scoring_contrib;

-- certops_scoring_maint: whole segment
GRANT SELECT, INSERT, UPDATE ON
    scoring.cut_score, scoring.equating_run, scoring.form_analysis, scoring.score_hold,
    scoring.score_result
    TO certops_scoring_maint;
GRANT DELETE ON
    scoring.cut_score, scoring.equating_run, scoring.form_analysis, scoring.score_hold,
    scoring.score_result
    TO certops_scoring_maint;
GRANT USAGE ON SEQUENCE
    scoring.cut_score_cut_id_seq, scoring.equating_run_run_id_seq,
    scoring.form_analysis_analysis_id_seq, scoring.score_hold_hold_id_seq,
    scoring.score_result_result_id_seq
    TO certops_scoring_maint;

-- certops_scoring_form_analysis_read: part of the segment
GRANT SELECT ON scoring.form_analysis TO certops_scoring_form_analysis_read;

-- certops_scoring_score_hold_contrib: part of the segment
GRANT SELECT, INSERT, UPDATE ON scoring.score_hold TO certops_scoring_score_hold_contrib;
GRANT USAGE ON SEQUENCE scoring.score_hold_hold_id_seq TO certops_scoring_score_hold_contrib;

-- certops_scoring_score_result_read: part of the segment
GRANT SELECT ON scoring.score_result TO certops_scoring_score_result_read;

-- ---- credential : Christina Soto (e1052) ----------------------------------------------
GRANT USAGE ON SCHEMA credential TO
    certops_credential_read, certops_credential_contrib, certops_credential_maint,
    certops_credential_public_registry_read, certops_credential_renewal_read,
    certops_credential_status_history_contrib;

-- certops_credential_read: whole segment
GRANT SELECT ON
    credential.ce_credit, credential.certificate, credential.renewal, credential.status_history,
    credential.public_registry
    TO certops_credential_read;

-- certops_credential_contrib: whole segment
GRANT SELECT, INSERT, UPDATE ON
    credential.ce_credit, credential.certificate, credential.renewal, credential.status_history
    TO certops_credential_contrib;
GRANT SELECT ON credential.public_registry TO certops_credential_contrib;
GRANT USAGE ON SEQUENCE
    credential.ce_credit_credit_id_seq, credential.certificate_certificate_id_seq,
    credential.certificate_no_seq, credential.renewal_renewal_id_seq,
    credential.status_history_history_id_seq
    TO certops_credential_contrib;

-- certops_credential_maint: whole segment
GRANT SELECT, INSERT, UPDATE ON
    credential.ce_credit, credential.certificate, credential.renewal, credential.status_history
    TO certops_credential_maint;
GRANT SELECT ON credential.public_registry TO certops_credential_maint;
GRANT DELETE ON
    credential.ce_credit, credential.certificate, credential.renewal, credential.status_history
    TO certops_credential_maint;
GRANT USAGE ON SEQUENCE
    credential.ce_credit_credit_id_seq, credential.certificate_certificate_id_seq,
    credential.certificate_no_seq, credential.renewal_renewal_id_seq,
    credential.status_history_history_id_seq
    TO certops_credential_maint;

-- certops_credential_public_registry_read: part of the segment
GRANT SELECT ON credential.public_registry TO certops_credential_public_registry_read;

-- certops_credential_renewal_read: part of the segment
GRANT SELECT ON credential.renewal TO certops_credential_renewal_read;

-- certops_credential_status_history_contrib: part of the segment
GRANT SELECT, INSERT, UPDATE ON credential.status_history TO certops_credential_status_history_contrib;
GRANT USAGE ON SEQUENCE credential.status_history_history_id_seq TO certops_credential_status_history_contrib;

-- ---- finance : Matthew Garrett (e1038) ------------------------------------------------
-- Restricted set payment_token: payment.processor_token, payment.bank_last4
GRANT USAGE ON SCHEMA finance TO
    certops_finance_read, certops_finance_payment_token_read, certops_finance_payment_token_contrib,
    certops_finance_fee_schedule_maint, certops_finance_gl_read, certops_finance_invoice_payment_read,
    certops_finance_invoice_payment_contrib, certops_finance_refund_contrib;

-- certops_finance_read: whole segment, less the restricted set
GRANT SELECT ON
    finance.fee_schedule, finance.gl_batch, finance.gl_line, finance.invoice, finance.refund
    TO certops_finance_read;
GRANT SELECT (payment_id, receipt_no, invoice_id, paid_on, method, amount)
   ON finance.payment TO certops_finance_read;

-- certops_finance_payment_token_read: restricted set payment_token
GRANT SELECT (processor_token, bank_last4) ON finance.payment TO certops_finance_payment_token_read;

-- certops_finance_payment_token_contrib: restricted set payment_token
GRANT SELECT (processor_token, bank_last4), INSERT (processor_token, bank_last4), UPDATE (processor_token, bank_last4) ON finance.payment TO certops_finance_payment_token_contrib;

-- certops_finance_fee_schedule_maint: part of the segment
GRANT SELECT, INSERT, UPDATE ON finance.fee_schedule TO certops_finance_fee_schedule_maint;
GRANT DELETE ON finance.fee_schedule TO certops_finance_fee_schedule_maint;

-- certops_finance_gl_read: part of the segment
GRANT SELECT ON finance.gl_batch, finance.gl_line TO certops_finance_gl_read;

-- certops_finance_invoice_payment_read: part of the segment
GRANT SELECT ON finance.invoice TO certops_finance_invoice_payment_read;
GRANT SELECT (payment_id, receipt_no, invoice_id, paid_on, method, amount)
   ON finance.payment TO certops_finance_invoice_payment_read;

-- certops_finance_invoice_payment_contrib: part of the segment
GRANT SELECT, INSERT, UPDATE ON finance.invoice TO certops_finance_invoice_payment_contrib;
GRANT SELECT (payment_id, receipt_no, invoice_id, paid_on, method, amount),
      INSERT (payment_id, receipt_no, invoice_id, paid_on, method, amount),
      UPDATE (payment_id, receipt_no, invoice_id, paid_on, method, amount)
   ON finance.payment TO certops_finance_invoice_payment_contrib;
GRANT USAGE ON SEQUENCE
    finance.invoice_invoice_id_seq, finance.invoice_no_seq, finance.payment_payment_id_seq,
    finance.receipt_no_seq
    TO certops_finance_invoice_payment_contrib;

-- certops_finance_refund_contrib: part of the segment
GRANT SELECT, INSERT, UPDATE ON finance.refund TO certops_finance_refund_contrib;
GRANT USAGE ON SEQUENCE finance.refund_no_seq, finance.refund_refund_id_seq TO certops_finance_refund_contrib;

-- ---- conduct : Lars Estrada (e1023) ---------------------------------------------------
-- Restricted set counsel: counsel_note (whole table)
GRANT USAGE ON SCHEMA conduct TO
    certops_conduct_read, certops_conduct_contrib, certops_conduct_maint,
    certops_conduct_counsel_contrib, certops_conduct_complaint_contrib, certops_conduct_sanction_read;

-- certops_conduct_read: whole segment, less the restricted set
GRANT SELECT ON
    conduct.case_file, conduct.case_note, conduct.complaint, conduct.panel_assignment, conduct.sanction
    TO certops_conduct_read;

-- certops_conduct_contrib: whole segment, less the restricted set
GRANT SELECT, INSERT, UPDATE ON
    conduct.case_file, conduct.case_note, conduct.complaint, conduct.panel_assignment, conduct.sanction
    TO certops_conduct_contrib;
GRANT USAGE ON SEQUENCE
    conduct.case_file_case_id_seq, conduct.case_no_seq, conduct.case_note_note_id_seq,
    conduct.complaint_complaint_id_seq, conduct.complaint_no_seq,
    conduct.panel_assignment_assignment_id_seq, conduct.sanction_sanction_id_seq
    TO certops_conduct_contrib;

-- certops_conduct_maint: whole segment, less the restricted set
GRANT SELECT, INSERT, UPDATE ON
    conduct.case_file, conduct.case_note, conduct.complaint, conduct.panel_assignment, conduct.sanction
    TO certops_conduct_maint;
GRANT DELETE ON
    conduct.case_file, conduct.case_note, conduct.complaint, conduct.panel_assignment, conduct.sanction
    TO certops_conduct_maint;
GRANT USAGE ON SEQUENCE
    conduct.case_file_case_id_seq, conduct.case_no_seq, conduct.case_note_note_id_seq,
    conduct.complaint_complaint_id_seq, conduct.complaint_no_seq,
    conduct.panel_assignment_assignment_id_seq, conduct.sanction_sanction_id_seq
    TO certops_conduct_maint;

-- certops_conduct_counsel_contrib: restricted set counsel
GRANT SELECT, INSERT, UPDATE ON conduct.counsel_note TO certops_conduct_counsel_contrib;
GRANT USAGE ON SEQUENCE conduct.counsel_note_counsel_note_id_seq TO certops_conduct_counsel_contrib;

-- certops_conduct_complaint_contrib: part of the segment
GRANT SELECT, INSERT, UPDATE ON conduct.complaint TO certops_conduct_complaint_contrib;
GRANT USAGE ON SEQUENCE
    conduct.complaint_complaint_id_seq, conduct.complaint_no_seq
    TO certops_conduct_complaint_contrib;

-- certops_conduct_sanction_read: part of the segment
GRANT SELECT ON conduct.sanction TO certops_conduct_sanction_read;

-- ---- reporting : Tamika Webb (e1057) --------------------------------------------------
GRANT USAGE ON SCHEMA reporting TO
    certops_reporting_read;

-- certops_reporting_read: whole segment
GRANT SELECT ON
    reporting.refresh_log, reporting.mv_exam_pass_rate, reporting.mv_renewal_forecast,
    reporting.v_application_volume, reporting.v_center_use, reporting.v_revenue_month
    TO certops_reporting_read;

-- ---- ref : Tamika Webb (e1057) --------------------------------------------------------
GRANT USAGE ON SCHEMA ref TO
    certops_ref_read, certops_ref_maint;

-- certops_ref_read: whole segment
GRANT SELECT ON
    ref.country_region, ref.credential_type, ref.exam_type, ref.reason_code, ref.status_code
    TO certops_ref_read;

-- certops_ref_maint: whole segment
GRANT SELECT, INSERT, UPDATE ON
    ref.country_region, ref.credential_type, ref.exam_type, ref.reason_code, ref.status_code
    TO certops_ref_maint;
GRANT DELETE ON
    ref.country_region, ref.credential_type, ref.exam_type, ref.reason_code, ref.status_code
    TO certops_ref_maint;

-- ---- audit : Tamika Webb (e1057) ------------------------------------------------------
GRANT USAGE ON SCHEMA audit TO
    certops_audit_read, certops_audit_change_log_read;

-- certops_audit_read: whole segment
GRANT SELECT ON audit.change_log, audit.export_log, audit.login_event TO certops_audit_read;

-- certops_audit_change_log_read: part of the segment
GRANT SELECT ON audit.change_log TO certops_audit_change_log_read;

-- =====================================================================================
-- 4. Objects certops_owner creates later (DS-07 section 7)
--    These apply only to objects made after SET ROLE certops_owner.
--    A new table goes to every whole-segment role at once. If it belongs in a restricted
--    set, revoke it from those roles in the same change. A new column on person, item,
--    item_option or payment reaches nobody until it is granted by name.
-- =====================================================================================

-- This one cannot be set per schema: the built-in grant to PUBLIC is database-wide.
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;

ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA candidate
  GRANT SELECT ON TABLES TO certops_candidate_read;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA candidate
  GRANT SELECT, INSERT, UPDATE ON TABLES TO certops_candidate_contrib;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA candidate
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO certops_candidate_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA candidate
  GRANT USAGE ON SEQUENCES TO certops_candidate_contrib, certops_candidate_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA eligibility
  GRANT SELECT ON TABLES TO certops_eligibility_read;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA eligibility
  GRANT SELECT, INSERT, UPDATE ON TABLES TO certops_eligibility_contrib;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA eligibility
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO certops_eligibility_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA eligibility
  GRANT USAGE ON SEQUENCES TO certops_eligibility_contrib, certops_eligibility_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA itembank
  GRANT SELECT ON TABLES TO certops_itembank_read;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA itembank
  GRANT SELECT, INSERT, UPDATE ON TABLES TO certops_itembank_contrib;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA itembank
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO certops_itembank_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA itembank
  GRANT USAGE ON SEQUENCES TO certops_itembank_contrib, certops_itembank_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA testing
  GRANT SELECT ON TABLES TO certops_testing_read;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA testing
  GRANT SELECT, INSERT, UPDATE ON TABLES TO certops_testing_contrib;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA testing
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO certops_testing_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA testing
  GRANT USAGE ON SEQUENCES TO certops_testing_contrib, certops_testing_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA scoring
  GRANT SELECT ON TABLES TO certops_scoring_read;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA scoring
  GRANT SELECT, INSERT, UPDATE ON TABLES TO certops_scoring_contrib;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA scoring
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO certops_scoring_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA scoring
  GRANT USAGE ON SEQUENCES TO certops_scoring_contrib, certops_scoring_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA credential
  GRANT SELECT ON TABLES TO certops_credential_read;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA credential
  GRANT SELECT, INSERT, UPDATE ON TABLES TO certops_credential_contrib;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA credential
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO certops_credential_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA credential
  GRANT USAGE ON SEQUENCES TO certops_credential_contrib, certops_credential_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA finance
  GRANT SELECT ON TABLES TO certops_finance_read;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA conduct
  GRANT SELECT ON TABLES TO certops_conduct_read;

… (the rest is in the original file)
```

## certops\_access\_specification.xlsx

[Open the file](output/certops_access_specification.xlsx) · Excel workbook, 75 KB

**Sheet: Start here**

| CertOps access specification |   |   |   |   |   |
|---|---|---|---|---|---|
| Database certops on pgprod02 (PostgreSQL 16)  \|  Access at go-live, Monday, February 2, 2026  \|  Filed under DS-07 rev. 4, section 9, with certops\_access.sql |   |   |   |   |   |
| Segment owners: open your tab |   |   |   |   |   |
| Your tab shows who gets into your segment, how far, and anything to confirm. Record your answer in the yellow cells at the top of it. |   |   |   |   |   |
| Segment | Owner | What it holds | Restricted sets | Access at go-live | Open points |
| candidate | Ashley Perez (e1012) | People who apply, sit or hold a credential | identity, accommodation | 31 people, 1 service account | 2 |
| eligibility | Curtis Holmes (e1031) | Applications and eligibility decisions |   | 25 people, 2 service accounts | 2 |
| itembank | Vikram Moretti (e1019) | Exam items, keys and forms | keys | 11 people | 1 |
| testing | Sergio Romero (e1027) | Appointments, sessions and responses |   | 20 people, 2 service accounts | 1 |
| scoring | Dmitri Smith (e1045) | Equating, cut scores and results |   | 23 people, 1 service account | 2 |
| credential | Christina Soto (e1052) | Certificates, renewals and CE |   | 18 people, 2 service accounts | 2 |
| finance | Matthew Garrett (e1038) | Fees, invoices, payments and GL batches | payment\_token | 17 people, 2 service accounts | 1 |
| conduct | Lars Estrada (e1023) | Complaints, cases and sanctions | counsel | 7 people, 1 service account | none |
| reporting | Tamika Webb (e1057) | Summary views, no person-level rows |   | 14 people, 1 service account | 1 |
| ref | Tamika Webb (e1057) | Lookup codes |   | 52 people, 2 service accounts | none |
| audit | Tamika Webb (e1057) | Change and sign-on logs, written by trigger only |   | 5 people | 1 |
| The three levels |   |   |   |   |   |
| Level | Owners call it | What it allows |   |   |   |
| read | Look up | See the rows |   |   |   |
| contrib | Enter and correct | See, add and change rows |   |   |   |
| maint | Enter, correct and remove | See, add, change and delete rows |   |   |   |
| A restricted set is left out of every other level. A job sees one only where the owner asked for it by name. |   |   |   |   |   |
| Everything else in this workbook |   |   |   |   |   |
| Tab | DS-07 section 9 item | What is on it |   |   |   |
| Points and dates |   | Open points, who decides each, and the changes due after go-live |   |   |   |
| Restricted sets | Every restricted set | The five sets and who reaches each |   |   |   |
| Access roles | Every access role, what it holds and where | 58 roles, with tables, columns and sequences |   |   |   |
| Job role matrix | Job roles against segments and sets | The level in each, on one grid |   |   |   |
| Job roles | Job roles | 29 for people and 6 for service accounts: positions, logins, functions |   |   |   |
| Logins | Every login on the feed | All 62: 52 with access, 1 starting later, 9 with none and why |   |   |   |
| Service accounts | Service accounts | Six, with connection limits and access |   |   |   |
| Section 8 check | Result of the section 8 check | Duties kept apart: no conflicts |   |   |   |
| Request trace |   | Each request line and the role that carries it |   |   |   |
| Sources: certops\_access\_requests.xlsx (January 9 to 16), hr\_position\_feed\_2026-01-16.csv, certops\_schema.sql, pgprod02\_roles\_2026-01-20.csv, DS-07 rev. 4, and the #certops-cutover messages of January 20, 2026. |   |   |   |   |   |

**Sheet: Points and dates**

| Points and dates |   |   |   |   |
|---|---|---|---|---|
| Open points |   |   |   |   |
| # | Point | What it means | What the script does now | Who decides |
| 1 | e1203 can still sign on | Separated January 9, but the login on pgprod02 is still active, with no expiry and write access to AMS (ams\_write). | Gives no CertOps access and leaves the login alone, because DS-07 section 5 assigns removal to HR offboarding. | Tamika Webb with HR. Do not wait for go-live. |
| 2 | Scores can be released without release\_scores | Dmitri Smith wants release limited to himself. Psychometricians e1139 and e1256 can change score\_result.released\_at directly, because they can enter and correct in the whole scoring segment. | Grants what line 42 asks for. Making released\_at a look-up-only restricted set would close it. | Dmitri Smith |
| 3 | Compliance Analyst reads ten segments | Line 73 comes from Lars Estrada, but DS-07 section 1 leaves each segment to its own owner. | Grants it as asked, without restricted sets and without the item bank. | Each owner, on the segment tab |
| 4 | SELECT \* fails on four tables | person, item, item\_option and payment have restricted columns. Anyone without the set who runs SELECT \* gets "permission denied"; the columns have to be named. | Follows DS-07 section 4. Try the desktop client on staging as a representative, the copy editor and an accountant. | Tamika Webb, on staging |
| 5 | Logins are shared with AMS and LMS | Eight existing logins change as soon as the script runs in production, not on February 2. See Logins, column K. e1118 loses sign-on to AMS as well as CertOps while on leave. e1149 loses CREATEDB. c0207, expired since December 31, opens again. Six connection limits become 5: e1139 had 10, and e1038, … | Applies DS-07 section 5 to every login with a CertOps job role. | Tamika Webb, when choosing the production run time |
| 6 | What the portal account can write | It can enter, correct and remove in all of eligibility, and enter and correct in all of credential, including certificates. | Grants the January 16 list as agreed. | Curtis Holmes, Christina Soto |
| 7 | Merging duplicate candidates | The supervisor cannot delete a person who still has rows in other segments or an accommodation request. | Grants what lines 2 and 3 ask for. | Ashley Perez |
| 8 | e1163 can create databases | An application developer with CREATEDB on pgprod02 and no connection limit, against DS-07 section 5. | Nothing. e1163 gets no CertOps access, so the script does not touch the login. | Tamika Webb |
| Changes due after go-live |   |   |   |   |
| Date | Login | Change | How | Who acts |
| 2026-01-26 | e1288, Credentialing Specialist | Starts | Created by the main run, since the start date is before go-live. No password until the help desk sets one. | Help desk |
| 2026-02-13 | e1160, Test Development Specialist | Leaves | Expires on its own at 23:59:59 Eastern. HR offboarding removes the login. | HR |
| 2026-02-17 | e1291, Candidate Services Representative | Starts | Run the script with -v as\_of=2026-02-17. It creates the login with certops\_job\_cs\_rep. | Data Services, help desk |
| 2026-03-09 | e1118 and e1187 | e1118 returns; e1187 stops covering accommodations | Run the script with -v as\_of=2026-03-09. It turns e1118 back on and takes certops\_job\_accommodations from e1187. It does not happen on its own. If the return date moves, move the run. | Data Services |
| 2026-06-30 | c0207, Contract Psychometrician | Contract ends | Expires on its own at 23:59:59 Eastern. |   |
| 2026-09-30 | c0231, Conduct Investigator | Contract ends | Expires on its own at 23:59:59 Eastern. |   |
| How the requests were read |   |   |   |   |
| •  An end date means access through 23:59:59 Eastern on that day. |   |   |   |   |
| •  A position with no request in any segment gets no job role and no login: Payroll Specialist, Help Desk Technician, Administrative Assistant and SME Program Coordinator. Application Developers have none under DS-07 section 6. |   |   |   |   |
| •  Lead Eligibility Reviewer and Eligibility Manager asked for identical access, so they share one job role. |   |   |   |   |
| •  In segments with no whole-segment contrib or maint request (finance, reporting, audit), no such role is created. |   |   |   |   |
| •  New tables that certops\_owner creates go to the whole-segment roles at once. New columns on person, item, item\_option and payment reach nobody until granted by name. |   |   |   |   |

**Sheet: candidate**

| candidate: Ashley Perez (e1012) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| People who apply, sit or hold a credential. |   |   |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |   |   |
| Please check |   |   |   |   |   |   |   |
| 1.  e1187 holds both the representative and the accommodations job, as you asked on January 20. The cover ends when e1118 returns on March 9. |   |   |   |   |   |   |   |
| 2.  Merging duplicates: the supervisor can delete a person record only when nothing else points to it. PostgreSQL refuses while the duplicate still has an application, invoice, certificate, score or accommodation request, and she cannot move those. She can move identity documents to the surviving … |   |   |   |   |   |   |   |
| 3.  Compliance Analyst (e1180) can look up the whole segment, restricted sets aside. Lars Estrada asked for this (line 73), not you. Please confirm you agree. |   |   |   |   |   |   |   |
| 4.  Administrative Assistant (e1243) is in your department and has no access, because nobody asked for any. |   |   |   |   |   |   |   |
| Who gets in |   |   |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Restricted set: identity | Restricted set: accommodation | Can run | Logins | Request line |
| Candidate Services Representative | Enter and correct |   |   |   |   | e1187, e1226, e1239, e1251, e1268, e1277, e1291 (from 2026-02-17) | 1 |
| Candidate Services Supervisor | Enter, correct and remove |   | Enter and correct |   |   | e1064 | 2, 3 |
| Accommodations Coordinator | Enter and correct |   |   | Enter, correct and remove |   | e1118 (on leave, sign-on off until 2026-03-09), e1187 (cover, ends 2026-03-09) | 5, 6 |
| Director, Candidate Services | Look up |   |   |   |   | e1012 | 4 |
| Eligibility Reviewer | Look up |   | Look up |   |   | e1152, e1174, e1230, e1272 | 7, 8 |
| Lead Eligibility Reviewer; Eligibility Manager | Look up |   | Look up |   |   | e1031, e1096 | 7, 8 |
| Test Administration Coordinator | Look up |   |   | Look up |   | e1125, e1198, e1260 | 9, 10 |
| Test Administration Manager | Look up |   |   | Look up |   | e1027 | 9, 10 |
| Test Security Analyst | Look up |   | Look up |   |   | e1145 | 11, 12 |
| Credentialing Specialist | Look up | Enter and correct: name\_change |   |   |   | e1131, e1219, e1288 (starts 2026-01-26) | 13, 14 |
| Credentialing Manager | Look up | Enter and correct: name\_change |   |   |   | e1052 | 13, 14 |
| Accounts Receivable Specialist |   | Look up: person, address |   |   |   | e1168, e1274 | 15 |
| Staff Accountant |   | Look up: person, address |   |   |   | e1101, e1246 | 15 |
| Conduct Investigator | Look up |   | Look up |   |   | c0231 (expires 2026-09-30), e1155 | 16, 17 |
| Compliance Analyst | Look up |   |   |   |   | e1180 | 73 |
| Service account svc\_certops\_portal | Enter and correct |   | Enter and correct | Enter and correct |   | Candidate portal and website forms | Service list |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |   |   |
| accommodation\_document | table | accommodation: whole table |   |   |   |   |   |
| accommodation\_request | table | accommodation: whole table |   |   |   |   |   |
| address | table |   |   |   |   |   |   |
| contact\_log | table |   |   |   |   |   |   |
| identity\_document | table | identity: whole table |   |   |   |   |   |
| name\_change | table |   |   |   |   |   |   |
| person | table | identity: date\_of\_birth, ssn\_last4 |   |   |   |   |   |

**Sheet: eligibility**

| eligibility: Curtis Holmes (e1031) |   |   |   |   |   |
|---|---|---|---|---|---|
| Applications and eligibility decisions. |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |
| Date |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |
| Please check |   |   |   |   |   |
| 1.  Compliance Analyst (e1180) can look up the whole segment, restricted sets aside. Lars Estrada asked for this (line 73), not you. Please confirm you agree. |   |   |   |   |   |
| 2.  The candidate portal account can enter, correct and remove in every table here, including eligibility\_review and exam\_authorization. That is what the January 16 list says. Please confirm the portal needs all six tables. |   |   |   |   |   |
| Who gets in |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Can run | Logins | Request line |
| Candidate Services Representative | Look up |   |   | e1187, e1226, e1239, e1251, e1268, e1277, e1291 (from 2026-02-17) | 20 |
| Candidate Services Supervisor | Look up |   |   | e1064 | 20 |
| Accommodations Coordinator | Look up |   |   | e1118 (on leave, sign-on off until 2026-03-09), e1187 (cover, ends 2026-03-09) | 20 |
| Eligibility Reviewer | Enter and correct |   |   | e1152, e1174, e1230, e1272 | 18 |
| Lead Eligibility Reviewer; Eligibility Manager | Enter, correct and remove |   |   | e1031, e1096 | 19 |
| Test Administration Coordinator |   | Look up: exam\_authorization |   | e1125, e1198, e1260 | 21 |
| Test Administration Manager |   | Look up: exam\_authorization |   | e1027 | 21 |
| Credentialing Specialist | Look up |   |   | e1131, e1219, e1288 (starts 2026-01-26) | 22 |
| Credentialing Manager | Look up |   |   | e1052 | 22 |
| Conduct Investigator | Look up |   |   | c0231 (expires 2026-09-30), e1155 | 23 |
| Compliance Analyst | Look up |   |   | e1180 | 73 |
| Service account svc\_certops\_portal | Enter, correct and remove |   |   | Candidate portal and website forms | Service list |
| Service account svc\_sched\_feed |   | Look up: exam\_authorization |   | Nightly appointment and session file from the test center vendor | Service list |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |
| application | table |   |   |   |   |
| audit\_selection | table |   |   |   |   |
| education\_record | table |   |   |   |   |
| eligibility\_review | table |   |   |   |   |
| exam\_authorization | table |   |   |   |   |
| work\_experience | table |   |   |   |   |

**Sheet: itembank**

| itembank: Vikram Moretti (e1019) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Exam items, keys and forms. |   |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |   |
| Please check |   |   |   |   |   |   |
| 1.  Copy Editor can enter and correct in every table here, keys aside: blueprint, form, form\_item, item\_stat and reference\_source as well as the stems, options and review comments you describe in line 28. Say so if you want it narrower. |   |   |   |   |   |   |
| 2.  SME Program Coordinator (e1236) is in your department and has no access, because nobody asked for any. |   |   |   |   |   |   |
| 3.  e1160 (last day February 13) expires at the end of that day. |   |   |   |   |   |   |
| Who gets in |   |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Restricted set: keys | Can run | Logins | Request line |
| Test Development Specialist | Enter and correct |   | Enter and correct |   | e1107, e1160 (expires 2026-02-13), e1215, e1264 | 24, 25 |
| Item Bank Administrator | Enter, correct and remove |   | Enter and correct |   | e1083 | 26, 27 |
| Copy Editor | Enter and correct |   |   |   | e1209 | 28 |
| Director, Exam Development | Look up |   | Look up |   | e1019 | 29, 30 |
| Psychometrician | Look up | Enter and correct: item\_stat | Look up |   | e1139, e1256 | 31-33 |
| Lead Psychometrician | Look up | Enter and correct: item\_stat | Look up |   | e1045 | 31-33 |
| Contract Psychometrician | Look up |   | Look up |   | c0207 (expires 2026-06-30) | 31, 32 |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |   |
| blueprint | table |   |   |   |   |   |
| form | table |   |   |   |   |   |
| form\_item | table |   |   |   |   |   |
| item | table | keys: key\_rationale |   |   |   |   |
| item\_option | table | keys: is\_key |   |   |   |   |
| item\_review | table |   |   |   |   |   |
| item\_stat | table |   |   |   |   |   |
| reference\_source | table |   |   |   |   |   |

**Sheet: testing**

| testing: Sergio Romero (e1027) |   |   |   |   |   |
|---|---|---|---|---|---|
| Appointments, sessions and responses. |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |
| Date |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |
| Please check |   |   |   |   |   |
| 1.  Compliance Analyst (e1180) can look up the whole segment, restricted sets aside. Lars Estrada asked for this (line 73), not you. Please confirm you agree. |   |   |   |   |   |
| Who gets in |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Can run | Logins | Request line |
| Candidate Services Representative |   | Look up: test\_center, appointment |   | e1187, e1226, e1239, e1251, e1268, e1277, e1291 (from 2026-02-17) | 39 |
| Candidate Services Supervisor |   | Look up: test\_center, appointment |   | e1064 | 39 |
| Accommodations Coordinator |   | Enter and correct: test\_center, appointment |   | e1118 (on leave, sign-on off until 2026-03-09), e1187 (cover, ends 2026-03-09) | 40 |
| Psychometrician | Look up |   |   | e1139, e1256 | 38 |
| Lead Psychometrician | Look up |   |   | e1045 | 38 |
| Contract Psychometrician | Look up |   |   | c0207 (expires 2026-06-30) | 38 |
| Test Administration Coordinator | Enter and correct |   |   | e1125, e1198, e1260 | 34 |
| Test Administration Manager | Enter, correct and remove |   |   | e1027 | 35 |
| Test Security Analyst | Look up | Enter and correct: irregularity |   | e1145 | 36, 37 |
| Conduct Investigator |   | Look up: irregularity |   | c0231 (expires 2026-09-30), e1155 | 41 |
| Compliance Analyst | Look up |   |   | e1180 | 73 |
| Service account svc\_certops\_portal |   | Enter and correct: test\_center, appointment |   | Candidate portal and website forms | Service list |
| Service account svc\_sched\_feed | Enter and correct |   |   | Nightly appointment and session file from the test center vendor | Service list |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |
| appointment | table |   |   |   |   |
| exam\_session | table |   |   |   |   |
| irregularity | table |   |   |   |   |
| response | table |   |   |   |   |
| test\_center | table |   |   |   |   |
| vendor\_load | table |   |   |   |   |

**Sheet: scoring**

| scoring: Dmitri Smith (e1045) |   |   |   |   |   |
|---|---|---|---|---|---|
| Equating, cut scores and results. |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |
| Date |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |
| Please check |   |   |   |   |   |
| 1.  Releasing scores is not limited to you yet. Only you can run release\_scores, but both psychometricians (e1139, e1256) can enter and correct in the whole segment (line 42), and that includes score\_result.released\_at, the field the function sets. They could release a result, or one on hold, by … |   |   |   |   |   |
| 2.  score\_result shows unreleased and held results as well as released ones. Representatives, the supervisor, credentialing and the portal account all read it (line 48 and the service account list), so they can see a score before release. The database does not filter it. |   |   |   |   |   |
| 3.  Compliance Analyst (e1180) can look up the whole segment, restricted sets aside. Lars Estrada asked for this (line 73), not you. Please confirm you agree. |   |   |   |   |   |
| Who gets in |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Can run | Logins | Request line |
| Candidate Services Representative |   | Look up: score\_result |   | e1187, e1226, e1239, e1251, e1268, e1277, e1291 (from 2026-02-17) | 48 |
| Candidate Services Supervisor |   | Look up: score\_result |   | e1064 | 48 |
| Test Development Specialist |   | Look up: form\_analysis |   | e1107, e1160 (expires 2026-02-13), e1215, e1264 | 49 |
| Item Bank Administrator |   | Look up: form\_analysis |   | e1083 | 49 |
| Director, Exam Development |   | Look up: form\_analysis |   | e1019 | 49 |
| Psychometrician | Enter and correct |   |   | e1139, e1256 | 42 |
| Lead Psychometrician | Enter, correct and remove |   | release\_scores | e1045 | 44, 45 |
| Contract Psychometrician | Look up |   |   | c0207 (expires 2026-06-30) | 43 |
| Test Security Analyst | Look up | Enter and correct: score\_hold |   | e1145 | 46, 47 |
| Credentialing Specialist |   | Look up: score\_result |   | e1131, e1219, e1288 (starts 2026-01-26) | 48 |
| Credentialing Manager |   | Look up: score\_result |   | e1052 | 48 |
| Compliance Analyst | Look up |   |   | e1180 | 73 |
| Service account svc\_certops\_portal |   | Look up: score\_result |   | Candidate portal and website forms | Service list |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |
| cut\_score | table |   |   |   |   |
| equating\_run | table |   |   |   |   |
| form\_analysis | table |   |   |   |   |
| score\_hold | table |   |   |   |   |
| score\_result | table |   |   |   |   |

**Sheet: credential**

| credential: Christina Soto (e1052) |   |   |   |   |   |
|---|---|---|---|---|---|
| Certificates, renewals and CE. |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |
| Date |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |
| Please check |   |   |   |   |   |
| 1.  Compliance Analyst (e1180) can look up the whole segment, restricted sets aside. Lars Estrada asked for this (line 73), not you. Please confirm you agree. |   |   |   |   |   |
| 2.  The candidate portal account can enter and correct in every table here, including certificate and status\_history, so it can create a certificate without issue\_certificate. That is what the January 16 list says. Please confirm the portal needs more than renewal and ce\_credit. |   |   |   |   |   |
| 3.  issue\_certificate does not itself check for a released pass, although its description says it runs after one. Staff have to check first. |   |   |   |   |   |
| 4.  A new line in status\_history updates the certificate. Correcting an existing line does not. |   |   |   |   |   |
| Who gets in |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Can run | Logins | Request line |
| Candidate Services Representative | Look up |   |   | e1187, e1226, e1239, e1251, e1268, e1277, e1291 (from 2026-02-17) | 53 |
| Candidate Services Supervisor | Look up |   |   | e1064 | 53 |
| Credentialing Specialist | Enter and correct |   | issue\_certificate | e1131, e1219, e1288 (starts 2026-01-26) | 50, 52 |
| Credentialing Manager | Enter, correct and remove |   | issue\_certificate | e1052 | 51, 52 |
| Accounts Receivable Specialist |   | Look up: renewal |   | e1168, e1274 | 56 |
| Staff Accountant |   | Look up: renewal |   | e1101, e1246 | 56 |
| Conduct Investigator | Look up | Enter and correct: status\_history |   | c0231 (expires 2026-09-30), e1155 | 54, 55 |
| Compliance Analyst | Look up |   |   | e1180 | 73 |
| Service account svc\_certops\_portal | Enter and correct |   |   | Candidate portal and website forms | Service list |
| Service account svc\_registry\_web |   | Look up: public\_registry |   | Verify a Credential page | Service list |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |
| ce\_credit | table |   |   |   |   |
| certificate | table |   |   |   |   |
| public\_registry | view |   |   |   |   |
| renewal | table |   |   |   |   |
| status\_history | table |   |   |   |   |

**Sheet: finance**

| finance: Matthew Garrett (e1038) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Fees, invoices, payments and GL batches. |   |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |   |
| Please check |   |   |   |   |   |   |
| 1.  Compliance Analyst (e1180) can look up the whole segment, restricted sets aside. Lars Estrada asked for this (line 73), not you. Please confirm you agree. |   |   |   |   |   |   |
| 2.  Accounts receivable can enter and correct invoices and payments but not refunds; the accountants the reverse. Nobody holds both. |   |   |   |   |   |   |
| Who gets in |   |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Restricted set: payment\_token | Can run | Logins | Request line |
| Candidate Services Representative |   | Look up: invoice, payment |   |   | e1187, e1226, e1239, e1251, e1268, e1277, e1291 (from 2026-02-17) | 65 |
| Candidate Services Supervisor |   | Look up: invoice, payment |   |   | e1064 | 65 |
| Credentialing Specialist |   | Look up: invoice, payment |   |   | e1131, e1219, e1288 (starts 2026-01-26) | 65 |
| Credentialing Manager |   | Look up: invoice, payment |   |   | e1052 | 65 |
| Accounts Receivable Specialist | Look up | Enter and correct: invoice, payment | Look up |   | e1168, e1274 | 57-59 |
| Staff Accountant | Look up | Enter and correct: refund |   | post\_gl\_batch | e1101, e1246 | 60-62 |
| Controller | Look up | Enter, correct and remove: fee\_schedule |   | post\_gl\_batch | e1038 | 62-64 |
| Compliance Analyst | Look up |   |   |   | e1180 | 73 |
| Service account svc\_certops\_portal | Look up | Enter and correct: invoice, payment | Enter and correct |   | Candidate portal and website forms | Service list |
| Service account svc\_gl\_export |   | Look up: gl\_batch, gl\_line |   |   | Sends posted batches to the accounting system | Service list |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |   |
| fee\_schedule | table |   |   |   |   |   |
| gl\_batch | table |   |   |   |   |   |
| gl\_line | table |   |   |   |   |   |
| invoice | table |   |   |   |   |   |
| payment | table | payment\_token: processor\_token, bank\_last4 |   |   |   |   |
| refund | table |   |   |   |   |   |

**Sheet: conduct**

| conduct: Lars Estrada (e1023) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Complaints, cases and sanctions. |   |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |   |
| Please check |   |   |   |   |   |   |
| 1.  counsel\_note is open to you (e1023) and the paralegal (e1222) and no other job. Two technical routes remain: the nightly backup reads every table, and the two database administrators can reach any table by switching to the owner role. |   |   |   |   |   |   |
| 2.  Test Security Analyst (e1145) and the candidate portal account can read and correct every complaint, not only the ones they enter (line 72 and the service account list). |   |   |   |   |   |   |
| Who gets in |   |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Restricted set: counsel | Can run | Logins | Request line |
| Test Security Analyst |   | Enter and correct: complaint |   |   | e1145 | 72 |
| Credentialing Manager |   | Look up: sanction |   |   | e1052 | 71 |
| Conduct Investigator | Enter and correct |   |   |   | c0231 (expires 2026-09-30), e1155 | 66 |
| Conduct Paralegal | Enter, correct and remove |   | Enter and correct |   | e1222 | 67, 68 |
| General Counsel | Look up |   | Enter and correct |   | e1023 | 69, 70 |
| Compliance Analyst | Look up |   |   |   | e1180 | 73 |
| Service account svc\_certops\_portal |   | Enter and correct: complaint |   |   | Candidate portal and website forms | Service list |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |   |
| case\_file | table |   |   |   |   |   |
| case\_note | table |   |   |   |   |   |
| complaint | table |   |   |   |   |   |
| counsel\_note | table | counsel: whole table |   |   |   |   |
| panel\_assignment | table |   |   |   |   |   |
| sanction | table |   |   |   |   |   |

**Sheet: reporting**

| reporting: Tamika Webb (e1057) |   |   |   |   |   |
|---|---|---|---|---|---|
| Summary views, no person-level rows. |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |
| Date |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |
| Please check |   |   |   |   |   |
| 1.  Compliance Analyst (e1180) reads this segment at Lars Estrada's request (line 73). Please confirm as owner. |   |   |   |   |   |
| Who gets in |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Can run | Logins | Request line |
| Candidate Services Supervisor | Look up |   |   | e1064 | 74 |
| Director, Candidate Services | Look up |   |   | e1012 | 74 |
| Lead Eligibility Reviewer; Eligibility Manager | Look up |   |   | e1031, e1096 | 74 |
| Director, Exam Development | Look up |   |   | e1019 | 74 |
| Lead Psychometrician | Look up |   |   | e1045 | 74 |
| Test Administration Manager | Look up |   |   | e1027 | 74 |
| Credentialing Manager | Look up |   |   | e1052 | 74 |
| Controller | Look up |   |   | e1038 | 74 |
| General Counsel | Look up |   |   | e1023 | 74 |
| Compliance Analyst | Look up |   |   | e1180 | 73 |
| Reporting Analyst | Look up |   | refresh\_marts | e1149, e1249 | 75, 76 |
| Manager, Data Services | Look up |   |   | e1057 | 74 |
| Service account svc\_bi | Look up |   |   | Dashboard server | Service list |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |
| mv\_exam\_pass\_rate | stored summary view |   |   |   |   |
| mv\_renewal\_forecast | stored summary view |   |   |   |   |
| refresh\_log | table |   |   |   |   |
| v\_application\_volume | view |   |   |   |   |
| v\_center\_use | view |   |   |   |   |
| v\_revenue\_month | view |   |   |   |   |

**Sheet: ref**

| ref: Tamika Webb (e1057) |   |   |   |   |   |
|---|---|---|---|---|---|
| Lookup codes. |   |   |   |   |   |
| Back to Start here |   |   |   |   |   |
| Owner: correct as shown? (yes / changes) |   |   |   |   |   |
| Date |   |   |   |   |   |
| Changes wanted |   |   |   |   |   |
| Please check |   |   |   |   |   |
| 1.  Every person with a job role can look up codes. Application Support can also enter, correct and remove, which includes look up, so it holds ref\_maint only. |   |   |   |   |   |
| Who gets in |   |   |   |   |   |
| Position or service account | Whole segment | Named tables only | Can run | Logins | Request line |
| Candidate Services Representative | Look up |   |   | e1187, e1226, e1239, e1251, e1268, e1277, e1291 (from 2026-02-17) | 77 |
| Candidate Services Supervisor | Look up |   |   | e1064 | 77 |
| Accommodations Coordinator | Look up |   |   | e1118 (on leave, sign-on off until 2026-03-09), e1187 (cover, ends 2026-03-09) | 77 |
| Director, Candidate Services | Look up |   |   | e1012 | 77 |
| Eligibility Reviewer | Look up |   |   | e1152, e1174, e1230, e1272 | 77 |
| Lead Eligibility Reviewer; Eligibility Manager | Look up |   |   | e1031, e1096 | 77 |
| Test Development Specialist | Look up |   |   | e1107, e1160 (expires 2026-02-13), e1215, e1264 | 77 |
| Item Bank Administrator | Look up |   |   | e1083 | 77 |
| Copy Editor | Look up |   |   | e1209 | 77 |
| Director, Exam Development | Look up |   |   | e1019 | 77 |
| Psychometrician | Look up |   |   | e1139, e1256 | 77 |
| Lead Psychometrician | Look up |   |   | e1045 | 77 |
| Contract Psychometrician | Look up |   |   | c0207 (expires 2026-06-30) | 77 |
| Test Administration Coordinator | Look up |   |   | e1125, e1198, e1260 | 77 |
| Test Administration Manager | Look up |   |   | e1027 | 77 |
| Test Security Analyst | Look up |   |   | e1145 | 77 |
| Credentialing Specialist | Look up |   |   | e1131, e1219, e1288 (starts 2026-01-26) | 77 |
| Credentialing Manager | Look up |   |   | e1052 | 77 |
| Accounts Receivable Specialist | Look up |   |   | e1168, e1274 | 77 |
| Staff Accountant | Look up |   |   | e1101, e1246 | 77 |
| Controller | Look up |   |   | e1038 | 77 |
| Conduct Investigator | Look up |   |   | c0231 (expires 2026-09-30), e1155 | 77 |
| Conduct Paralegal | Look up |   |   | e1222 | 77 |
| General Counsel | Look up |   |   | e1023 | 77 |
| Compliance Analyst | Look up |   |   | e1180 | 73, 77 |
| Database Administrator | Look up |   |   | e1114, e1233 | 77 |
| Application Support Analyst | Enter, correct and remove |   |   | e1191, e1270 | 77, 78 |
| Reporting Analyst | Look up |   |   | e1149, e1249 | 77 |
| Manager, Data Services | Look up |   |   | e1057 | 77 |
| Service account svc\_certops\_portal | Look up |   |   | Candidate portal and website forms | Service list |
| Service account svc\_sched\_feed | Look up |   |   | Nightly appointment and session file from the test center vendor | Service list |
| Besides these: svc\_backup reads every table for the nightly backup, and the two database administrators (e1114, e1233) can act as the owner role when they have to change an object. |   |   |   |   |   |
| What is in the segment |   |   |   |   |   |
| Table or view | Type | Restricted |   |   |   |
| country\_region | table |   |   |   |   |
| credential\_type | table |   |   |   |   |
| exam\_type | table |   |   |   |   |
| reason\_code | table |   |   |   |   |
| status\_code | table |   |   |   |   |

… (9 more sheets in the original file: audit, Restricted sets, Access roles, Job role matrix, Job roles, Logins, Service accounts, Section 8 check, Request trace)
