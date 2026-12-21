-- Rollback for V26_1_003 cross-connection control
-- D. Bell  01/08/2026

DROP TABLE billing.assembly_types CASCADE;
DROP TABLE billing.testers CASCADE;
DROP TABLE billing.backflow_assemblies CASCADE;
DROP TABLE billing.backflow_tests CASCADE;
DROP TABLE billing.ccc_notices CASCADE;

DROP FUNCTION billing.issue_ccc_notices(int, date);
DROP FUNCTION billing.post_ccc_fees(int, date);
