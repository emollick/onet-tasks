-- =====================================================================
-- KEDW-0042  Service area: LiftLog tickets, hours, faults and month-end units
-- PostgreSQL 16. Needs KEDW-0041.
--
--   psql -v ON_ERROR_STOP=1 -d <database> -f KEDW-0042_service_deploy.sql
--
-- One transaction. Undo with KEDW-0042_service_rollback.sql.
-- Existing tables and views are not changed.
--
-- New dimensions                      Filled by
--   dw.dim_time_of_day     fixed      this script
--   dw.dim_unit            type 2     load
--   dw.dim_route           type 2     load
--   dw.dim_fault           type 1     load
--   dw.dim_ticket_profile  type 1     load, combinations as they turn up
--   dw.dim_ticket_text     type 1     load, one row per ticket
-- New facts
--   dw.fact_service_ticket            one row per ticket, updated as it moves
--   dw.fact_ticket_labor              one row per labor line
--   dw.fact_ticket_fault              one row per fault listed on a ticket
--   dw.fact_unit_month                one row per unit under contract per month end
-- Existing dimensions used
--   dim_date, dim_branch, dim_customer, dim_building, dim_contract,
--   dim_employee, dim_pay_type
--
-- Where each report in service_reporting_requirements.docx comes from
--    1 Callback rate        fact_service_ticket over fact_unit_month
--    2 Response time        fact_service_ticket
--    3 Entrapment log       fact_service_ticket with dim_ticket_text
--    4 Repeat callbacks     fact_service_ticket
--    5 Fault ranking        fact_ticket_fault (main cause also on fact_service_ticket)
--    6 Time out of service  fact_service_ticket
--    7 Service hours        fact_ticket_labor
--    8 PM completion        fact_service_ticket by scheduled date
--    9 Open ticket list     fact_service_ticket where is_open
--   10 Contract review      fact_service_ticket, fact_ticket_labor and the
--                           existing fact_invoice_line, by contract_no
--
-- Rules for the load that apply to more than one table
--   * Order: dimensions, fact_service_ticket, then fact_ticket_labor and
--     fact_ticket_fault, which copy their keys from the ticket row.
--     fact_unit_month is loaded once a month.
--   * Type 2 dates: valid_from and valid_to are both inclusive. A new version
--     starts on the day of the change and the old one ends the day before. The
--     first version of a unit or route starts 1900-01-01 so that tickets back
--     to January 2024 find it.
--   * Type 2 keys on a ticket are the versions valid on the date of
--     received_at, and stay so when the ticket is updated later.
--   * When a ticket changes (unit filled in, status, type, customer, contract
--     or route corrected), refresh its labor and fault rows as well.
--   * Timestamps are local Chicago time, as LiftLog stores them.
--   * updated_at is when the warehouse row was last changed, not the LiftLog
--     column of the same name.
-- =====================================================================

BEGIN;

DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM etl.schema_version WHERE change_no = 'KEDW-0042') THEN
        RAISE EXCEPTION 'KEDW-0042 is already deployed in database %. Nothing was changed.', current_database();
    END IF;
    IF NOT EXISTS (SELECT 1 FROM etl.schema_version WHERE change_no = 'KEDW-0041') THEN
        RAISE EXCEPTION 'KEDW-0041 (LiftLog landing tables) is missing from database %. Deploy it first. Nothing was changed.', current_database();
    END IF;
END $$;

-- ---------------------------------------------------------------------
-- dw dimensions
-- ---------------------------------------------------------------------
CREATE TABLE dw.dim_time_of_day (
    time_of_day_key  integer     NOT NULL,           -- hhmm, 0 to 2359
    time_of_day      time,
    hour_of_day      smallint,
    hour_name        varchar(14) NOT NULL,
    shift_band       varchar(14) NOT NULL,
    CONSTRAINT pk_dim_time_of_day PRIMARY KEY (time_of_day_key),
    CONSTRAINT uq_dim_time_of_day_time_of_day UNIQUE (time_of_day)
);
COMMENT ON TABLE dw.dim_time_of_day IS
    'Fixed, filled by KEDW-0042. One row per minute of the day. Key is hhmm as a number: 0 is midnight, 730 is 7:30 am, 1605 is 4:05 pm.';
COMMENT ON COLUMN dw.dim_time_of_day.hour_of_day IS '0 to 23. Sort hour_name by this column.';
COMMENT ON COLUMN dw.dim_time_of_day.shift_band IS
    'Service department bands, by the clock only: Day 7:30 am to 3:59 pm, Evening 4:00 pm to 11:59 pm, Overnight midnight to 7:29 am. '
    'Weekends and holidays come from the date, not from here.';

INSERT INTO dw.dim_time_of_day (time_of_day_key, hour_name, shift_band) VALUES
    (-1, 'Unknown', 'Unknown'),
    (-2, 'Not applicable', 'Not applicable');

INSERT INTO dw.dim_time_of_day (time_of_day_key, time_of_day, hour_of_day, hour_name, shift_band)
SELECT (extract(hour FROM m) * 100 + extract(minute FROM m))::integer,
       m::time,
       extract(hour FROM m)::smallint,
       to_char(m, 'FMHH12 am'),
       CASE WHEN m::time < time '07:30' THEN 'Overnight'
            WHEN m::time < time '16:00' THEN 'Day'
            ELSE 'Evening' END
FROM generate_series(timestamp '2000-01-01 00:00', timestamp '2000-01-01 23:59', interval '1 minute') AS m;

