-- Script:           U26_1_003__cross_connection_control.sql
-- Work order:       WO-26-0118
-- Author:           Dakota Bell             Reviewer: Hassan Hawkins
-- Date:             2026-01-12
-- Purpose:          Removes the cross-connection control module and returns the database to
--                   the release 26.0 baseline, whether or not the companion script has run.
-- Rollback:         None. This script reverses V26_1_003__cross_connection_control.sql
--                   and V26_1_003_nt__cross_connection_control.sql.
--
-- All assemblies, testers, tests and notices entered since the deployment are lost.
-- If CCC_NC rates have been loaded or fees posted, the first DELETE fails on a foreign key
-- and nothing is changed. Those rows are client billing data, and what happens to them must
-- be decided before this script can be used.

BEGIN;
SET LOCAL ROLE db_owner;
SET LOCAL lock_timeout = '5s';
SET LOCAL client_min_messages = warning;

-- reference row added to an existing table
DELETE FROM billing.charge_type WHERE charge_type_code = 'CCC_NC';

-- column added to an existing table (its index, if built, goes with it)
ALTER TABLE billing.account_charge DROP CONSTRAINT fk_account_charge__ccc_notice;
ALTER TABLE billing.account_charge DROP COLUMN ccc_notice_id;

-- views
DROP VIEW billing.ccc_annual_summary_v;
DROP VIEW billing.overdue_assembly_contact_v;
DROP VIEW billing.overdue_assembly_v;

-- functions
DROP FUNCTION billing.search_assemblies(bigint, varchar, varchar);
DROP FUNCTION billing.post_ccc_fees(bigint, date);
DROP FUNCTION billing.issue_ccc_notices(bigint, date);

-- tables, children first (triggers, policies and indexes go with them)
DROP TABLE billing.ccc_notice;
DROP TABLE billing.backflow_failed_component;
DROP TABLE billing.backflow_test;
DROP FUNCTION billing.set_next_test_due_date();     -- used by the trigger on backflow_test
DROP TABLE billing.backflow_assembly;
DROP TABLE billing.tester;
DROP TABLE billing.assembly_type;

COMMIT;
