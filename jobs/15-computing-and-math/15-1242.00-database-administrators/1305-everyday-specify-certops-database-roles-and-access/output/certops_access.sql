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
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA conduct
  GRANT SELECT, INSERT, UPDATE ON TABLES TO certops_conduct_contrib;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA conduct
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO certops_conduct_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA conduct
  GRANT USAGE ON SEQUENCES TO certops_conduct_contrib, certops_conduct_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA reporting
  GRANT SELECT ON TABLES TO certops_reporting_read;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA ref
  GRANT SELECT ON TABLES TO certops_ref_read;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA ref
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO certops_ref_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA ref
  GRANT USAGE ON SEQUENCES TO certops_ref_maint;
ALTER DEFAULT PRIVILEGES FOR ROLE certops_owner IN SCHEMA audit
  GRANT SELECT ON TABLES TO certops_audit_read;

-- =====================================================================================
-- 5. Job roles: CONNECT, the functions each job runs, and their access roles
-- =====================================================================================

GRANT CONNECT ON DATABASE certops TO
    certops_job_cs_rep, certops_job_cs_supervisor, certops_job_accommodations, certops_job_cs_director,
    certops_job_eligibility_reviewer, certops_job_eligibility_lead, certops_job_test_development,
    certops_job_item_bank_admin, certops_job_copy_editor, certops_job_exam_dev_director,
    certops_job_psychometrician, certops_job_psychometrician_lead, certops_job_psychometrician_contract,
    certops_job_test_admin_coordinator, certops_job_test_admin_manager, certops_job_test_security,
    certops_job_credentialing_specialist, certops_job_credentialing_manager, certops_job_ar_specialist,
    certops_job_staff_accountant, certops_job_controller, certops_job_conduct_investigator,
    certops_job_conduct_paralegal, certops_job_general_counsel, certops_job_compliance_analyst,
    certops_job_dba, certops_job_app_support, certops_job_reporting_analyst,
    certops_job_data_services_manager, certops_job_svc_portal, certops_job_svc_sched_feed,
    certops_job_svc_gl_export, certops_job_svc_registry_web, certops_job_svc_bi, certops_job_svc_backup;

GRANT EXECUTE ON FUNCTION scoring.release_scores(character varying) TO certops_job_psychometrician_lead;
GRANT EXECUTE ON FUNCTION credential.issue_certificate(bigint, character varying) TO certops_job_credentialing_specialist, certops_job_credentialing_manager;
GRANT EXECUTE ON FUNCTION finance.post_gl_batch(date) TO certops_job_staff_accountant, certops_job_controller;
GRANT EXECUTE ON FUNCTION reporting.refresh_marts() TO certops_job_reporting_analyst;

-- Candidate Services Representative
GRANT
    certops_candidate_contrib, certops_eligibility_read, certops_testing_booking_read,
    certops_scoring_score_result_read, certops_credential_read, certops_finance_invoice_payment_read,
    certops_ref_read
  TO certops_job_cs_rep WITH INHERIT TRUE;

-- Candidate Services Supervisor
GRANT
    certops_candidate_maint, certops_candidate_identity_contrib, certops_eligibility_read,
    certops_testing_booking_read, certops_scoring_score_result_read, certops_credential_read,
    certops_finance_invoice_payment_read, certops_reporting_read, certops_ref_read
  TO certops_job_cs_supervisor WITH INHERIT TRUE;

-- Accommodations Coordinator
GRANT
    certops_candidate_contrib, certops_candidate_accommodation_maint, certops_eligibility_read,
    certops_testing_booking_contrib, certops_ref_read
  TO certops_job_accommodations WITH INHERIT TRUE;

-- Director, Candidate Services
GRANT
    certops_candidate_read, certops_reporting_read, certops_ref_read
  TO certops_job_cs_director WITH INHERIT TRUE;

-- Eligibility Reviewer
GRANT
    certops_candidate_read, certops_candidate_identity_read, certops_eligibility_contrib,
    certops_ref_read
  TO certops_job_eligibility_reviewer WITH INHERIT TRUE;

-- Lead Eligibility Reviewer; Eligibility Manager
GRANT
    certops_candidate_read, certops_candidate_identity_read, certops_eligibility_maint,
    certops_reporting_read, certops_ref_read
  TO certops_job_eligibility_lead WITH INHERIT TRUE;

-- Test Development Specialist
GRANT
    certops_itembank_contrib, certops_itembank_keys_contrib, certops_scoring_form_analysis_read,
    certops_ref_read
  TO certops_job_test_development WITH INHERIT TRUE;

-- Item Bank Administrator
GRANT
    certops_itembank_maint, certops_itembank_keys_contrib, certops_scoring_form_analysis_read,
    certops_ref_read
  TO certops_job_item_bank_admin WITH INHERIT TRUE;

-- Copy Editor
GRANT
    certops_itembank_contrib, certops_ref_read
  TO certops_job_copy_editor WITH INHERIT TRUE;

-- Director, Exam Development
GRANT
    certops_itembank_read, certops_itembank_keys_read, certops_scoring_form_analysis_read,
    certops_reporting_read, certops_ref_read
  TO certops_job_exam_dev_director WITH INHERIT TRUE;

-- Psychometrician
GRANT
    certops_itembank_read, certops_itembank_keys_read, certops_itembank_item_stat_contrib,
    certops_testing_read, certops_scoring_contrib, certops_ref_read
  TO certops_job_psychometrician WITH INHERIT TRUE;

-- Lead Psychometrician
GRANT
    certops_itembank_read, certops_itembank_keys_read, certops_itembank_item_stat_contrib,
    certops_testing_read, certops_scoring_maint, certops_reporting_read, certops_ref_read
  TO certops_job_psychometrician_lead WITH INHERIT TRUE;

-- Contract Psychometrician
GRANT
    certops_itembank_read, certops_itembank_keys_read, certops_testing_read, certops_scoring_read,
    certops_ref_read
  TO certops_job_psychometrician_contract WITH INHERIT TRUE;

-- Test Administration Coordinator
GRANT
    certops_candidate_read, certops_candidate_accommodation_read,
    certops_eligibility_authorization_read, certops_testing_contrib, certops_ref_read
  TO certops_job_test_admin_coordinator WITH INHERIT TRUE;

-- Test Administration Manager
GRANT
    certops_candidate_read, certops_candidate_accommodation_read,
    certops_eligibility_authorization_read, certops_testing_maint, certops_reporting_read,
    certops_ref_read
  TO certops_job_test_admin_manager WITH INHERIT TRUE;

-- Test Security Analyst
GRANT
    certops_candidate_read, certops_candidate_identity_read, certops_testing_read,
    certops_testing_irregularity_contrib, certops_scoring_read, certops_scoring_score_hold_contrib,
    certops_conduct_complaint_contrib, certops_ref_read
  TO certops_job_test_security WITH INHERIT TRUE;

-- Credentialing Specialist
GRANT
    certops_candidate_read, certops_candidate_name_change_contrib, certops_eligibility_read,
    certops_scoring_score_result_read, certops_credential_contrib, certops_finance_invoice_payment_read,
    certops_ref_read
  TO certops_job_credentialing_specialist WITH INHERIT TRUE;

-- Credentialing Manager
GRANT
    certops_candidate_read, certops_candidate_name_change_contrib, certops_eligibility_read,
    certops_scoring_score_result_read, certops_credential_maint, certops_finance_invoice_payment_read,
    certops_conduct_sanction_read, certops_reporting_read, certops_ref_read
  TO certops_job_credentialing_manager WITH INHERIT TRUE;

-- Accounts Receivable Specialist
GRANT
    certops_candidate_person_address_read, certops_credential_renewal_read, certops_finance_read,
    certops_finance_payment_token_read, certops_finance_invoice_payment_contrib, certops_ref_read
  TO certops_job_ar_specialist WITH INHERIT TRUE;

-- Staff Accountant
GRANT
    certops_candidate_person_address_read, certops_credential_renewal_read, certops_finance_read,
    certops_finance_refund_contrib, certops_ref_read
  TO certops_job_staff_accountant WITH INHERIT TRUE;

-- Controller
GRANT
    certops_finance_read, certops_finance_fee_schedule_maint, certops_reporting_read, certops_ref_read
  TO certops_job_controller WITH INHERIT TRUE;

-- Conduct Investigator
GRANT
    certops_candidate_read, certops_candidate_identity_read, certops_eligibility_read,
    certops_testing_irregularity_read, certops_credential_read,
    certops_credential_status_history_contrib, certops_conduct_contrib, certops_ref_read
  TO certops_job_conduct_investigator WITH INHERIT TRUE;

-- Conduct Paralegal
GRANT
    certops_conduct_maint, certops_conduct_counsel_contrib, certops_ref_read
  TO certops_job_conduct_paralegal WITH INHERIT TRUE;

-- General Counsel
GRANT
    certops_conduct_read, certops_conduct_counsel_contrib, certops_reporting_read, certops_ref_read
  TO certops_job_general_counsel WITH INHERIT TRUE;