CREATE TABLE dw.dim_unit (
    unit_key           integer GENERATED BY DEFAULT AS IDENTITY,
    unit_id            integer     NOT NULL,
    building_no        varchar(8),
    unit_name          varchar(20) NOT NULL,         -- Car 3, FRT 1, ESC 2
    city_no            varchar(12),
    serial_no          varchar(20),
    installed_year     smallint,
    unit_type_code     varchar(3)  NOT NULL,
    unit_type_name     varchar(30) NOT NULL,
    manufacturer       varchar(30) NOT NULL,
    controller         varchar(30),
    capacity_lb        integer,
    speed_fpm          integer,
    landings           smallint,
    modernized_year    smallint,
    pm_frequency_code  varchar(3)  NOT NULL,
    pm_frequency_name  varchar(30) NOT NULL,
    unit_status_code   varchar(3)  NOT NULL,
    unit_status_name   varchar(30) NOT NULL,
    valid_from         date        NOT NULL,
    valid_to           date        NOT NULL DEFAULT DATE '9999-12-31',
    is_current         boolean     NOT NULL DEFAULT true,
    row_hash           char(32),
    load_batch_id      integer     NOT NULL,
    loaded_at          timestamptz NOT NULL DEFAULT now(),
    updated_at         timestamptz,
    CONSTRAINT pk_dim_unit PRIMARY KEY (unit_key),
    CONSTRAINT uq_dim_unit_unit_id_valid_from UNIQUE (unit_id, valid_from),
    CONSTRAINT ck_dim_unit_valid_dates CHECK (valid_to >= valid_from),
    CONSTRAINT fk_dim_unit_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
CREATE UNIQUE INDEX uq_dim_unit_current ON dw.dim_unit (unit_id) WHERE is_current;
COMMENT ON TABLE dw.dim_unit IS
    'Type 2 on unit_type_code, manufacturer, controller, capacity_lb, speed_fpm, landings, modernized_year, pm_frequency_code and unit_status_code. '
    'Type 1 on city_no, serial_no, installed_year, unit_name and building_no: correct them on every version of the unit, not only the current one. '
    'Natural key unit_id (LiftLog). Customer, contract and route are not here; they are keys on the facts, as they stood at the time.';
COMMENT ON COLUMN dw.dim_unit.unit_id IS 'LiftLog unit number, never reused. The two fixed rows carry -1 and -2. Follow one unit across its versions by unit_id, not unit_key.';
COMMENT ON COLUMN dw.dim_unit.building_no IS 'For labeling, since most buildings have a Car 1. A unit does not move, so a change is a correction (type 1).';
COMMENT ON COLUMN dw.dim_unit.city_no IS 'City of Chicago elevator number. Null for suburban and Indiana units.';
COMMENT ON COLUMN dw.dim_unit.unit_type_code IS
    'LiftLog unit_type. Names: TR Traction, geared; GL Traction, gearless; MR Machine room-less; HY Hydraulic; FR Freight; ES Escalator; WL Wheelchair lift.';
COMMENT ON COLUMN dw.dim_unit.controller IS 'Controller on the unit in this version. LiftLog leaves it blank on wheelchair lifts; load those as null.';
COMMENT ON COLUMN dw.dim_unit.capacity_lb IS 'Rated load. Null on escalators.';
COMMENT ON COLUMN dw.dim_unit.modernized_year IS 'Year of the last modernization as of this version. Null if never modernized.';
COMMENT ON COLUMN dw.dim_unit.pm_frequency_code IS
    'LiftLog pm_freq. Names: S Twice a month; M Monthly; B Every two months; Q Quarterly. Blank when not under contract: load n/a, Not applicable.';
COMMENT ON COLUMN dw.dim_unit.unit_status_code IS 'LiftLog units.status. Names: A Active, under contract; O Out of contract; R Removed.';
COMMENT ON COLUMN dw.dim_unit.valid_from IS
    'First day this version applied, inclusive. For a change, use the date of LiftLog updated_at. '
    'LiftLog keeps current values only, so history starts with the first load. '
    'Where Service knows what was there before, add the earlier version by hand and move this date forward on the later one, before the tickets are loaded.';
COMMENT ON COLUMN dw.dim_unit.valid_to IS 'Last day this version applied, inclusive. 9999-12-31 while current.';

INSERT INTO dw.dim_unit (unit_key, unit_id, building_no, unit_name, unit_type_code, unit_type_name, manufacturer, controller,
                         pm_frequency_code, pm_frequency_name, unit_status_code, unit_status_name, valid_from, load_batch_id)
OVERRIDING SYSTEM VALUE VALUES
    (-1, -1, '?',   'Unknown',        '?',   'Unknown',        'Unknown',        'Unknown',
             '?',   'Unknown',        '?',   'Unknown',        DATE '1900-01-01', 0),
    (-2, -2, 'n/a', 'Not applicable', 'n/a', 'Not applicable', 'Not applicable', 'Not applicable',
             'n/a', 'Not applicable', 'n/a', 'Not applicable', DATE '1900-01-01', 0);

CREATE TABLE dw.dim_route (
    route_key                   integer GENERATED BY DEFAULT AS IDENTITY,
    route_no                    varchar(4)  NOT NULL,
    route_name                  varchar(30) NOT NULL,
    branch_code                 varchar(3)  NOT NULL,
    mechanic_employee_no        varchar(6)  NOT NULL,
    superintendent_employee_no  varchar(6)  NOT NULL,
    route_status_code           varchar(3)  NOT NULL,
    route_status_name           varchar(14) NOT NULL,
    valid_from                  date        NOT NULL,
    valid_to                    date        NOT NULL DEFAULT DATE '9999-12-31',
    is_current                  boolean     NOT NULL DEFAULT true,
    row_hash                    char(32),
    load_batch_id               integer     NOT NULL,
    loaded_at                   timestamptz NOT NULL DEFAULT now(),
    updated_at                  timestamptz,
    CONSTRAINT pk_dim_route PRIMARY KEY (route_key),
    CONSTRAINT uq_dim_route_route_no_valid_from UNIQUE (route_no, valid_from),
    CONSTRAINT ck_dim_route_valid_dates CHECK (valid_to >= valid_from),
    CONSTRAINT fk_dim_route_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
CREATE UNIQUE INDEX uq_dim_route_current ON dw.dim_route (route_no) WHERE is_current;
COMMENT ON TABLE dw.dim_route IS
    'Type 2 on mechanic_employee_no, superintendent_employee_no, branch_code and route_status_code. Type 1 on route_name. Natural key route_no (LiftLog). '
    'LiftLog has only today''s route list, so history starts with the first load unless earlier versions are added by hand from the lists Service keeps. Add them before the tickets are loaded.';
COMMENT ON COLUMN dw.dim_route.mechanic_employee_no IS
    'Route mechanic in this version. Blank in LiftLog (closed route): load n/a. The name is not stored; rpt.route reads it from dim_employee.';
COMMENT ON COLUMN dw.dim_route.superintendent_employee_no IS
    'Superintendent in this version. Blank in LiftLog: load n/a. The name is not stored; rpt.route reads it from dim_employee.';
COMMENT ON COLUMN dw.dim_route.route_status_code IS 'LiftLog routes.status. Names: A Active; I Closed.';
COMMENT ON COLUMN dw.dim_route.valid_from IS 'First day this version applied, inclusive. LiftLog does not date route changes; use the business day of the extract.';
COMMENT ON COLUMN dw.dim_route.valid_to IS 'Last day this version applied, inclusive. 9999-12-31 while current.';

INSERT INTO dw.dim_route (route_key, route_no, route_name, branch_code, mechanic_employee_no, superintendent_employee_no,
                          route_status_code, route_status_name, valid_from, load_batch_id)
OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',        '?',   '?',   '?',   '?',   'Unknown',        DATE '1900-01-01', 0),
    (-2, 'n/a', 'Not applicable', 'n/a', 'n/a', 'n/a', 'n/a', 'Not applicable', DATE '1900-01-01', 0);

CREATE TABLE dw.dim_fault (
    fault_key       integer GENERATED BY DEFAULT AS IDENTITY,
    fault_code      varchar(6)  NOT NULL,
    system_name     varchar(30) NOT NULL,
    component_name  varchar(40) NOT NULL,
    fault_name      varchar(60) NOT NULL,
    is_active       boolean,
    load_batch_id   integer     NOT NULL,
    loaded_at       timestamptz NOT NULL DEFAULT now(),
    updated_at      timestamptz,
    CONSTRAINT pk_dim_fault PRIMARY KEY (fault_key),
    CONSTRAINT uq_dim_fault_fault_code UNIQUE (fault_code),
    CONSTRAINT fk_dim_fault_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
COMMENT ON TABLE dw.dim_fault IS
    'Type 1, so current wording shows on old tickets. Natural key fault_code (LiftLog). Levels: system_name, component_name, fault_name. '
    'Load retired codes too; old tickets carry them.';
COMMENT ON COLUMN dw.dim_fault.fault_name IS 'Not unique by itself: Button failed exists for car station and hall station. Group by fault_code or include component_name.';
COMMENT ON COLUMN dw.dim_fault.is_active IS 'False when mechanics can no longer pick the code.';

INSERT INTO dw.dim_fault (fault_key, fault_code, system_name, component_name, fault_name, load_batch_id)
OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',        'Unknown',        'Unknown',        0),
    (-2, 'n/a', 'Not applicable', 'Not applicable', 'Not applicable', 0);

CREATE TABLE dw.dim_ticket_profile (
    ticket_profile_key  integer GENERATED BY DEFAULT AS IDENTITY,
    ticket_type_code    varchar(3)  NOT NULL,
    ticket_type_name    varchar(30) NOT NULL,
    priority            smallint,
    priority_name       varchar(30) NOT NULL,
    ticket_status_code  varchar(6)  NOT NULL,
    ticket_status_name  varchar(30) NOT NULL,
    hold_reason_code    varchar(5)  NOT NULL,
    hold_reason_name    varchar(40) NOT NULL,
    is_shutdown         boolean,
    is_entrapment       boolean,
    is_billable         boolean,
    is_callback         boolean     NOT NULL GENERATED ALWAYS AS
                            (ticket_type_code = 'CB' AND ticket_status_code <> 'VOID') STORED,
    is_open             boolean     NOT NULL GENERATED ALWAYS AS
                            (ticket_status_code NOT IN ('CLOSED', 'VOID', '?', 'n/a')) STORED,
    is_pm_visit_due     boolean     NOT NULL GENERATED ALWAYS AS
                            (ticket_type_code = 'PM' AND ticket_status_code <> 'VOID') STORED,
    is_pm_visit_done    boolean     NOT NULL GENERATED ALWAYS AS
                            (ticket_type_code = 'PM' AND ticket_status_code = 'CLOSED') STORED,
    load_batch_id       integer     NOT NULL,
    loaded_at           timestamptz NOT NULL DEFAULT now(),
    updated_at          timestamptz,
    CONSTRAINT pk_dim_ticket_profile PRIMARY KEY (ticket_profile_key),
    CONSTRAINT uq_dim_ticket_profile_combination UNIQUE
        (ticket_type_code, priority, ticket_status_code, hold_reason_code, is_shutdown, is_entrapment, is_billable),
    -- a null in the combination would let duplicates past the unique constraint
    CONSTRAINT ck_dim_ticket_profile_complete CHECK
        (ticket_profile_key < 0 OR num_nulls(priority, is_shutdown, is_entrapment, is_billable) = 0),
    CONSTRAINT fk_dim_ticket_profile_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
COMMENT ON TABLE dw.dim_ticket_profile IS
    'Type 1. One row per combination of ticket type, priority, status, hold reason, shutdown, entrapment and billable, which together are the natural key. '
    'The load adds combinations as they turn up (31 in the June 2026 sample). A ticket moves to another row when its status or flags change; do not edit the row. '
    'is_callback, is_open, is_pm_visit_due and is_pm_visit_done are generated by the database; leave them out of the INSERT.';
COMMENT ON COLUMN dw.dim_ticket_profile.ticket_type_code IS 'LiftLog ticket_type. Names: CB Callback; PM Preventive maintenance; RP Repair; TS Test or inspection.';
COMMENT ON COLUMN dw.dim_ticket_profile.priority IS 'LiftLog priority. Names: 1 Entrapment; 2 Unit down; 3 Running with a problem; 4 Planned work.';
COMMENT ON COLUMN dw.dim_ticket_profile.ticket_status_code IS 'LiftLog tickets.status. Names: OPEN Open; DISP Dispatched; HOLD On hold; CLOSED Closed; VOID Void.';
COMMENT ON COLUMN dw.dim_ticket_profile.hold_reason_code IS
    'LiftLog hold_reason. Names: PARTS Waiting on parts; CUST Waiting on customer approval; CITY Waiting on city or state inspection. '
    'Blank unless status is HOLD: load n/a, Not applicable.';
COMMENT ON COLUMN dw.dim_ticket_profile.is_shutdown IS 'Unit was out of service. Can be true on repairs as well as callbacks.';
COMMENT ON COLUMN dw.dim_ticket_profile.is_billable IS 'Some of the work is billed outside the contract. The hours are fact_ticket_labor.billable_hours.';
COMMENT ON COLUMN dw.dim_ticket_profile.is_callback IS
    'Service definition: type CB and not voided. Running on arrival (fault ND-000) still counts. Use this wherever a report says callback.';
COMMENT ON COLUMN dw.dim_ticket_profile.is_open IS 'Service definition: anything not closed or void.';
COMMENT ON COLUMN dw.dim_ticket_profile.is_pm_visit_due IS
    'PM ticket that counts as a visit due in the month of its scheduled date. Void tickets are left out because LiftLog voids only duplicates and mistakes.';
COMMENT ON COLUMN dw.dim_ticket_profile.is_pm_visit_done IS
    'PM ticket closed, whenever that was. A May visit done in June counts for May. Do not test closed_at instead; void tickets have one too.';

INSERT INTO dw.dim_ticket_profile (ticket_profile_key, ticket_type_code, ticket_type_name, priority_name, ticket_status_code,
                                   ticket_status_name, hold_reason_code, hold_reason_name, load_batch_id)
OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',        'Unknown',        '?',   'Unknown',        '?',   'Unknown',        0),
    (-2, 'n/a', 'Not applicable', 'Not applicable', 'n/a', 'Not applicable', 'n/a', 'Not applicable', 0);

CREATE TABLE dw.dim_ticket_text (
    ticket_text_key  integer GENERATED BY DEFAULT AS IDENTITY,
    ticket_no        varchar(12) NOT NULL,
    opened_by        varchar(30),
    problem_text     varchar(250),
    resolution_text  varchar(500),
    load_batch_id    integer     NOT NULL,
    loaded_at        timestamptz NOT NULL DEFAULT now(),
    updated_at       timestamptz,
    CONSTRAINT pk_dim_ticket_text PRIMARY KEY (ticket_text_key),
    CONSTRAINT uq_dim_ticket_text_ticket_no UNIQUE (ticket_no),
    CONSTRAINT fk_dim_ticket_text_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
COMMENT ON TABLE dw.dim_ticket_text IS 'Type 1. One row per ticket, holding the free text. Natural key ticket_no (LiftLog). The mechanic''s text arrives later; update the row.';
COMMENT ON COLUMN dw.dim_ticket_text.opened_by IS 'Who called, or Scheduler or Office for tickets we raise ourselves.';
COMMENT ON COLUMN dw.dim_ticket_text.problem_text IS 'What the caller said.';
COMMENT ON COLUMN dw.dim_ticket_text.resolution_text IS 'What the mechanic wrote. Null until then.';

INSERT INTO dw.dim_ticket_text (ticket_text_key, ticket_no, opened_by, problem_text, resolution_text, load_batch_id)
OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',        'Unknown',        'Unknown',        0),
    (-2, 'n/a', 'Not applicable', 'Not applicable', 'Not applicable', 0);

-- ---------------------------------------------------------------------
-- dw facts
-- ---------------------------------------------------------------------
CREATE TABLE dw.fact_service_ticket (
    service_ticket_key        bigint GENERATED ALWAYS AS IDENTITY,
    received_date_key         integer     NOT NULL,
    received_time_key         integer     NOT NULL,
    scheduled_date_key        integer     NOT NULL,
    closed_date_key           integer     NOT NULL,
    unit_key                  integer     NOT NULL,
    building_key              integer     NOT NULL,
    customer_key              integer     NOT NULL,
    contract_key              integer     NOT NULL,
    route_key                 integer     NOT NULL,
    branch_key                integer     NOT NULL,
    ticket_profile_key        integer     NOT NULL,
    primary_fault_key         integer     NOT NULL,
    ticket_text_key           integer     NOT NULL,
    ticket_no                 varchar(12) NOT NULL,
    po_no                     varchar(20),
    prior_callback_ticket_no  varchar(12),
    received_at               timestamp   NOT NULL,
    dispatched_at             timestamp,
    arrived_at                timestamp,
    back_in_service_at        timestamp,
    closed_at                 timestamp,
    response_minutes          integer,
    response_target_minutes   integer,
    within_target_count       smallint GENERATED ALWAYS AS
                                  (CASE WHEN response_minutes <= response_target_minutes THEN 1
                                        WHEN response_minutes >  response_target_minutes THEN 0 END) STORED,
    out_of_service_minutes    integer,
    repeat_callback_count     smallint,
    load_batch_id             integer     NOT NULL,
    loaded_at                 timestamptz NOT NULL DEFAULT now(),
    updated_at                timestamptz,
    CONSTRAINT pk_fact_service_ticket PRIMARY KEY (service_ticket_key),
    CONSTRAINT uq_fact_service_ticket_ticket_no UNIQUE (ticket_no),
    CONSTRAINT ck_fact_service_ticket_repeat_callback_count CHECK (repeat_callback_count IN (0, 1)),
    CONSTRAINT fk_fact_service_ticket_received_date  FOREIGN KEY (received_date_key)  REFERENCES dw.dim_date (date_key),
    CONSTRAINT fk_fact_service_ticket_received_time  FOREIGN KEY (received_time_key)  REFERENCES dw.dim_time_of_day (time_of_day_key),
    CONSTRAINT fk_fact_service_ticket_scheduled_date FOREIGN KEY (scheduled_date_key) REFERENCES dw.dim_date (date_key),
    CONSTRAINT fk_fact_service_ticket_closed_date    FOREIGN KEY (closed_date_key)    REFERENCES dw.dim_date (date_key),
    CONSTRAINT fk_fact_service_ticket_unit           FOREIGN KEY (unit_key)           REFERENCES dw.dim_unit (unit_key),
    CONSTRAINT fk_fact_service_ticket_building       FOREIGN KEY (building_key)       REFERENCES dw.dim_building (building_key),
    CONSTRAINT fk_fact_service_ticket_customer       FOREIGN KEY (customer_key)       REFERENCES dw.dim_customer (customer_key),
    CONSTRAINT fk_fact_service_ticket_contract       FOREIGN KEY (contract_key)       REFERENCES dw.dim_contract (contract_key),
    CONSTRAINT fk_fact_service_ticket_route          FOREIGN KEY (route_key)          REFERENCES dw.dim_route (route_key),
    CONSTRAINT fk_fact_service_ticket_branch         FOREIGN KEY (branch_key)         REFERENCES dw.dim_branch (branch_key),
    CONSTRAINT fk_fact_service_ticket_ticket_profile FOREIGN KEY (ticket_profile_key) REFERENCES dw.dim_ticket_profile (ticket_profile_key),
    CONSTRAINT fk_fact_service_ticket_primary_fault  FOREIGN KEY (primary_fault_key)  REFERENCES dw.dim_fault (fault_key),
    CONSTRAINT fk_fact_service_ticket_ticket_text    FOREIGN KEY (ticket_text_key)    REFERENCES dw.dim_ticket_text (ticket_text_key),
    CONSTRAINT fk_fact_service_ticket_load_batch     FOREIGN KEY (load_batch_id)      REFERENCES etl.load_batch (load_batch_id)
);
CREATE INDEX ix_fact_service_ticket_received_date_key  ON dw.fact_service_ticket (received_date_key);
CREATE INDEX ix_fact_service_ticket_scheduled_date_key ON dw.fact_service_ticket (scheduled_date_key);
CREATE INDEX ix_fact_service_ticket_unit_key           ON dw.fact_service_ticket (unit_key);
CREATE INDEX ix_fact_service_ticket_building_key       ON dw.fact_service_ticket (building_key);
CREATE INDEX ix_fact_service_ticket_customer_key       ON dw.fact_service_ticket (customer_key);
CREATE INDEX ix_fact_service_ticket_contract_key       ON dw.fact_service_ticket (contract_key);
CREATE INDEX ix_fact_service_ticket_route_key          ON dw.fact_service_ticket (route_key);
CREATE INDEX ix_fact_service_ticket_ticket_profile_key ON dw.fact_service_ticket (ticket_profile_key);
CREATE INDEX ix_fact_service_ticket_primary_fault_key  ON dw.fact_service_ticket (primary_fault_key);

COMMENT ON TABLE dw.fact_service_ticket IS
    'Grain: one row per LiftLog ticket, of every type and status including void. The load updates the row in place as the ticket moves, is reopened or is corrected. '
    'Filter with dim_ticket_profile: is_callback for anything about callbacks.';
COMMENT ON COLUMN dw.fact_service_ticket.received_date_key IS
    'Date of received_at. Also the date used to pick the version of unit, building, customer, contract and route. '
    'Callbacks and their time out of service count in this month, even if they run over.';
COMMENT ON COLUMN dw.fact_service_ticket.received_time_key IS 'Hour and minute of received_at as hhmm.';
COMMENT ON COLUMN dw.fact_service_ticket.scheduled_date_key IS
    'LiftLog scheduled_date. PM visits count in this month. -2 on callbacks, which are not scheduled; -1 on PM, RP and TS tickets where it is blank (old-board repairs are).';
COMMENT ON COLUMN dw.fact_service_ticket.closed_date_key IS 'Date of closed_at. -2 while open, and again if the ticket is reopened. Void tickets have a date here.';
COMMENT ON COLUMN dw.fact_service_ticket.unit_key IS
    'Version of the unit valid when the ticket was received, so calls from before a modernization stay with the old equipment. '
    '-1 when unit_id is blank because the caller did not know the car; replace it when dispatch fills the unit in.';
COMMENT ON COLUMN dw.fact_service_ticket.building_key IS 'From the ticket''s building_no, version valid on the received date. Filled even when the unit is unknown.';
COMMENT ON COLUMN dw.fact_service_ticket.customer_key IS 'From the ticket''s customer_no, not the unit''s or building''s current customer. Version valid on the received date.';
COMMENT ON COLUMN dw.fact_service_ticket.contract_key IS
    'From the ticket''s contract_no, not the unit''s current contract. Version valid on the received date. -2 when blank: the unit was not under contract.';
COMMENT ON COLUMN dw.fact_service_ticket.route_key IS
    'From the ticket''s route_no, not the unit''s current route. Version valid on the received date, which gives the mechanic and superintendent at the time.';
COMMENT ON COLUMN dw.fact_service_ticket.branch_key IS 'Branch of the route version in route_key. LiftLog tickets have no branch of their own.';
COMMENT ON COLUMN dw.fact_service_ticket.ticket_profile_key IS 'Type, priority, status, hold reason and flags as they stand now.';
COMMENT ON COLUMN dw.fact_service_ticket.primary_fault_key IS
    'Main cause: the fault with is_primary = Y in LiftLog ticket_faults. Without one: -1 on closed callbacks and repairs, including all from the old board; '
    '-2 on PM, test and void tickets and on tickets still open.';
COMMENT ON COLUMN dw.fact_service_ticket.ticket_no IS 'LiftLog ticket number. Tickets from the old dispatch board (before March 10, 2025) start with D-.';
COMMENT ON COLUMN dw.fact_service_ticket.po_no IS 'Customer PO on billable work. Free entry, so do not group by it.';
COMMENT ON COLUMN dw.fact_service_ticket.prior_callback_ticket_no IS
    'On callbacks: of the earlier callbacks on the same unit_id, the one closed last at or before this received_at, however long ago. Null if there is none, the unit is unknown, or this is not a callback.';
COMMENT ON COLUMN dw.fact_service_ticket.received_at IS
    'When the call came in; for PM tickets, when the scheduler created it. Age of an open ticket is the report time minus this. Age is not stored because it changes daily.';
COMMENT ON COLUMN dw.fact_service_ticket.dispatched_at IS 'When dispatch gave it to a mechanic. Null on PM and TS tickets, and on D- tickets because the old board did not keep it.';
COMMENT ON COLUMN dw.fact_service_ticket.arrived_at IS 'First mechanic on site.';
COMMENT ON COLUMN dw.fact_service_ticket.back_in_service_at IS 'When the unit was turned back over. Filled on shutdown tickets only; null while the unit is still down.';
COMMENT ON COLUMN dw.fact_service_ticket.closed_at IS 'When the ticket was closed or voided. Null again if it is reopened.';
COMMENT ON COLUMN dw.fact_service_ticket.response_minutes IS
    'Callbacks only (type CB, not void): whole minutes from received_at to arrived_at. Null until someone arrives, and on every other ticket. '
    'Average = SUM / COUNT of this column.';
COMMENT ON COLUMN dw.fact_service_ticket.response_target_minutes IS
    'LiftLog response_target_min as stamped on the ticket. Never look it up from priority: targets were reset in January 2026 and will change again. Null on PM, RP and TS.';
COMMENT ON COLUMN dw.fact_service_ticket.within_target_count IS
    'Generated by the database; leave it out of the INSERT. 1 if response_minutes is at or under the stamped target, 0 if over, null if either is missing. '
    'Percent inside target = SUM / COUNT of this column.';
COMMENT ON COLUMN dw.fact_service_ticket.out_of_service_minutes IS
    'Callbacks marked shutdown only (type CB, not void): whole minutes from received_at to back_in_service_at. Null while the unit is still down and on all other tickets. '
    'Shutdown repairs have a back_in_service_at too, but planned repairs are not counted, so leave them null.';
COMMENT ON COLUMN dw.fact_service_ticket.repeat_callback_count IS
    'Callbacks only: 1 if received_at is no more than 30 days (30 x 24 hours) after the ticket in prior_callback_ticket_no was closed, else 0. '
    'Null on other tickets, and on callbacks with no unit because it cannot be told. Match on unit_id, not unit_key, or a new version of the unit hides the earlier call. '
    'When a callback is closed, reopened, voided or given a unit, work this out again for all later callbacks on that unit.';

CREATE TABLE dw.fact_ticket_labor (
    ticket_labor_key    bigint GENERATED ALWAYS AS IDENTITY,
    work_date_key       integer      NOT NULL,
    employee_key        integer      NOT NULL,
    pay_type_key        integer      NOT NULL,
    unit_key            integer      NOT NULL,
    building_key        integer      NOT NULL,
    customer_key        integer      NOT NULL,
    contract_key        integer      NOT NULL,
    route_key           integer      NOT NULL,
    branch_key          integer      NOT NULL,
    ticket_profile_key  integer      NOT NULL,
    labor_id            integer      NOT NULL,
    ticket_no           varchar(12)  NOT NULL,
    hours               numeric(5,2) NOT NULL,
    travel_hours        numeric(5,2) NOT NULL,
    billable_hours      numeric(5,2) NOT NULL,
    load_batch_id       integer      NOT NULL,
    loaded_at           timestamptz  NOT NULL DEFAULT now(),
    updated_at          timestamptz,
    CONSTRAINT pk_fact_ticket_labor PRIMARY KEY (ticket_labor_key),
    CONSTRAINT uq_fact_ticket_labor_labor_id UNIQUE (labor_id),
    CONSTRAINT fk_fact_ticket_labor_work_date      FOREIGN KEY (work_date_key)      REFERENCES dw.dim_date (date_key),
    CONSTRAINT fk_fact_ticket_labor_employee       FOREIGN KEY (employee_key)       REFERENCES dw.dim_employee (employee_key),
    CONSTRAINT fk_fact_ticket_labor_pay_type       FOREIGN KEY (pay_type_key)       REFERENCES dw.dim_pay_type (pay_type_key),
    CONSTRAINT fk_fact_ticket_labor_unit           FOREIGN KEY (unit_key)           REFERENCES dw.dim_unit (unit_key),
    CONSTRAINT fk_fact_ticket_labor_building       FOREIGN KEY (building_key)       REFERENCES dw.dim_building (building_key),
    CONSTRAINT fk_fact_ticket_labor_customer       FOREIGN KEY (customer_key)       REFERENCES dw.dim_customer (customer_key),
    CONSTRAINT fk_fact_ticket_labor_contract       FOREIGN KEY (contract_key)       REFERENCES dw.dim_contract (contract_key),
    CONSTRAINT fk_fact_ticket_labor_route          FOREIGN KEY (route_key)          REFERENCES dw.dim_route (route_key),
    CONSTRAINT fk_fact_ticket_labor_branch         FOREIGN KEY (branch_key)         REFERENCES dw.dim_branch (branch_key),
    CONSTRAINT fk_fact_ticket_labor_ticket_profile FOREIGN KEY (ticket_profile_key) REFERENCES dw.dim_ticket_profile (ticket_profile_key),
    CONSTRAINT fk_fact_ticket_labor_load_batch     FOREIGN KEY (load_batch_id)      REFERENCES etl.load_batch (load_batch_id)
);
CREATE INDEX ix_fact_ticket_labor_work_date_key ON dw.fact_ticket_labor (work_date_key);
CREATE INDEX ix_fact_ticket_labor_employee_key  ON dw.fact_ticket_labor (employee_key);
CREATE INDEX ix_fact_ticket_labor_building_key  ON dw.fact_ticket_labor (building_key);
CREATE INDEX ix_fact_ticket_labor_customer_key  ON dw.fact_ticket_labor (customer_key);
CREATE INDEX ix_fact_ticket_labor_contract_key  ON dw.fact_ticket_labor (contract_key);
CREATE INDEX ix_fact_ticket_labor_route_key     ON dw.fact_ticket_labor (route_key);
-- not a key: the load finds a changed ticket's lines by it
CREATE INDEX ix_fact_ticket_labor_ticket_no     ON dw.fact_ticket_labor (ticket_no);

COMMENT ON TABLE dw.fact_ticket_labor IS
    'Grain: one row per LiftLog labor line (labor_id): one mechanic, one visit, one pay code on a ticket. Unit, building, customer, contract, route, branch and profile '
    'are the ticket''s own keys, copied from fact_service_ticket; copy them again when the ticket changes. '
    'Office corrections are a negative line and a new line; load both and sum. Not the same as fact_payroll_hours, which is what payroll paid.';
COMMENT ON COLUMN dw.fact_ticket_labor.work_date_key IS 'LiftLog work_date, the date the shift is paid to. Work past midnight stays on the date it started. Do not use the date of end_at.';
COMMENT ON COLUMN dw.fact_ticket_labor.employee_key IS 'Version of the employee valid on the work date, which gives the classification at the time.';
COMMENT ON COLUMN dw.fact_ticket_labor.pay_type_key IS 'LiftLog pay_code (ST, OT, DT) matched to dim_pay_type.pay_type_code.';
COMMENT ON COLUMN dw.fact_ticket_labor.route_key IS 'Route of the ticket, not the mechanic''s own route.';
COMMENT ON COLUMN dw.fact_ticket_labor.hours IS 'Hours on site, travel not included. Negative on reversals.';
COMMENT ON COLUMN dw.fact_ticket_labor.travel_hours IS 'Travel hours, on top of hours. Negative on reversals.';
COMMENT ON COLUMN dw.fact_ticket_labor.billable_hours IS 'The part of hours billed outside the contract. Already in hours; do not add the two. Negative on reversals.';

CREATE TABLE dw.fact_ticket_fault (
    ticket_fault_key    bigint GENERATED ALWAYS AS IDENTITY,
    received_date_key   integer     NOT NULL,
    fault_key           integer     NOT NULL,
    unit_key            integer     NOT NULL,
    building_key        integer     NOT NULL,
    customer_key        integer     NOT NULL,
    contract_key        integer     NOT NULL,
    route_key           integer     NOT NULL,
    branch_key          integer     NOT NULL,
    ticket_profile_key  integer     NOT NULL,
    ticket_no           varchar(12) NOT NULL,
    line_no             smallint    NOT NULL,
    main_cause_count    smallint    NOT NULL,
    load_batch_id       integer     NOT NULL,
    loaded_at           timestamptz NOT NULL DEFAULT now(),
    updated_at          timestamptz,
    CONSTRAINT pk_fact_ticket_fault PRIMARY KEY (ticket_fault_key),
    CONSTRAINT uq_fact_ticket_fault_ticket_no_line_no UNIQUE (ticket_no, line_no),
    CONSTRAINT ck_fact_ticket_fault_main_cause_count CHECK (main_cause_count IN (0, 1)),
    CONSTRAINT fk_fact_ticket_fault_received_date  FOREIGN KEY (received_date_key)  REFERENCES dw.dim_date (date_key),
    CONSTRAINT fk_fact_ticket_fault_fault          FOREIGN KEY (fault_key)          REFERENCES dw.dim_fault (fault_key),
    CONSTRAINT fk_fact_ticket_fault_unit           FOREIGN KEY (unit_key)           REFERENCES dw.dim_unit (unit_key),
    CONSTRAINT fk_fact_ticket_fault_building       FOREIGN KEY (building_key)       REFERENCES dw.dim_building (building_key),
    CONSTRAINT fk_fact_ticket_fault_customer       FOREIGN KEY (customer_key)       REFERENCES dw.dim_customer (customer_key),
    CONSTRAINT fk_fact_ticket_fault_contract       FOREIGN KEY (contract_key)       REFERENCES dw.dim_contract (contract_key),
    CONSTRAINT fk_fact_ticket_fault_route          FOREIGN KEY (route_key)          REFERENCES dw.dim_route (route_key),
    CONSTRAINT fk_fact_ticket_fault_branch         FOREIGN KEY (branch_key)         REFERENCES dw.dim_branch (branch_key),
    CONSTRAINT fk_fact_ticket_fault_ticket_profile FOREIGN KEY (ticket_profile_key) REFERENCES dw.dim_ticket_profile (ticket_profile_key),
    CONSTRAINT fk_fact_ticket_fault_load_batch     FOREIGN KEY (load_batch_id)      REFERENCES etl.load_batch (load_batch_id)
);
CREATE INDEX ix_fact_ticket_fault_received_date_key ON dw.fact_ticket_fault (received_date_key);
CREATE INDEX ix_fact_ticket_fault_fault_key         ON dw.fact_ticket_fault (fault_key);
CREATE INDEX ix_fact_ticket_fault_unit_key          ON dw.fact_ticket_fault (unit_key);

COMMENT ON TABLE dw.fact_ticket_fault IS
    'Grain: one row per fault line on a ticket (ticket_no, line_no), up to five. Tickets with no fault have no row here. Repairs have faults too; filter on is_callback for the ranking. '
    'All keys except fault_key are the ticket''s own, copied from fact_service_ticket. When a ticket changes, delete its rows and insert them again, because lines can be dropped or renumbered.';
COMMENT ON COLUMN dw.fact_ticket_fault.ticket_no IS
    'To count callbacks by any fault listed, count distinct ticket_no. A ticket can list two faults in one system or component, so counting rows is too high at those levels.';
COMMENT ON COLUMN dw.fact_ticket_fault.main_cause_count IS
    '1 on the fault with is_primary = Y in LiftLog, else 0. Sum it to rank by main cause. Callbacks with no fault recorded are missing from that sum; '
    'fact_service_ticket.primary_fault_key has them under Unknown.';

CREATE TABLE dw.fact_unit_month (
    unit_month_key      bigint GENERATED ALWAYS AS IDENTITY,
    month_end_date_key  integer     NOT NULL,
    unit_key            integer     NOT NULL,
    building_key        integer     NOT NULL,
    customer_key        integer     NOT NULL,
    contract_key        integer     NOT NULL,
    route_key           integer     NOT NULL,
    branch_key          integer     NOT NULL,
    unit_id             integer     NOT NULL,
    load_batch_id       integer     NOT NULL,
    loaded_at           timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT pk_fact_unit_month PRIMARY KEY (unit_month_key),
    CONSTRAINT uq_fact_unit_month_month_end_date_key_unit_id UNIQUE (month_end_date_key, unit_id),
    -- the day after a month end is always the 1st
    CONSTRAINT ck_fact_unit_month_month_end_date_key CHECK
        (extract(day FROM make_date(month_end_date_key / 10000, month_end_date_key / 100 % 100, month_end_date_key % 100) + 1) = 1),
    CONSTRAINT fk_fact_unit_month_month_end_date FOREIGN KEY (month_end_date_key) REFERENCES dw.dim_date (date_key),
    CONSTRAINT fk_fact_unit_month_unit           FOREIGN KEY (unit_key)           REFERENCES dw.dim_unit (unit_key),
    CONSTRAINT fk_fact_unit_month_building       FOREIGN KEY (building_key)       REFERENCES dw.dim_building (building_key),
    CONSTRAINT fk_fact_unit_month_customer       FOREIGN KEY (customer_key)       REFERENCES dw.dim_customer (customer_key),
    CONSTRAINT fk_fact_unit_month_contract       FOREIGN KEY (contract_key)       REFERENCES dw.dim_contract (contract_key),
    CONSTRAINT fk_fact_unit_month_route          FOREIGN KEY (route_key)          REFERENCES dw.dim_route (route_key),
    CONSTRAINT fk_fact_unit_month_branch         FOREIGN KEY (branch_key)         REFERENCES dw.dim_branch (branch_key),
    CONSTRAINT fk_fact_unit_month_load_batch     FOREIGN KEY (load_batch_id)      REFERENCES etl.load_batch (load_batch_id)
);
CREATE INDEX ix_fact_unit_month_unit_key     ON dw.fact_unit_month (unit_key);
CREATE INDEX ix_fact_unit_month_building_key ON dw.fact_unit_month (building_key);
CREATE INDEX ix_fact_unit_month_customer_key ON dw.fact_unit_month (customer_key);
CREATE INDEX ix_fact_unit_month_contract_key ON dw.fact_unit_month (contract_key);
CREATE INDEX ix_fact_unit_month_route_key    ON dw.fact_unit_month (route_key);

COMMENT ON TABLE dw.fact_unit_month IS
    'Grain: one row per unit under contract (status A) per month end. No measures; count the rows. Units out of contract or removed on that day get no row. '
    'Callback rate = callbacks in the 12 months / (rows over the 12 month ends / 12). Divide by 12 even where a route or contract has units in only some of them. '
    'Load in the nightly run that closes the last day of the month, because LiftLog cannot be asked later what it looked like then; do not update afterwards. '
    'July 2025 until go-live comes from the month-end route lists Service keeps, not from LiftLog.';
COMMENT ON COLUMN dw.fact_unit_month.month_end_date_key IS 'Last calendar day of the month, never -1 or -2.';
COMMENT ON COLUMN dw.fact_unit_month.unit_key IS 'Version of the unit valid on the month end. Building, customer, contract and route keys likewise, from stg.liftlog_units.';
COMMENT ON COLUMN dw.fact_unit_month.branch_key IS 'Branch of the route version in route_key, as on fact_service_ticket.';
COMMENT ON COLUMN dw.fact_unit_month.unit_id IS 'LiftLog unit number. Kept here so a unit can count only once a month even if it has two versions.';

-- ---------------------------------------------------------------------
-- rpt views
-- Already there and used as they are: rpt.work_date, rpt.branch, rpt.customer,
-- rpt.building, rpt.contract, rpt.employee, rpt.pay_type.
-- ---------------------------------------------------------------------
CREATE VIEW rpt.received_date AS
SELECT date_key         AS received_date_key,
       calendar_date    AS received_date,
       day_name         AS received_day_name,
       day_of_week      AS received_day_of_week,
       is_weekday       AS received_is_weekday,
       is_holiday       AS received_is_holiday,
       holiday_name     AS received_holiday_name,
       week_ending_date AS received_week_ending_date,
       month_name       AS received_month_name,
       month_start_date AS received_month_start_date,
       calendar_quarter AS received_calendar_quarter,
       calendar_year    AS received_calendar_year,
       fiscal_period    AS received_fiscal_period,
       fiscal_year      AS received_fiscal_year
FROM dw.dim_date;

CREATE VIEW rpt.received_time AS
SELECT time_of_day_key  AS received_time_key,
       time_of_day      AS received_time,
       hour_of_day      AS received_hour_of_day,
       hour_name        AS received_hour_name,
       shift_band       AS received_shift_band
FROM dw.dim_time_of_day;

CREATE VIEW rpt.scheduled_date AS
SELECT date_key         AS scheduled_date_key,
       calendar_date    AS scheduled_date,
       week_ending_date AS scheduled_week_ending_date,
       month_name       AS scheduled_month_name,
       month_start_date AS scheduled_month_start_date,
       calendar_quarter AS scheduled_calendar_quarter,
       calendar_year    AS scheduled_calendar_year,
       fiscal_period    AS scheduled_fiscal_period,
       fiscal_year      AS scheduled_fiscal_year
FROM dw.dim_date;

CREATE VIEW rpt.closed_date AS
SELECT date_key         AS closed_date_key,
       calendar_date    AS closed_date,
       week_ending_date AS closed_week_ending_date,
       month_name       AS closed_month_name,
       month_start_date AS closed_month_start_date,
       calendar_quarter AS closed_calendar_quarter,
       calendar_year    AS closed_calendar_year,
       fiscal_period    AS closed_fiscal_period,
       fiscal_year      AS closed_fiscal_year
FROM dw.dim_date;

CREATE VIEW rpt.month_end_date AS
SELECT date_key         AS month_end_date_key,
       calendar_date    AS month_end_date,
       month_name       AS month_end_month_name,
       month_start_date AS month_end_month_start_date,
       calendar_quarter AS month_end_calendar_quarter,
       calendar_year    AS month_end_calendar_year,
       fiscal_period    AS month_end_fiscal_period,
       fiscal_year      AS month_end_fiscal_year
FROM dw.dim_date;

CREATE VIEW rpt.unit AS
SELECT unit_key, unit_id, building_no, unit_name, city_no, serial_no, installed_year,
       unit_type_code, unit_type_name, manufacturer, controller, capacity_lb, speed_fpm, landings, modernized_year,
       pm_frequency_code, pm_frequency_name, unit_status_code, unit_status_name,
       valid_from, valid_to, is_current
FROM dw.dim_unit;

-- Names come from dim_employee, so a corrected name shows everywhere. One current
-- row per employee_no is guaranteed by uq_dim_employee_current.
CREATE VIEW rpt.route AS
SELECT r.route_key, r.route_no, r.route_name, r.branch_code,
       r.mechanic_employee_no,       coalesce(m.employee_name, 'Unknown') AS mechanic_name,
       r.superintendent_employee_no, coalesce(s.employee_name, 'Unknown') AS superintendent_name,
       r.route_status_code, r.route_status_name,
       r.valid_from, r.valid_to, r.is_current
FROM dw.dim_route AS r
LEFT JOIN dw.dim_employee AS m ON m.employee_no = r.mechanic_employee_no       AND m.is_current
LEFT JOIN dw.dim_employee AS s ON s.employee_no = r.superintendent_employee_no AND s.is_current;

CREATE VIEW rpt.fault AS
SELECT fault_key, fault_code, system_name, component_name, fault_name, is_active
FROM dw.dim_fault;

CREATE VIEW rpt.ticket_profile AS
SELECT ticket_profile_key, ticket_type_code, ticket_type_name, priority, priority_name,
       ticket_status_code, ticket_status_name, hold_reason_code, hold_reason_name,
       is_shutdown, is_entrapment, is_billable, is_callback, is_open, is_pm_visit_due, is_pm_visit_done
FROM dw.dim_ticket_profile;

CREATE VIEW rpt.ticket_text AS
SELECT ticket_text_key, ticket_no, opened_by, problem_text, resolution_text
FROM dw.dim_ticket_text;

CREATE VIEW rpt.service_ticket AS
SELECT service_ticket_key, received_date_key, received_time_key, scheduled_date_key, closed_date_key,
       unit_key, building_key, customer_key, contract_key, route_key, branch_key,
       ticket_profile_key, primary_fault_key, ticket_text_key,
       ticket_no, po_no, prior_callback_ticket_no,
       received_at, dispatched_at, arrived_at, back_in_service_at, closed_at,
       response_minutes, response_target_minutes, within_target_count,
       out_of_service_minutes, repeat_callback_count
FROM dw.fact_service_ticket;

CREATE VIEW rpt.ticket_labor AS
SELECT ticket_labor_key, work_date_key, employee_key, pay_type_key,
       unit_key, building_key, customer_key, contract_key, route_key, branch_key, ticket_profile_key,
       labor_id, ticket_no, hours, travel_hours, billable_hours
FROM dw.fact_ticket_labor;

CREATE VIEW rpt.ticket_fault AS
SELECT ticket_fault_key, received_date_key, fault_key,
       unit_key, building_key, customer_key, contract_key, route_key, branch_key, ticket_profile_key,
       ticket_no, line_no, main_cause_count
FROM dw.fact_ticket_fault;

CREATE VIEW rpt.unit_month AS
SELECT unit_month_key, month_end_date_key, unit_key, building_key, customer_key, contract_key, route_key, branch_key, unit_id
FROM dw.fact_unit_month;

-- ---------------------------------------------------------------------
-- grants
-- ---------------------------------------------------------------------
GRANT SELECT, INSERT, UPDATE, DELETE ON
    dw.dim_time_of_day, dw.dim_unit, dw.dim_route, dw.dim_fault, dw.dim_ticket_profile, dw.dim_ticket_text,
    dw.fact_service_ticket, dw.fact_ticket_labor, dw.fact_ticket_fault, dw.fact_unit_month
TO kedw_etl;

GRANT USAGE, SELECT ON SEQUENCE
    dw.dim_unit_unit_key_seq, dw.dim_route_route_key_seq, dw.dim_fault_fault_key_seq,
    dw.dim_ticket_profile_ticket_profile_key_seq, dw.dim_ticket_text_ticket_text_key_seq,
    dw.fact_service_ticket_service_ticket_key_seq, dw.fact_ticket_labor_ticket_labor_key_seq,
    dw.fact_ticket_fault_ticket_fault_key_seq, dw.fact_unit_month_unit_month_key_seq
TO kedw_etl;

GRANT SELECT ON
    rpt.received_date, rpt.received_time, rpt.scheduled_date, rpt.closed_date, rpt.month_end_date,
    rpt.unit, rpt.route, rpt.fault, rpt.ticket_profile, rpt.ticket_text,
    rpt.service_ticket, rpt.ticket_labor, rpt.ticket_fault, rpt.unit_month
TO kedw_reader;

INSERT INTO etl.schema_version (change_no, description)
VALUES ('KEDW-0042', 'Service area: LiftLog tickets, labor, faults and month-end units');

COMMIT;
