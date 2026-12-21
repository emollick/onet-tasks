-- Script:           V26_1_003_nt__cross_connection_control.sql
-- Work order:       WO-26-0118
-- Author:           Dakota Bell             Reviewer: Hassan Hawkins
-- Date:             2026-01-12
-- Purpose:          Companion to V26_1_003: builds the index on account_charge.ccc_notice_id
--                   without blocking writes, then validates the foreign key.
-- Rollback:         U26_1_003__cross_connection_control.sql
--
-- Run after V26_1_003__cross_connection_control.sql has committed, under the deployment
-- login, outside a transaction (not with psql --single-transaction).
-- If the index build is interrupted it leaves an invalid index. As db_owner, run
-- DROP INDEX CONCURRENTLY billing.ix_account_charge__ccc_notice_id; then run this script again.

SET ROLE db_owner;

CREATE INDEX CONCURRENTLY ix_account_charge__ccc_notice_id
    ON billing.account_charge (tenant_id, ccc_notice_id);

RESET ROLE;

ALTER TABLE billing.account_charge VALIDATE CONSTRAINT fk_account_charge__ccc_notice;