-- Compliance Analyst
GRANT
    certops_candidate_read, certops_eligibility_read, certops_testing_read, certops_scoring_read,
    certops_credential_read, certops_finance_read, certops_conduct_read, certops_reporting_read,
    certops_ref_read, certops_audit_read
  TO certops_job_compliance_analyst WITH INHERIT TRUE;

-- Database Administrator
GRANT
    certops_ref_read, certops_audit_read
  TO certops_job_dba WITH INHERIT TRUE;
GRANT certops_owner TO certops_job_dba WITH INHERIT FALSE, SET TRUE;   -- must SET ROLE to change anything

-- Application Support Analyst
GRANT
    certops_ref_maint, certops_audit_change_log_read
  TO certops_job_app_support WITH INHERIT TRUE;

-- Reporting Analyst
GRANT
    certops_reporting_read, certops_ref_read
  TO certops_job_reporting_analyst WITH INHERIT TRUE;

-- Manager, Data Services
GRANT
    certops_reporting_read, certops_ref_read
  TO certops_job_data_services_manager WITH INHERIT TRUE;

-- svc_certops_portal
GRANT
    certops_candidate_contrib, certops_candidate_accommodation_contrib,
    certops_candidate_identity_contrib, certops_eligibility_maint, certops_testing_booking_contrib,
    certops_scoring_score_result_read, certops_credential_contrib, certops_finance_read,
    certops_finance_payment_token_contrib, certops_finance_invoice_payment_contrib,
    certops_conduct_complaint_contrib, certops_ref_read
  TO certops_job_svc_portal WITH INHERIT TRUE;

-- svc_sched_feed
GRANT
    certops_eligibility_authorization_read, certops_testing_contrib, certops_ref_read
  TO certops_job_svc_sched_feed WITH INHERIT TRUE;

-- svc_gl_export
GRANT
    certops_finance_gl_read
  TO certops_job_svc_gl_export WITH INHERIT TRUE;

-- svc_registry_web
GRANT
    certops_credential_public_registry_read
  TO certops_job_svc_registry_web WITH INHERIT TRUE;

-- svc_bi
GRANT
    certops_reporting_read
  TO certops_job_svc_bi WITH INHERIT TRUE;

-- svc_backup
-- CONNECT only. Its read access is pg_read_all_data, which it already has.

-- =====================================================================================
-- 6. Logins (DS-07 section 5)
--    New ones are created without a password, so nobody can sign on until the help desk
--    sets one. Logins already on the cluster are brought to the same settings.
-- =====================================================================================

SELECT format('CREATE ROLE %I', r)
  FROM unnest(ARRAY[
    'e1038', 'e1101', 'e1168', 'e1246', 'e1274', 'c0231', 'e1023', 'e1155', 'e1180', 'e1222', 'e1057',
    'e1114', 'e1149', 'e1191', 'e1233', 'e1249', 'e1270', 'e1012', 'e1064', 'e1118', 'e1187', 'e1226',
    'e1239', 'e1251', 'e1268', 'e1277', 'e1031', 'e1096', 'e1152', 'e1174', 'e1230', 'e1272', 'e1019',
    'e1083', 'e1107', 'e1160', 'e1209', 'e1215', 'e1264', 'c0207', 'e1045', 'e1139', 'e1256', 'e1027',
    'e1125', 'e1145', 'e1198', 'e1260', 'e1052', 'e1131', 'e1219', 'e1288',
    'svc_certops_portal', 'svc_sched_feed', 'svc_gl_export', 'svc_registry_web', 'svc_bi', 'svc_backup'
  ]) r
 WHERE to_regrole(r) IS NULL \gexec

-- Finance
ALTER ROLE e1038 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Controller
ALTER ROLE e1101 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Staff Accountant
ALTER ROLE e1168 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Accounts Receivable Specialist
ALTER ROLE e1246 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Staff Accountant
ALTER ROLE e1274 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Accounts Receivable Specialist
-- Legal and Professional Conduct
ALTER ROLE c0231 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 3 VALID UNTIL '2026-09-30 23:59:59 America/New_York';  -- Conduct Investigator, ends 2026-09-30
ALTER ROLE e1023 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- General Counsel
ALTER ROLE e1155 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Conduct Investigator
ALTER ROLE e1180 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Compliance Analyst
ALTER ROLE e1222 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Conduct Paralegal
-- Data Services
ALTER ROLE e1057 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Manager, Data Services
ALTER ROLE e1114 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Database Administrator
ALTER ROLE e1149 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Reporting Analyst
ALTER ROLE e1191 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Application Support Analyst
ALTER ROLE e1233 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Database Administrator
ALTER ROLE e1249 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Reporting Analyst
ALTER ROLE e1270 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Application Support Analyst
-- Candidate Services
ALTER ROLE e1012 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Director, Candidate Services
ALTER ROLE e1064 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Candidate Services Supervisor
ALTER ROLE e1187 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Candidate Services Representative
ALTER ROLE e1226 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Candidate Services Representative
ALTER ROLE e1239 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Candidate Services Representative
ALTER ROLE e1251 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Candidate Services Representative
ALTER ROLE e1268 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Candidate Services Representative
ALTER ROLE e1277 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Candidate Services Representative
-- Eligibility
ALTER ROLE e1031 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Eligibility Manager
ALTER ROLE e1096 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Lead Eligibility Reviewer
ALTER ROLE e1152 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Eligibility Reviewer
ALTER ROLE e1174 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Eligibility Reviewer
ALTER ROLE e1230 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Eligibility Reviewer
ALTER ROLE e1272 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Eligibility Reviewer
-- Exam Development
ALTER ROLE e1019 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Director, Exam Development
ALTER ROLE e1083 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Item Bank Administrator
ALTER ROLE e1107 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Test Development Specialist
ALTER ROLE e1160 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5 VALID UNTIL '2026-02-13 23:59:59 America/New_York';  -- Test Development Specialist, ends 2026-02-13
ALTER ROLE e1209 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Copy Editor
ALTER ROLE e1215 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Test Development Specialist
ALTER ROLE e1264 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Test Development Specialist
-- Psychometrics
ALTER ROLE c0207 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 3 VALID UNTIL '2026-06-30 23:59:59 America/New_York';  -- Contract Psychometrician, ends 2026-06-30
ALTER ROLE e1045 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Lead Psychometrician
ALTER ROLE e1139 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Psychometrician
ALTER ROLE e1256 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Psychometrician
-- Test Administration
ALTER ROLE e1027 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Test Administration Manager
ALTER ROLE e1125 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Test Administration Coordinator
ALTER ROLE e1145 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Test Security Analyst
ALTER ROLE e1198 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Test Administration Coordinator
ALTER ROLE e1260 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Test Administration Coordinator
-- Credentialing
ALTER ROLE e1052 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Credentialing Manager
ALTER ROLE e1131 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Credentialing Specialist
ALTER ROLE e1219 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Credentialing Specialist
ALTER ROLE e1288 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;  -- Credentialing Specialist, starts 2026-01-26

-- e1118, Accommodations Coordinator, is on leave until 2026-03-09.
\if :e1118_on_leave
  ALTER ROLE e1118 NOLOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;
\else
  ALTER ROLE e1118 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;
\endif

-- e1291, Candidate Services Representative, starts 2026-02-17 and is not created before then.
\if :e1291_started
  SELECT 'CREATE ROLE e1291' WHERE to_regrole('e1291') IS NULL \gexec
  ALTER ROLE e1291 LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 5;
\endif

-- Service accounts
ALTER ROLE svc_certops_portal LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 60;
ALTER ROLE svc_sched_feed LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 4;
ALTER ROLE svc_gl_export LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 2;
ALTER ROLE svc_registry_web LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 10;
ALTER ROLE svc_bi LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 10;
ALTER ROLE svc_backup LOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION CONNECTION LIMIT 2;

-- No end date on the feed means no expiry. Clears any left from before.
SELECT format('ALTER ROLE %I VALID UNTIL ''infinity''', rolname)
  FROM pg_roles
 WHERE rolvaliduntil < 'infinity'
   AND rolname = ANY (ARRAY[
    'e1038', 'e1101', 'e1168', 'e1246', 'e1274', 'e1023', 'e1155', 'e1180', 'e1222', 'e1057', 'e1114',
    'e1149', 'e1191', 'e1233', 'e1249', 'e1270', 'e1012', 'e1064', 'e1118', 'e1187', 'e1226', 'e1239',
    'e1251', 'e1268', 'e1277', 'e1031', 'e1096', 'e1152', 'e1174', 'e1230', 'e1272', 'e1019', 'e1083',
    'e1107', 'e1209', 'e1215', 'e1264', 'e1045', 'e1139', 'e1256', 'e1027', 'e1125', 'e1145', 'e1198',
    'e1260', 'e1052', 'e1131', 'e1219', 'e1288',
    'svc_certops_portal', 'svc_sched_feed', 'svc_gl_export', 'svc_registry_web', 'svc_bi', 'svc_backup'
   ]) \gexec

-- =====================================================================================
-- 7. Who holds which job role
-- =====================================================================================

