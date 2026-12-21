-- =====================================================================
-- KEDW-0042  Service area: rollback
-- PostgreSQL 16
--
--   psql -v ON_ERROR_STOP=1 -d <database> -f KEDW-0042_service_rollback.sql
--
-- One transaction. Removes the tables, views and version row that
-- KEDW-0042_service_deploy.sql added, with any data loaded into them.
-- Grants, indexes, sequences and comments go with their objects.
-- Rows the loads wrote to etl.load_batch stay.
--
-- Before running it after go-live, save dw.dim_unit, dw.dim_route and
-- dw.fact_unit_month. LiftLog keeps current values only, so their history
-- cannot be loaded again. Everything else can.
--
-- There is no CASCADE: if something built later depends on these objects,
-- the script stops and changes nothing.
-- =====================================================================

BEGIN;

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM etl.schema_version WHERE change_no = 'KEDW-0042') THEN
        RAISE EXCEPTION 'KEDW-0042 is not deployed in database %. Nothing was changed.', current_database();
    END IF;
END $$;

DROP VIEW rpt.unit_month;
DROP VIEW rpt.ticket_fault;
DROP VIEW rpt.ticket_labor;
DROP VIEW rpt.service_ticket;
DROP VIEW rpt.ticket_text;
DROP VIEW rpt.ticket_profile;
DROP VIEW rpt.fault;
DROP VIEW rpt.route;
DROP VIEW rpt.unit;
DROP VIEW rpt.month_end_date;
DROP VIEW rpt.closed_date;
DROP VIEW rpt.scheduled_date;
DROP VIEW rpt.received_time;
DROP VIEW rpt.received_date;

DROP TABLE dw.fact_unit_month;
DROP TABLE dw.fact_ticket_fault;
DROP TABLE dw.fact_ticket_labor;
DROP TABLE dw.fact_service_ticket;

DROP TABLE dw.dim_ticket_text;
DROP TABLE dw.dim_ticket_profile;
DROP TABLE dw.dim_fault;
DROP TABLE dw.dim_route;
DROP TABLE dw.dim_unit;
DROP TABLE dw.dim_time_of_day;

DELETE FROM etl.schema_version WHERE change_no = 'KEDW-0042';

COMMIT;