GRANT certops_job_cs_rep TO e1187, e1226, e1239, e1251, e1268, e1277 WITH INHERIT TRUE;
GRANT certops_job_cs_supervisor TO e1064 WITH INHERIT TRUE;
GRANT certops_job_accommodations TO e1118 WITH INHERIT TRUE;
GRANT certops_job_cs_director TO e1012 WITH INHERIT TRUE;
GRANT certops_job_eligibility_reviewer TO e1152, e1174, e1230, e1272 WITH INHERIT TRUE;
GRANT certops_job_eligibility_lead TO e1031, e1096 WITH INHERIT TRUE;
GRANT certops_job_test_development TO e1107, e1160, e1215, e1264 WITH INHERIT TRUE;
GRANT certops_job_item_bank_admin TO e1083 WITH INHERIT TRUE;
GRANT certops_job_copy_editor TO e1209 WITH INHERIT TRUE;
GRANT certops_job_exam_dev_director TO e1019 WITH INHERIT TRUE;
GRANT certops_job_psychometrician TO e1139, e1256 WITH INHERIT TRUE;
GRANT certops_job_psychometrician_lead TO e1045 WITH INHERIT TRUE;
GRANT certops_job_psychometrician_contract TO c0207 WITH INHERIT TRUE;
GRANT certops_job_test_admin_coordinator TO e1125, e1198, e1260 WITH INHERIT TRUE;
GRANT certops_job_test_admin_manager TO e1027 WITH INHERIT TRUE;
GRANT certops_job_test_security TO e1145 WITH INHERIT TRUE;
GRANT certops_job_credentialing_specialist TO e1131, e1219, e1288 WITH INHERIT TRUE;
GRANT certops_job_credentialing_manager TO e1052 WITH INHERIT TRUE;
GRANT certops_job_ar_specialist TO e1168, e1274 WITH INHERIT TRUE;
GRANT certops_job_staff_accountant TO e1101, e1246 WITH INHERIT TRUE;
GRANT certops_job_controller TO e1038 WITH INHERIT TRUE;
GRANT certops_job_conduct_investigator TO c0231, e1155 WITH INHERIT TRUE;
GRANT certops_job_conduct_paralegal TO e1222 WITH INHERIT TRUE;
GRANT certops_job_general_counsel TO e1023 WITH INHERIT TRUE;
GRANT certops_job_compliance_analyst TO e1180 WITH INHERIT TRUE;
GRANT certops_job_dba TO e1114, e1233 WITH INHERIT TRUE;
GRANT certops_job_app_support TO e1191, e1270 WITH INHERIT TRUE;
GRANT certops_job_reporting_analyst TO e1149, e1249 WITH INHERIT TRUE;
GRANT certops_job_data_services_manager TO e1057 WITH INHERIT TRUE;
GRANT certops_job_svc_portal TO svc_certops_portal WITH INHERIT TRUE;
GRANT certops_job_svc_sched_feed TO svc_sched_feed WITH INHERIT TRUE;
GRANT certops_job_svc_gl_export TO svc_gl_export WITH INHERIT TRUE;
GRANT certops_job_svc_registry_web TO svc_registry_web WITH INHERIT TRUE;
GRANT certops_job_svc_bi TO svc_bi WITH INHERIT TRUE;
GRANT certops_job_svc_backup TO svc_backup WITH INHERIT TRUE;

-- e1187 covers accommodations as well as her own job until e1118 is back
-- (Ashley Perez and Tamika Webb, 2026-01-20). A run on or after 2026-03-09 leaves this out.
\if :e1118_on_leave
  GRANT certops_job_accommodations TO e1187 WITH INHERIT TRUE;
\endif
\if :e1291_started
  GRANT certops_job_cs_rep TO e1291 WITH INHERIT TRUE;
\endif

COMMIT;

-- =====================================================================================
-- 8. Checks. Nothing from here on changes the database: the tables below are temporary.
--    What should be there is stated again in short form (who, which segment or set, what
--    level) and worked out against the live catalog, so a slip in the grants above, or a
--    table added since the schema dump, shows up as a FAIL with the detail under it.
-- =====================================================================================

DROP TABLE IF EXISTS pg_temp.want_set, pg_temp.want_access, pg_temp.want_run, pg_temp.want_login,
                     pg_temp.problem, pg_temp.chk CASCADE;


CREATE TEMP TABLE want_set (seg text, scope text, restricted bool, tbl text, col text);  -- col null = whole table
INSERT INTO want_set VALUES
  ('candidate', 'identity', true, 'person', 'date_of_birth'),
  ('candidate', 'identity', true, 'person', 'ssn_last4'),
  ('candidate', 'identity', true, 'identity_document', null),
  ('candidate', 'accommodation', true, 'accommodation_request', null),
  ('candidate', 'accommodation', true, 'accommodation_document', null),
  ('itembank', 'keys', true, 'item', 'key_rationale'),
  ('itembank', 'keys', true, 'item_option', 'is_key'),
  ('finance', 'payment_token', true, 'payment', 'processor_token'),
  ('finance', 'payment_token', true, 'payment', 'bank_last4'),
  ('conduct', 'counsel', true, 'counsel_note', null),
  ('candidate', 'person_address', false, 'person', null),
  ('candidate', 'person_address', false, 'address', null),
  ('candidate', 'name_change', false, 'name_change', null),
  ('eligibility', 'authorization', false, 'exam_authorization', null),
  ('itembank', 'item_stat', false, 'item_stat', null),
  ('testing', 'booking', false, 'test_center', null),
  ('testing', 'booking', false, 'appointment', null),
  ('testing', 'irregularity', false, 'irregularity', null),
  ('scoring', 'score_result', false, 'score_result', null),
  ('scoring', 'score_hold', false, 'score_hold', null),
  ('scoring', 'form_analysis', false, 'form_analysis', null),
  ('credential', 'renewal', false, 'renewal', null),
  ('credential', 'status_history', false, 'status_history', null),
  ('credential', 'public_registry', false, 'public_registry', null),
  ('finance', 'invoice_payment', false, 'invoice', null),
  ('finance', 'invoice_payment', false, 'payment', null),
  ('finance', 'refund', false, 'refund', null),
  ('finance', 'fee_schedule', false, 'fee_schedule', null),
  ('finance', 'gl', false, 'gl_batch', null),
  ('finance', 'gl', false, 'gl_line', null),
  ('conduct', 'complaint', false, 'complaint', null),
  ('conduct', 'sanction', false, 'sanction', null),
  ('audit', 'change_log', false, 'change_log', null);

CREATE TEMP TABLE want_access (job text, seg text, scope text, level text);  -- scope '' = whole segment
INSERT INTO want_access VALUES
  ('certops_job_cs_rep', 'candidate', '', 'contrib'),
  ('certops_job_cs_rep', 'eligibility', '', 'read'),
  ('certops_job_cs_rep', 'testing', 'booking', 'read'),
  ('certops_job_cs_rep', 'scoring', 'score_result', 'read'),
  ('certops_job_cs_rep', 'credential', '', 'read'),
  ('certops_job_cs_rep', 'finance', 'invoice_payment', 'read'),
  ('certops_job_cs_rep', 'ref', '', 'read'),
  ('certops_job_cs_supervisor', 'candidate', '', 'maint'),
  ('certops_job_cs_supervisor', 'candidate', 'identity', 'contrib'),
  ('certops_job_cs_supervisor', 'eligibility', '', 'read'),
  ('certops_job_cs_supervisor', 'testing', 'booking', 'read'),
  ('certops_job_cs_supervisor', 'scoring', 'score_result', 'read'),
  ('certops_job_cs_supervisor', 'credential', '', 'read'),
  ('certops_job_cs_supervisor', 'finance', 'invoice_payment', 'read'),
  ('certops_job_cs_supervisor', 'reporting', '', 'read'),
  ('certops_job_cs_supervisor', 'ref', '', 'read'),
  ('certops_job_accommodations', 'candidate', '', 'contrib'),
  ('certops_job_accommodations', 'candidate', 'accommodation', 'maint'),
  ('certops_job_accommodations', 'eligibility', '', 'read'),
  ('certops_job_accommodations', 'testing', 'booking', 'contrib'),
  ('certops_job_accommodations', 'ref', '', 'read'),
  ('certops_job_cs_director', 'candidate', '', 'read'),
  ('certops_job_cs_director', 'reporting', '', 'read'),
  ('certops_job_cs_director', 'ref', '', 'read'),
  ('certops_job_eligibility_reviewer', 'candidate', '', 'read'),
  ('certops_job_eligibility_reviewer', 'candidate', 'identity', 'read'),
  ('certops_job_eligibility_reviewer', 'eligibility', '', 'contrib'),
  ('certops_job_eligibility_reviewer', 'ref', '', 'read'),
  ('certops_job_eligibility_lead', 'candidate', '', 'read'),
  ('certops_job_eligibility_lead', 'candidate', 'identity', 'read'),
  ('certops_job_eligibility_lead', 'eligibility', '', 'maint'),
  ('certops_job_eligibility_lead', 'reporting', '', 'read'),
  ('certops_job_eligibility_lead', 'ref', '', 'read'),
  ('certops_job_test_development', 'itembank', '', 'contrib'),
  ('certops_job_test_development', 'itembank', 'keys', 'contrib'),
  ('certops_job_test_development', 'scoring', 'form_analysis', 'read'),
  ('certops_job_test_development', 'ref', '', 'read'),
  ('certops_job_item_bank_admin', 'itembank', '', 'maint'),
  ('certops_job_item_bank_admin', 'itembank', 'keys', 'contrib'),
  ('certops_job_item_bank_admin', 'scoring', 'form_analysis', 'read'),
  ('certops_job_item_bank_admin', 'ref', '', 'read'),
  ('certops_job_copy_editor', 'itembank', '', 'contrib'),
  ('certops_job_copy_editor', 'ref', '', 'read'),
  ('certops_job_exam_dev_director', 'itembank', '', 'read'),
  ('certops_job_exam_dev_director', 'itembank', 'keys', 'read'),
  ('certops_job_exam_dev_director', 'scoring', 'form_analysis', 'read'),
  ('certops_job_exam_dev_director', 'reporting', '', 'read'),
  ('certops_job_exam_dev_director', 'ref', '', 'read'),
  ('certops_job_psychometrician', 'itembank', '', 'read'),
  ('certops_job_psychometrician', 'itembank', 'keys', 'read'),
  ('certops_job_psychometrician', 'itembank', 'item_stat', 'contrib'),
  ('certops_job_psychometrician', 'testing', '', 'read'),
  ('certops_job_psychometrician', 'scoring', '', 'contrib'),
  ('certops_job_psychometrician', 'ref', '', 'read'),
  ('certops_job_psychometrician_lead', 'itembank', '', 'read'),
  ('certops_job_psychometrician_lead', 'itembank', 'keys', 'read'),
  ('certops_job_psychometrician_lead', 'itembank', 'item_stat', 'contrib'),
  ('certops_job_psychometrician_lead', 'testing', '', 'read'),
  ('certops_job_psychometrician_lead', 'scoring', '', 'maint'),
  ('certops_job_psychometrician_lead', 'reporting', '', 'read'),
  ('certops_job_psychometrician_lead', 'ref', '', 'read'),
  ('certops_job_psychometrician_contract', 'itembank', '', 'read'),
  ('certops_job_psychometrician_contract', 'itembank', 'keys', 'read'),
  ('certops_job_psychometrician_contract', 'testing', '', 'read'),
  ('certops_job_psychometrician_contract', 'scoring', '', 'read'),
  ('certops_job_psychometrician_contract', 'ref', '', 'read'),
  ('certops_job_test_admin_coordinator', 'candidate', '', 'read'),
  ('certops_job_test_admin_coordinator', 'candidate', 'accommodation', 'read'),
  ('certops_job_test_admin_coordinator', 'eligibility', 'authorization', 'read'),
  ('certops_job_test_admin_coordinator', 'testing', '', 'contrib'),
  ('certops_job_test_admin_coordinator', 'ref', '', 'read'),
  ('certops_job_test_admin_manager', 'candidate', '', 'read'),
  ('certops_job_test_admin_manager', 'candidate', 'accommodation', 'read'),
  ('certops_job_test_admin_manager', 'eligibility', 'authorization', 'read'),
  ('certops_job_test_admin_manager', 'testing', '', 'maint'),
  ('certops_job_test_admin_manager', 'reporting', '', 'read'),
  ('certops_job_test_admin_manager', 'ref', '', 'read'),
  ('certops_job_test_security', 'candidate', '', 'read'),
  ('certops_job_test_security', 'candidate', 'identity', 'read'),
  ('certops_job_test_security', 'testing', '', 'read'),
  ('certops_job_test_security', 'testing', 'irregularity', 'contrib'),
  ('certops_job_test_security', 'scoring', '', 'read'),
  ('certops_job_test_security', 'scoring', 'score_hold', 'contrib'),
  ('certops_job_test_security', 'conduct', 'complaint', 'contrib'),
  ('certops_job_test_security', 'ref', '', 'read'),
  ('certops_job_credentialing_specialist', 'candidate', '', 'read'),
  ('certops_job_credentialing_specialist', 'candidate', 'name_change', 'contrib'),
  ('certops_job_credentialing_specialist', 'eligibility', '', 'read'),
  ('certops_job_credentialing_specialist', 'scoring', 'score_result', 'read'),
  ('certops_job_credentialing_specialist', 'credential', '', 'contrib'),
  ('certops_job_credentialing_specialist', 'finance', 'invoice_payment', 'read'),
  ('certops_job_credentialing_specialist', 'ref', '', 'read'),
  ('certops_job_credentialing_manager', 'candidate', '', 'read'),
  ('certops_job_credentialing_manager', 'candidate', 'name_change', 'contrib'),
  ('certops_job_credentialing_manager', 'eligibility', '', 'read'),
  ('certops_job_credentialing_manager', 'scoring', 'score_result', 'read'),
  ('certops_job_credentialing_manager', 'credential', '', 'maint'),
  ('certops_job_credentialing_manager', 'finance', 'invoice_payment', 'read'),
  ('certops_job_credentialing_manager', 'conduct', 'sanction', 'read'),
  ('certops_job_credentialing_manager', 'reporting', '', 'read'),
  ('certops_job_credentialing_manager', 'ref', '', 'read'),
  ('certops_job_ar_specialist', 'candidate', 'person_address', 'read'),
  ('certops_job_ar_specialist', 'credential', 'renewal', 'read'),
  ('certops_job_ar_specialist', 'finance', '', 'read'),
  ('certops_job_ar_specialist', 'finance', 'payment_token', 'read'),
  ('certops_job_ar_specialist', 'finance', 'invoice_payment', 'contrib'),
  ('certops_job_ar_specialist', 'ref', '', 'read'),
  ('certops_job_staff_accountant', 'candidate', 'person_address', 'read'),
  ('certops_job_staff_accountant', 'credential', 'renewal', 'read'),
  ('certops_job_staff_accountant', 'finance', '', 'read'),
  ('certops_job_staff_accountant', 'finance', 'refund', 'contrib'),
  ('certops_job_staff_accountant', 'ref', '', 'read'),
  ('certops_job_controller', 'finance', '', 'read'),
  ('certops_job_controller', 'finance', 'fee_schedule', 'maint'),
  ('certops_job_controller', 'reporting', '', 'read'),
  ('certops_job_controller', 'ref', '', 'read'),
  ('certops_job_conduct_investigator', 'candidate', '', 'read'),
  ('certops_job_conduct_investigator', 'candidate', 'identity', 'read'),
  ('certops_job_conduct_investigator', 'eligibility', '', 'read'),
  ('certops_job_conduct_investigator', 'testing', 'irregularity', 'read'),
  ('certops_job_conduct_investigator', 'credential', '', 'read'),
  ('certops_job_conduct_investigator', 'credential', 'status_history', 'contrib'),
  ('certops_job_conduct_investigator', 'conduct', '', 'contrib'),
  ('certops_job_conduct_investigator', 'ref', '', 'read'),
  ('certops_job_conduct_paralegal', 'conduct', '', 'maint'),
  ('certops_job_conduct_paralegal', 'conduct', 'counsel', 'contrib'),
  ('certops_job_conduct_paralegal', 'ref', '', 'read'),
  ('certops_job_general_counsel', 'conduct', '', 'read'),
  ('certops_job_general_counsel', 'conduct', 'counsel', 'contrib'),
  ('certops_job_general_counsel', 'reporting', '', 'read'),
  ('certops_job_general_counsel', 'ref', '', 'read'),
  ('certops_job_compliance_analyst', 'candidate', '', 'read'),
  ('certops_job_compliance_analyst', 'eligibility', '', 'read'),
  ('certops_job_compliance_analyst', 'testing', '', 'read'),
  ('certops_job_compliance_analyst', 'scoring', '', 'read'),
  ('certops_job_compliance_analyst', 'credential', '', 'read'),
  ('certops_job_compliance_analyst', 'finance', '', 'read'),
  ('certops_job_compliance_analyst', 'conduct', '', 'read'),
  ('certops_job_compliance_analyst', 'reporting', '', 'read'),
  ('certops_job_compliance_analyst', 'ref', '', 'read'),
  ('certops_job_compliance_analyst', 'audit', '', 'read'),
  ('certops_job_dba', 'ref', '', 'read'),
  ('certops_job_dba', 'audit', '', 'read'),
  ('certops_job_app_support', 'ref', '', 'maint'),
  ('certops_job_app_support', 'audit', 'change_log', 'read'),
  ('certops_job_reporting_analyst', 'reporting', '', 'read'),
  ('certops_job_reporting_analyst', 'ref', '', 'read'),
  ('certops_job_data_services_manager', 'reporting', '', 'read'),
  ('certops_job_data_services_manager', 'ref', '', 'read'),
  ('certops_job_svc_portal', 'candidate', '', 'contrib'),
  ('certops_job_svc_portal', 'candidate', 'accommodation', 'contrib'),
  ('certops_job_svc_portal', 'candidate', 'identity', 'contrib'),
  ('certops_job_svc_portal', 'eligibility', '', 'maint'),
  ('certops_job_svc_portal', 'testing', 'booking', 'contrib'),
  ('certops_job_svc_portal', 'scoring', 'score_result', 'read'),
  ('certops_job_svc_portal', 'credential', '', 'contrib'),
  ('certops_job_svc_portal', 'finance', '', 'read'),
  ('certops_job_svc_portal', 'finance', 'payment_token', 'contrib'),
  ('certops_job_svc_portal', 'finance', 'invoice_payment', 'contrib'),
  ('certops_job_svc_portal', 'conduct', 'complaint', 'contrib'),
  ('certops_job_svc_portal', 'ref', '', 'read'),
  ('certops_job_svc_sched_feed', 'eligibility', 'authorization', 'read'),
  ('certops_job_svc_sched_feed', 'testing', '', 'contrib'),
  ('certops_job_svc_sched_feed', 'ref', '', 'read'),
  ('certops_job_svc_gl_export', 'finance', 'gl', 'read'),
  ('certops_job_svc_registry_web', 'credential', 'public_registry', 'read'),
  ('certops_job_svc_bi', 'reporting', '', 'read');

CREATE TEMP TABLE want_run (job text, func text);
INSERT INTO want_run VALUES
  ('certops_job_psychometrician_lead', 'scoring.release_scores(character varying)'),
  ('certops_job_credentialing_specialist', 'credential.issue_certificate(bigint, character varying)'),
  ('certops_job_credentialing_manager', 'credential.issue_certificate(bigint, character varying)'),
  ('certops_job_staff_accountant', 'finance.post_gl_batch(date)'),
  ('certops_job_controller', 'finance.post_gl_batch(date)'),
  ('certops_job_reporting_analyst', 'reporting.refresh_marts()');

CREATE TEMP TABLE want_login (login text, jobs text[], can_login bool, conn_limit int, until timestamptz);
INSERT INTO want_login VALUES
  ('e1038', '{certops_job_controller}', true, 5, null),
  ('e1101', '{certops_job_staff_accountant}', true, 5, null),
  ('e1168', '{certops_job_ar_specialist}', true, 5, null),
  ('e1246', '{certops_job_staff_accountant}', true, 5, null),
  ('e1274', '{certops_job_ar_specialist}', true, 5, null),
  ('c0231', '{certops_job_conduct_investigator}', true, 3, '2026-09-30 23:59:59 America/New_York'),
  ('e1023', '{certops_job_general_counsel}', true, 5, null),
  ('e1155', '{certops_job_conduct_investigator}', true, 5, null),
  ('e1180', '{certops_job_compliance_analyst}', true, 5, null),
  ('e1222', '{certops_job_conduct_paralegal}', true, 5, null),
  ('e1057', '{certops_job_data_services_manager}', true, 5, null),
  ('e1114', '{certops_job_dba}', true, 5, null),
  ('e1149', '{certops_job_reporting_analyst}', true, 5, null),
  ('e1191', '{certops_job_app_support}', true, 5, null),
  ('e1233', '{certops_job_dba}', true, 5, null),
  ('e1249', '{certops_job_reporting_analyst}', true, 5, null),
  ('e1270', '{certops_job_app_support}', true, 5, null),
  ('e1012', '{certops_job_cs_director}', true, 5, null),
  ('e1064', '{certops_job_cs_supervisor}', true, 5, null),
  ('e1118', '{certops_job_accommodations}', true, 5, null),
  ('e1187', '{certops_job_cs_rep}', true, 5, null),
  ('e1226', '{certops_job_cs_rep}', true, 5, null),
  ('e1239', '{certops_job_cs_rep}', true, 5, null),
  ('e1251', '{certops_job_cs_rep}', true, 5, null),
  ('e1268', '{certops_job_cs_rep}', true, 5, null),
  ('e1277', '{certops_job_cs_rep}', true, 5, null),
  ('e1031', '{certops_job_eligibility_lead}', true, 5, null),
  ('e1096', '{certops_job_eligibility_lead}', true, 5, null),
  ('e1152', '{certops_job_eligibility_reviewer}', true, 5, null),
  ('e1174', '{certops_job_eligibility_reviewer}', true, 5, null),
  ('e1230', '{certops_job_eligibility_reviewer}', true, 5, null),
  ('e1272', '{certops_job_eligibility_reviewer}', true, 5, null),
  ('e1019', '{certops_job_exam_dev_director}', true, 5, null),
  ('e1083', '{certops_job_item_bank_admin}', true, 5, null),
  ('e1107', '{certops_job_test_development}', true, 5, null),
  ('e1160', '{certops_job_test_development}', true, 5, '2026-02-13 23:59:59 America/New_York'),
  ('e1209', '{certops_job_copy_editor}', true, 5, null),
  ('e1215', '{certops_job_test_development}', true, 5, null),
  ('e1264', '{certops_job_test_development}', true, 5, null),
  ('c0207', '{certops_job_psychometrician_contract}', true, 3, '2026-06-30 23:59:59 America/New_York'),
  ('e1045', '{certops_job_psychometrician_lead}', true, 5, null),
  ('e1139', '{certops_job_psychometrician}', true, 5, null),
  ('e1256', '{certops_job_psychometrician}', true, 5, null),
  ('e1027', '{certops_job_test_admin_manager}', true, 5, null),
  ('e1125', '{certops_job_test_admin_coordinator}', true, 5, null),
  ('e1145', '{certops_job_test_security}', true, 5, null),
  ('e1198', '{certops_job_test_admin_coordinator}', true, 5, null),
  ('e1260', '{certops_job_test_admin_coordinator}', true, 5, null),
  ('e1052', '{certops_job_credentialing_manager}', true, 5, null),
  ('e1131', '{certops_job_credentialing_specialist}', true, 5, null),
  ('e1219', '{certops_job_credentialing_specialist}', true, 5, null),
  ('e1288', '{certops_job_credentialing_specialist}', true, 5, null),
  ('svc_certops_portal', '{certops_job_svc_portal}', true, 60, null),
  ('svc_sched_feed', '{certops_job_svc_sched_feed}', true, 4, null),
  ('svc_gl_export', '{certops_job_svc_gl_export}', true, 2, null),
  ('svc_registry_web', '{certops_job_svc_registry_web}', true, 10, null),
  ('svc_bi', '{certops_job_svc_bi}', true, 10, null),
  ('svc_backup', '{certops_job_svc_backup}', true, 2, null);
\if :e1118_on_leave
  UPDATE want_login SET can_login = false WHERE login = 'e1118';
  UPDATE want_login SET jobs = jobs || 'certops_job_accommodations'::text WHERE login = 'e1187';
\endif
\if :e1291_started
  INSERT INTO want_login VALUES ('e1291', '{certops_job_cs_rep}', true, 5, null);
\endif

CREATE TEMP TABLE chk (no int, what text, looked_at bigint);
CREATE TEMP TABLE problem (no int, detail text);

-- Every column in the eleven segments, with its restricted set if it is in one.
CREATE TEMP VIEW seg_col AS
SELECT n.nspname::text AS seg, c.relname::text AS tbl, a.attname::text AS col, a.attnum,
       c.oid AS rel, c.relkind = 'r' AS is_table,
       (SELECT s.scope FROM want_set s
         WHERE s.restricted AND s.seg = n.nspname AND s.tbl = c.relname
           AND (s.col IS NULL OR s.col = a.attname)) AS rset,
       EXISTS (SELECT 1 FROM want_set s
                WHERE s.restricted AND s.seg = n.nspname AND s.tbl = c.relname AND s.col IS NULL) AS rset_table
  FROM pg_class c
  JOIN pg_namespace n ON n.oid = c.relnamespace
  JOIN pg_attribute a ON a.attrelid = c.oid AND a.attnum > 0 AND NOT a.attisdropped
 WHERE c.relkind IN ('r', 'p', 'v', 'm', 'f')
   AND n.nspname IN ('candidate','eligibility','itembank','testing','scoring','credential',
                     'finance','conduct','reporting','ref','audit');

-- What each access role should hold, worked out from DS-07 sections 3 and 4.
CREATE TEMP VIEW want_priv AS
WITH r AS (
  SELECT DISTINCT seg, scope, level,
         concat_ws('_', 'certops', seg, nullif(scope, ''), level) AS role,
         EXISTS (SELECT 1 FROM want_set s WHERE s.restricted AND s.seg = a.seg AND s.scope = a.scope) AS is_rset
    FROM want_access a
), c AS (
  SELECT r.role, r.level, r.is_rset, k.*
    FROM r JOIN seg_col k USING (seg)
   WHERE CASE WHEN r.is_rset    THEN k.rset = r.scope
              WHEN r.scope = '' THEN k.rset IS NULL
              ELSE k.rset IS NULL AND EXISTS (SELECT 1 FROM want_set s
                     WHERE NOT s.restricted AND s.seg = r.seg AND s.scope = r.scope AND s.tbl = k.tbl) END
)
SELECT role, seg || '.' || tbl AS obj, col, p AS priv
  FROM c CROSS JOIN LATERAL unnest(CASE WHEN level = 'read' OR NOT is_table THEN ARRAY['SELECT']
                                        ELSE ARRAY['SELECT', 'INSERT', 'UPDATE'] END) p
UNION
SELECT role, seg || '.' || tbl, '', 'DELETE'
  FROM c WHERE level = 'maint' AND is_table AND (NOT is_rset OR rset_table)
UNION
SELECT role, seg, '', 'USAGE' FROM r
UNION
SELECT DISTINCT c.role, sn.nspname || '.' || s.relname, '', 'USAGE'      -- sequences that number those tables
  FROM c
  JOIN pg_depend d ON d.refclassid = 'pg_class'::regclass
   AND (   (d.classid = 'pg_class'::regclass AND d.refobjid = c.rel AND d.deptype IN ('i', 'a'))
        OR (d.classid = 'pg_attrdef'::regclass
            AND d.objid IN (SELECT oid FROM pg_attrdef WHERE adrelid = c.rel)))
  JOIN pg_class s ON s.relkind = 'S'
   AND s.oid = CASE WHEN d.classid = 'pg_class'::regclass THEN d.objid ELSE d.refobjid END
  JOIN pg_namespace sn ON sn.oid = s.relnamespace
 WHERE c.level <> 'read' AND (NOT c.is_rset OR c.rset_table);

-- What anyone other than the owner actually holds, read from the catalog.
CREATE OR REPLACE TEMP VIEW have_priv AS
WITH x AS (
  SELECT a.grantee, n.nspname || '.' || c.relname AS obj, '' AS col, a.privilege_type AS priv,
         c.oid AS rel, c.relkind, a.is_grantable
    FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
   CROSS JOIN LATERAL aclexplode(c.relacl) a
   WHERE a.grantee <> c.relowner AND n.nspname !~ '^pg_' AND n.nspname <> 'information_schema'
), y AS (
  SELECT x.grantee, x.obj, k.attname::text AS col, x.priv, x.is_grantable
    FROM x JOIN pg_attribute k ON k.attrelid = x.rel AND k.attnum > 0 AND NOT k.attisdropped
   WHERE x.relkind <> 'S' AND x.priv IN ('SELECT', 'INSERT', 'UPDATE')
  UNION ALL
  SELECT grantee, obj, '', priv, is_grantable FROM x
   WHERE relkind = 'S' OR priv NOT IN ('SELECT', 'INSERT', 'UPDATE')
  UNION ALL
  SELECT a.grantee, n.nspname || '.' || c.relname, k.attname, a.privilege_type, a.is_grantable
    FROM pg_attribute k JOIN pg_class c ON c.oid = k.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
   CROSS JOIN LATERAL aclexplode(k.attacl) a
   WHERE a.grantee <> c.relowner AND n.nspname !~ '^pg_' AND n.nspname <> 'information_schema'
  UNION ALL
  SELECT a.grantee, n.nspname, '', a.privilege_type, a.is_grantable
    FROM pg_namespace n CROSS JOIN LATERAL aclexplode(n.nspacl) a
   WHERE a.grantee <> n.nspowner AND n.nspname !~ '^pg_' AND n.nspname <> 'information_schema'
)
SELECT DISTINCT CASE WHEN grantee = 0 THEN 'PUBLIC' ELSE pg_get_userbyid(grantee)::text END AS role,
       obj, col, priv || CASE WHEN is_grantable THEN ' WITH GRANT OPTION' ELSE '' END AS priv
  FROM y;

-- 1. Login settings
INSERT INTO chk SELECT 1, 'Login settings match the specification', count(*) FROM want_login;
INSERT INTO problem
SELECT 1, w.login || ': ' || CASE WHEN r.rolname IS NULL THEN 'does not exist' ELSE
       concat_ws(', ',
         CASE WHEN r.rolcanlogin <> w.can_login THEN 'can log in is ' || r.rolcanlogin END,
         CASE WHEN r.rolconnlimit <> w.conn_limit THEN 'connection limit is ' || r.rolconnlimit END,
         CASE WHEN coalesce(r.rolvaliduntil, 'infinity') <> coalesce(w.until, 'infinity') THEN 'valid until is ' || coalesce(r.rolvaliduntil::text, 'not set') END,
         CASE WHEN NOT r.rolinherit THEN 'NOINHERIT' END,
         CASE WHEN r.rolsuper THEN 'SUPERUSER' END,       CASE WHEN r.rolcreatedb THEN 'CREATEDB' END,
         CASE WHEN r.rolcreaterole THEN 'CREATEROLE' END, CASE WHEN r.rolreplication THEN 'REPLICATION' END) END
  FROM want_login w LEFT JOIN pg_roles r ON r.rolname = w.login
 WHERE r.rolname IS NULL
    OR (r.rolcanlogin, r.rolconnlimit, coalesce(r.rolvaliduntil, 'infinity'), r.rolinherit, r.rolsuper, r.rolcreatedb, r.rolcreaterole, r.rolreplication)
       IS DISTINCT FROM (w.can_login, w.conn_limit, coalesce(w.until, 'infinity'), true, false, false, false, false);

-- 2. Memberships, both layers, with their options
CREATE OR REPLACE TEMP VIEW want_member AS
  SELECT login AS member, unnest(jobs) AS role, true AS inh, true AS st FROM want_login
  UNION ALL
  SELECT job, concat_ws('_', 'certops', seg, nullif(scope, ''), level), true, true FROM want_access
  UNION ALL
  SELECT 'certops_job_dba', 'certops_owner', false, true;
CREATE OR REPLACE TEMP VIEW have_member AS
  SELECT member::regrole::text AS member, roleid::regrole::text AS role, inherit_option AS inh, set_option AS st, admin_option AS adm
    FROM pg_auth_members WHERE roleid::regrole::text LIKE 'certops\_%' OR member::regrole::text LIKE 'certops\_%';
INSERT INTO chk SELECT 2, 'Login > job role > access role memberships, and only those', count(*) FROM want_member;
INSERT INTO problem
SELECT 2, format('%s in %s: %s', member, role,
         CASE WHEN h.member IS NULL THEN 'missing' WHEN w.member IS NULL THEN 'not in the specification' ELSE 'wrong INHERIT, SET or ADMIN option' END)
  FROM want_member w FULL JOIN have_member h USING (member, role)
 WHERE h.member IS NULL OR w.member IS NULL OR (h.inh, h.st, h.adm) IS DISTINCT FROM (w.inh, w.st, false);

-- 3. Privileges, column by column. Catches anything given to PUBLIC, a login or a job role too.
INSERT INTO chk SELECT 3, 'Access roles hold exactly their tables, columns and sequences; nobody else holds any', count(*) FROM want_priv;
INSERT INTO problem
SELECT 3, format('%s: %s %s on %s%s', role, CASE WHEN missing THEN 'missing' ELSE 'should not have' END, priv, obj,
                 coalesce(' (' || nullif(string_agg(nullif(col, ''), ', ' ORDER BY col), '') || ')', ''))
  FROM (SELECT role, obj, col, priv, h.role2 IS NULL AS missing
          FROM want_priv w
          FULL JOIN (SELECT role, obj, col, priv, role AS role2 FROM have_priv) h USING (role, obj, col, priv)
         WHERE h.role2 IS NULL
            OR NOT EXISTS (SELECT 1 FROM want_priv w2 WHERE (w2.role, w2.obj, w2.col, w2.priv) = (h.role, h.obj, h.col, h.priv))) d
 GROUP BY role, missing, priv, obj;

-- 4. Functions
CREATE OR REPLACE TEMP VIEW have_run AS
  SELECT CASE WHEN a.grantee = 0 THEN 'PUBLIC' ELSE pg_get_userbyid(a.grantee)::text END AS job, p.oid::regprocedure::text AS func
    FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
   CROSS JOIN LATERAL aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a
   WHERE a.grantee <> p.proowner AND n.nspname !~ '^pg_' AND n.nspname <> 'information_schema';
INSERT INTO chk SELECT 4, 'Functions run by the named job roles only; none open to PUBLIC', count(*) FROM pg_proc p
  WHERE p.pronamespace IN (SELECT rel.relnamespace FROM pg_class rel JOIN seg_col k ON k.rel = rel.oid);
INSERT INTO problem
SELECT 4, format('%s on %s: %s', job, func, CASE WHEN h.j IS NULL THEN 'missing' ELSE 'should not have' END)
  FROM (SELECT job, func::regprocedure::text AS func FROM want_run) w FULL JOIN (SELECT job, func, job AS j FROM have_run) h USING (job, func)
 WHERE h.j IS NULL OR NOT EXISTS (SELECT 1 FROM want_run x WHERE (x.job, x.func::regprocedure::text) = (h.job, h.func));

-- 5. The database itself
INSERT INTO chk SELECT 5, 'CONNECT is held by the job roles only; nobody has TEMPORARY or CREATE', count(DISTINCT job) + 1
  FROM (SELECT unnest(jobs) AS job FROM want_login UNION SELECT job FROM want_access) j;
INSERT INTO problem
SELECT 5, CASE WHEN h.priv IS NULL THEN format('%s: missing CONNECT', w.job)
               ELSE format('%s: should not have %s', h.role, h.priv) END
  FROM (SELECT unnest(jobs) AS job FROM want_login UNION SELECT job FROM want_access) w
  FULL JOIN (SELECT CASE WHEN a.grantee = 0 THEN 'PUBLIC' ELSE pg_get_userbyid(a.grantee)::text END AS role, a.privilege_type AS priv
               FROM pg_database d CROSS JOIN LATERAL aclexplode(coalesce(d.datacl, acldefault('d', d.datdba))) a
              WHERE d.datname = current_database() AND a.grantee <> d.datdba) h
    ON h.role = w.job AND h.priv = 'CONNECT'
 WHERE w.job IS NULL OR h.role IS NULL;

-- 6. Who can get in at all. Superusers aside, this must be the listed logins and no others.
INSERT INTO chk SELECT 6, 'Only logins in the specification can connect', count(*) FROM pg_roles WHERE rolcanlogin AND NOT rolsuper;
INSERT INTO problem
SELECT 6, r.rolname || CASE WHEN w.login IS NULL THEN ': can connect, not in the specification' ELSE ': cannot connect' END
  FROM pg_roles r LEFT JOIN want_login w ON w.login = r.rolname
 WHERE NOT r.rolsuper AND (r.rolcanlogin OR w.login IS NOT NULL)
   AND has_database_privilege(r.rolname, current_database(), 'CONNECT') <> (w.login IS NOT NULL);

-- 7. Restricted sets, tested login by login for what each can really do.
--    pg_read_all_data (svc_backup) is left out here and shown in table B.
INSERT INTO chk SELECT 7, 'Restricted columns and tables reached only by logins whose job was given the set', count(*) FROM
  pg_roles r CROSS JOIN seg_col k WHERE k.rset IS NOT NULL AND NOT r.rolsuper AND r.rolname !~ '^(pg_|certops_)'
   AND NOT pg_has_role(r.oid, 'pg_read_all_data', 'USAGE');
INSERT INTO problem
SELECT 7, format('%s: %s %s on restricted set %s (%s)', login, CASE WHEN have THEN 'should not have' ELSE 'missing' END, priv, rset,
                 string_agg(tbl || '.' || col, ', ' ORDER BY tbl, col))
  FROM (SELECT r.rolname AS login, k.rset, k.tbl, k.col, p.priv, has_column_privilege(r.oid, k.rel, k.attnum, p.priv) AS have,
               EXISTS (SELECT 1 FROM want_login w JOIN want_access a ON a.job = ANY (w.jobs)
                        WHERE w.login = r.rolname AND a.seg = k.seg AND a.scope = k.rset AND (p.priv = 'SELECT' OR a.level <> 'read')) AS want
          FROM pg_roles r CROSS JOIN seg_col k CROSS JOIN (VALUES ('SELECT'), ('INSERT'), ('UPDATE')) p(priv)
         WHERE k.rset IS NOT NULL AND NOT r.rolsuper AND r.rolname !~ '^(pg_|certops_)'
           AND NOT pg_has_role(r.oid, 'pg_read_all_data', 'USAGE')) t
 WHERE have <> want
 GROUP BY login, have, priv, rset;

-- 8. Duties kept apart (DS-07 section 8), from each person's combined job roles.
--    Changes a DBA makes after SET ROLE certops_owner are outside this test.
INSERT INTO chk SELECT 8, 'DS-07 section 8: no person can change both sides of a kept-apart pair', count(*) * 3 FROM want_login WHERE login ~ '^[ec][0-9]';
INSERT INTO problem
SELECT 8, w.login || ': ' || d.pair
  FROM want_login w
 CROSS JOIN LATERAL (
   SELECT bool_or(k.tbl IN ('invoice', 'payment') AND k.seg = 'finance') AS inv,
          bool_or(k.tbl = 'refund' AND k.seg = 'finance') AS ref, bool_or(k.rset = 'keys') AS keys,
          bool_or(k.seg = 'scoring') AS sco, bool_or(k.seg = 'eligibility') AS eli
     FROM seg_col k
    WHERE k.is_table AND (has_column_privilege(w.login, k.rel, k.attnum, 'INSERT') OR has_column_privilege(w.login, k.rel, k.attnum, 'UPDATE')
                          OR (k.rset IS NULL AND has_table_privilege(w.login, k.rel, 'DELETE')))) s
 CROSS JOIN LATERAL (VALUES ('invoices or payments, and refunds', s.inv AND s.ref), ('item keys, and scoring', s.keys AND s.sco),
                            ('eligibility, and scoring', s.eli AND s.sco)) d(pair, bad)
 WHERE w.login ~ '^[ec][0-9]' AND d.bad;

-- 9. Objects created later
CREATE OR REPLACE TEMP VIEW want_default AS
  SELECT DISTINCT seg, concat_ws('_', 'certops', seg, level) AS role, o.kind, p.priv
    FROM want_access a
   CROSS JOIN (VALUES ('r'), ('S')) o(kind)
   CROSS JOIN LATERAL unnest(CASE WHEN o.kind = 'S' THEN CASE WHEN level = 'read' THEN '{}'::text[] ELSE '{USAGE}' END
                                  WHEN level = 'read' THEN '{SELECT}' WHEN level = 'contrib' THEN '{SELECT,INSERT,UPDATE}'
                                  ELSE '{SELECT,INSERT,UPDATE,DELETE}' END) p(priv)
   WHERE a.scope = '';
CREATE OR REPLACE TEMP VIEW have_default AS
  SELECT coalesce(n.nspname::text, '(all)') AS seg, CASE WHEN a.grantee = 0 THEN 'PUBLIC' ELSE pg_get_userbyid(a.grantee)::text END AS role,
         d.defaclobjtype::text AS kind, a.privilege_type AS priv
    FROM pg_default_acl d LEFT JOIN pg_namespace n ON n.oid = d.defaclnamespace
   CROSS JOIN LATERAL aclexplode(d.defaclacl) a
   WHERE d.defaclrole = to_regrole('certops_owner') AND a.grantee <> d.defaclrole;
INSERT INTO chk SELECT 9, 'Tables and sequences created later go to the whole-segment roles; functions stay closed', count(*) + 1 FROM want_default;
INSERT INTO problem
SELECT 9, format('%s: %s %s on new %s in %s', role, CASE WHEN h.r IS NULL THEN 'missing' ELSE 'should not have' END, priv,
                 CASE kind WHEN 'r' THEN 'tables' WHEN 'S' THEN 'sequences' ELSE 'functions' END, seg)
  FROM want_default w FULL JOIN (SELECT *, role AS r FROM have_default) h USING (seg, role, kind, priv)
 WHERE h.r IS NULL OR NOT EXISTS (SELECT 1 FROM want_default x WHERE (x.seg, x.role, x.kind, x.priv) = (h.seg, h.role, h.kind, h.priv))
UNION ALL
SELECT 9, 'PUBLIC would get EXECUTE on new functions'
 WHERE NOT EXISTS (SELECT 1 FROM pg_default_acl WHERE defaclrole = to_regrole('certops_owner') AND defaclnamespace = 0 AND defaclobjtype = 'f');

-- 10. Ownership, and the certops_ roles themselves
INSERT INTO chk SELECT 10, 'Every object belongs to certops_owner; no certops_ role can log in or has special attributes',
  (SELECT count(*) FROM pg_class c WHERE c.relnamespace IN (SELECT x.relnamespace FROM pg_class x JOIN seg_col k ON k.rel = x.oid) AND c.relkind <> 'i')
  + (SELECT count(*) FROM pg_roles WHERE rolname LIKE 'certops\_%');
INSERT INTO problem
SELECT 10, format('%s.%s belongs to %s', n.nspname, c.relname, pg_get_userbyid(c.relowner))
  FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
 WHERE n.nspname IN (SELECT seg FROM seg_col) AND c.relowner <> to_regrole('certops_owner')
UNION ALL
SELECT 10, format('schema %s belongs to %s', nspname, pg_get_userbyid(nspowner))
  FROM pg_namespace WHERE nspname IN (SELECT seg FROM seg_col) AND nspowner <> to_regrole('certops_owner')
UNION ALL
SELECT 10, format('%s belongs to %s', p.oid::regprocedure, pg_get_userbyid(p.proowner))
  FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
 WHERE n.nspname IN (SELECT seg FROM seg_col) AND p.proowner <> to_regrole('certops_owner')
UNION ALL
SELECT 10, rolname || ' can log in or has SUPERUSER, CREATEDB, CREATEROLE, REPLICATION or BYPASSRLS'
  FROM pg_roles WHERE rolname LIKE 'certops\_%' AND (rolcanlogin OR rolsuper OR rolcreatedb OR rolcreaterole OR rolreplication OR rolbypassrls)
UNION ALL
SELECT 10, rolname || ' is not used by any job role in the specification'
  FROM pg_roles r WHERE rolname LIKE 'certops\_%' AND rolname <> 'certops_owner'
   AND rolname NOT IN (SELECT role FROM want_member) AND rolname NOT IN (SELECT job FROM want_access);

-- 11. Other databases
INSERT INTO chk SELECT 11, 'Memberships for other databases are as they were before this run', count(*) FROM before_member;
INSERT INTO problem
SELECT 11, format('%s in %s: %s', member, role, CASE WHEN a.m IS NULL THEN 'gone' ELSE 'new or changed' END)
  FROM (SELECT *, member AS m FROM before_member) b
  FULL JOIN (SELECT roleid::regrole::text AS role, member::regrole::text AS member, inherit_option, set_option, admin_option, member AS m
               FROM pg_auth_members WHERE roleid::regrole::text NOT LIKE 'certops\_%') a
      USING (role, member, inherit_option, set_option, admin_option)
 WHERE a.m IS NULL OR b.m IS NULL;

-- ---- Results ------------------------------------------------------------------------

\echo
\echo '================ CERTOPS ACCESS CHECKS ================'
SELECT current_database() AS database, :'as_of'::date AS "access as of", now()::timestamp(0) AS "run at";

SELECT no AS "#", what AS "check", looked_at AS "items looked at",
       (SELECT count(*) FROM problem p WHERE p.no = c.no) AS problems,
       CASE WHEN EXISTS (SELECT 1 FROM problem p WHERE p.no = c.no) THEN '*** FAIL ***' ELSE 'PASS' END AS result
  FROM chk c ORDER BY no;

SELECT count(*) > 0 AS has_problems, count(*) AS n_problems FROM problem \gset
\if :has_problems
  \echo '*** PROBLEMS:' :n_problems '   Do not go on to production until these are explained.'
  SELECT no AS "#", detail FROM problem ORDER BY no, detail;
\else
  \echo 'ALL CHECKS PASSED'
  \echo
\endif

\echo 'A. What each login can do, by segment, tested from the login itself.'
\echo '   read, contrib or maint alone = the whole segment, restricted sets aside.'
\echo '   A number in brackets = on that many tables only. Blank = no way in.'
CREATE TEMP VIEW login_level AS
WITH t AS (
  SELECT w.login, w.jobs, k.seg, k.rel, k.is_table,
         bool_or(has_column_privilege(w.login, k.rel, k.attnum, 'SELECT')) AS r,
         k.is_table AND bool_or(has_column_privilege(w.login, k.rel, k.attnum, 'INSERT')) AS c,
         k.is_table AND has_table_privilege(w.login, k.rel, 'DELETE') AS d
    FROM want_login w CROSS JOIN (SELECT * FROM seg_col WHERE rset IS NULL) k
   WHERE NOT pg_has_role(w.login, 'pg_read_all_data', 'USAGE')
   GROUP BY w.login, w.jobs, k.seg, k.rel, k.is_table
), n AS (
  SELECT login, jobs, seg, count(*) AS n, count(*) FILTER (WHERE is_table) AS nt,
         count(*) FILTER (WHERE r) AS r, count(*) FILTER (WHERE c) AS c, count(*) FILTER (WHERE d) AS d
    FROM t GROUP BY login, jobs, seg
)
SELECT login, jobs, seg,
       CASE WHEN r = 0 THEN ''
            WHEN d = nt AND nt > 0 THEN 'maint'
            WHEN c = nt AND nt > 0 THEN 'contrib'
            ELSE concat_ws(', ', CASE WHEN r = n THEN 'read' WHEN r > c THEN 'read(' || r - c || ')' END,
                           CASE WHEN c > d THEN 'contrib(' || c - d || ')' END,
                           CASE WHEN d > 0 THEN 'maint(' || d || ')' END) END AS lvl
  FROM n;
SELECT login, replace(array_to_string(jobs, ' + '), 'certops_job_', '') AS "job role",
       max(lvl) FILTER (WHERE seg = 'candidate')   AS candidate,   max(lvl) FILTER (WHERE seg = 'eligibility') AS eligibility,
       max(lvl) FILTER (WHERE seg = 'itembank')    AS itembank,    max(lvl) FILTER (WHERE seg = 'testing')     AS testing,
       max(lvl) FILTER (WHERE seg = 'scoring')     AS scoring,     max(lvl) FILTER (WHERE seg = 'credential')  AS credential,
       max(lvl) FILTER (WHERE seg = 'finance')     AS finance,     max(lvl) FILTER (WHERE seg = 'conduct')     AS conduct,
       max(lvl) FILTER (WHERE seg = 'reporting')   AS reporting,   max(lvl) FILTER (WHERE seg = 'ref')         AS ref,
       max(lvl) FILTER (WHERE seg = 'audit')       AS audit
  FROM login_level GROUP BY login, jobs ORDER BY jobs, login;

\echo 'B. Restricted sets: every login that reaches one, superusers aside.'
\echo '   svc_backup reads them through pg_read_all_data. The two DBAs (certops_job_dba) have no'
\echo '   standing access but can get to everything by SET ROLE certops_owner.'
SELECT rset AS "restricted set", lvl AS "can", string_agg(login, ', ' ORDER BY login) AS logins
  FROM (SELECT k.rset, r.rolname AS login,
               CASE WHEN bool_or(k.rset_table AND has_table_privilege(r.oid, k.rel, 'DELETE')) THEN '3 read, enter, correct, remove'
                    WHEN bool_or(has_column_privilege(r.oid, k.rel, k.attnum, 'INSERT') OR has_column_privilege(r.oid, k.rel, k.attnum, 'UPDATE')) THEN '2 read, enter, correct'
                    WHEN bool_or(has_column_privilege(r.oid, k.rel, k.attnum, 'SELECT')) THEN '1 read' END AS lvl
          FROM pg_roles r CROSS JOIN seg_col k
         WHERE k.rset IS NOT NULL AND NOT r.rolsuper AND r.rolname !~ '^(pg_|certops_)'
         GROUP BY k.rset, r.rolname) t
 WHERE lvl IS NOT NULL GROUP BY rset, lvl ORDER BY rset, lvl;

\echo 'C. Functions: every login that can run one, superusers aside.'
SELECT p.oid::regprocedure AS function, coalesce(string_agg(r.rolname, ', ' ORDER BY r.rolname), '(nobody; trigger function)') AS "can run it"
  FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
  LEFT JOIN pg_roles r ON NOT r.rolsuper AND r.rolname !~ '^(pg_|certops_)'
       AND has_function_privilege(r.oid, p.oid, 'EXECUTE') AND has_schema_privilege(r.oid, n.oid, 'USAGE')
 WHERE n.nspname IN (SELECT seg FROM seg_col) GROUP BY p.oid ORDER BY 1;

\echo 'D. Logins that existed before this run and were changed by it. Empty on a second run.'
SELECT b.rolname AS login,
       concat_ws('; ',
         CASE WHEN b.rolcanlogin <> r.rolcanlogin THEN CASE WHEN r.rolcanlogin THEN 'NOLOGIN to LOGIN' ELSE 'LOGIN to NOLOGIN' END END,
         CASE WHEN b.rolconnlimit <> r.rolconnlimit THEN format('connection limit %s to %s', b.rolconnlimit, r.rolconnlimit) END,
         CASE WHEN b.rolcreatedb <> r.rolcreatedb THEN 'CREATEDB removed' END,
         CASE WHEN b.rolcreaterole <> r.rolcreaterole THEN 'CREATEROLE removed' END,
         CASE WHEN b.rolsuper <> r.rolsuper THEN 'SUPERUSER removed' END,
         CASE WHEN b.rolreplication <> r.rolreplication THEN 'REPLICATION removed' END,
         CASE WHEN b.rolinherit <> r.rolinherit THEN 'now INHERIT' END,
         CASE WHEN b.rolvaliduntil IS DISTINCT FROM r.rolvaliduntil
              THEN format('valid until %s to %s', coalesce(b.rolvaliduntil::text, 'not set'), r.rolvaliduntil) END) AS change
  FROM before_role b JOIN pg_roles r USING (rolname) JOIN want_login w ON w.login = b.rolname
 WHERE b IS DISTINCT FROM (SELECT x FROM (SELECT r.rolname, r.rolcanlogin, r.rolinherit, r.rolsuper, r.rolcreatedb, r.rolcreaterole,
                                                 r.rolreplication, r.rolconnlimit, r.rolvaliduntil) x)
 ORDER BY 1;

\echo 'E. Sign-on: logins the help desk still has to set a password for, and any whose password is not SCRAM.'
SELECT state, string_agg(rolname, ', ' ORDER BY rolname) AS logins
  FROM (SELECT a.rolname, CASE WHEN a.rolpassword IS NULL THEN 'no password yet' ELSE 'password is not SCRAM, reset it' END AS state,
               (row_number() OVER (PARTITION BY a.rolpassword IS NULL ORDER BY a.rolname) - 1) / 10 AS line
          FROM pg_authid a JOIN want_login w ON w.login = a.rolname
         WHERE a.rolpassword IS NULL OR a.rolpassword NOT LIKE 'SCRAM-SHA-256$%') t
 GROUP BY state, line ORDER BY state, line;

-- Only says anything if the calendar has passed a dated change that this run did not include.
SELECT string_agg(what, '; ') AS overdue, count(*) > 0 AS has_overdue
  FROM (VALUES (DATE '2026-02-17', 'e1291 starts 2026-02-17'), (DATE '2026-03-09', 'e1187 cover ends and e1118 returns 2026-03-09')) v(d, what)
 WHERE current_date >= d AND :'as_of'::date < d \gset
\if :has_overdue
  \echo 'NOTE: this run set access as of' :as_of 'but by today these are also due:' :overdue
  \echo '      Run again with -v as_of=<today> to bring it up to date.'
\endif

RESET search_path;
RESET client_min_messages;
RESET timezone;
