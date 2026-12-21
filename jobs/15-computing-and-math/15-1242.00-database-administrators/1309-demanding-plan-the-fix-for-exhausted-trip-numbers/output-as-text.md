# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0051877\_Change\_Plan.docx

[Open the file](output/CHG0051877_Change_Plan.docx) · Word document, 141 KB

**Change plan CHG0051877**

Trip and invoice line numbers to 8 bytes, tollprod and tollrpt

| **Class**              | **For**                              | **Package due**                         | **Data owner**     | **Author**                    |
|------------------------|--------------------------------------|-----------------------------------------|--------------------|-------------------------------|
| Significant (manual 3) | CAB, Thursday 22 October 2026, 14:00 | Gerald Haddad, Tuesday 20 October, noon | Priya Mendez, BCMA | Tuan Salazar, 13 October 2026 |

#### Summary

tollprod runs out of trip numbers on **Wednesday 25 November**, the day before Thanksgiving. Nothing new can be posted after that. Invoice line numbers run out about **9 January**, one day before the first window after the freeze. This change raises both limits for good.

It takes two windows, **Sunday 25 October and Sunday 8 November**, with reporting behind for part of both weekends. Those are the only two open Tier 1 windows before the ceiling, so CAB on 22 October is the meeting that counts: a week later and the first window is gone. The two big tables are rebuilt online beside the originals and exchanged in minutes; the smaller ones are altered inside the windows. Every existing trip keeps its number.

**Decisions asked of CAB**

1.  Agree the whole change, both windows (manual 3.3), to start on Friday 23 October.

2.  Hold Sunday 22 November, 01:00 to 05:00, as a reserve window inside the freeze, to be used only if one of the two windows is lost. Without it a lost window becomes an emergency on Thanksgiving week.

3.  Accept early release of the old toll.trip on 28 October under manual 5.2. The second window depends on it. The record to sign is in section 8.

#### 1. Why, and by when

(picture)

|                                    | **Trip numbers (toll.trip)** | **Invoice line numbers (billing.invoice_line)** |
|------------------------------------|------------------------------|-------------------------------------------------|
| Last number issued, 12 Oct 05:55   | 2,091,884,316                | 2,041,377,905                                   |
| Left before 2,147,483,647          | 55,599,331                   | 106,105,742                                     |
| Used per day, last 4 weeks         | 1,135,474                    | 969,592                                         |
| Used per day from 14 Nov, plus 35% | 1,532,890                    | 1,308,949                                       |
| **Runs out**                       | **Wed 25 Nov 2026**          | **Sat 9 Jan 2027**                              |
| Runs out if Segment 4 adds nothing | Sun 29 Nov 2026              | Fri 29 Jan 2027                                 |

Worked day by day from the sequence samples, using the last four weeks’ average for each weekday and BCMA’s forecast of 35 percent more trips from the Segment 4 opening on 14 November.

The date is three weeks earlier than 26 million trips a month suggests (16 December), because the counter moves faster than trips are posted. Since the 4.2 lane firmware went on during the night of 17 August, a lane that gets a slow acknowledgement sends the trip again. Posting throws the repeat away, but it has already used a number. Use went from about 930,000 a day to 1,135,000. The vendor’s fix is not due until the first quarter.

**Latest practical date: Sunday 8 November.** The windows on 1 and 15 November are withdrawn, and every Sunday from 22 November to 3 January is in the freeze. Invoice line numbers cannot wait for January either: the table has to be rewritten for its trip numbers anyway, manual 7.5 says rewrite once, and the 10 January window opens after the numbers run out.

#### 2. What changes

| **Object**                                                                                                                                                             | **What is done**                                                                                                                                                                               | **When**        |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **tollprod**                                                                                                                                                           |                                                                                                                                                                                                |                 |
| toll.trip and its 96 partitions                                                                                                                                        | trip_id to bigint by rebuild and swap. Partition for January 2027 added. Counter trip_trip_id_seq to bigint.                                                                                   | Window 1        |
| toll.trip_adjustment, roadside.trip_stage (posted_trip_id), interop.away_trip (home_ref), interop.outbound_watermark (last_trip_id)                                    | Column to bigint in place                                                                                                                                                                      | Window 1        |
| billing.invoice_line                                                                                                                                                   | invoice_line_id and trip_id to bigint in one rebuild and swap. Counter to bigint.                                                                                                              | Window 2        |
| billing.line_credit (invoice_line_id), billing.dispute_item (source_txn, source_line), billing.statement_batch (trip_list), audit.trip_change (trip_id)                | Column to bigint or bigint\[\] in place                                                                                                                                                        | Window 2        |
| enforcement.violation_case (lead_trip) and domain toll.trip_key                                                                                                        | A domain cannot change its base type, so it is replaced by one of the same name on bigint                                                                                                      | Window 2        |
| Type interop.trip_ack                                                                                                                                                  | home_trip_no to bigint                                                                                                                                                                         | Window 1        |
| 10 functions: add_invoice_line, credit_line, render_batch, open_case, apply_acks (through its type), build_outbound, adjust_fare, format_trip_no, lock_trip, post_trip | Re-created taking and returning bigint; 4-byte versions dropped, grants put back. lock_trip moves to the one-number form of the advisory lock, because the two-number form takes only 4 bytes. | Window 1        |
| 7 views and toll.mv_plaza_month                                                                                                                                        | Dropped and re-created on the new tables with their grants. v_case_lead loses a cast that would have failed on the first number past the ceiling.                                              | Both            |

… (the rest is in the original file)

## Note\_to\_Priya\_Mendez.docx

[Open the file](output/Note_to_Priya_Mendez.docx) · Word document, 38 KB

**BCMA trip numbers: what is happening and what we need**

To Priya Mendez, Toll Systems Manager, BCMA. From Tuan Salazar, Corvane Mobility Services. October 13, 2026

Every trip on your roads gets its own number, and the toll system’s numbers stop at 2,147,483,647. On current use and the traffic forecast, **we reach that on Wednesday, November 25, the day before Thanksgiving**. After that no new trip could be recorded. We will raise the limit before then, and the new one should last about 14 years. The numbers on invoice lines have the same limit and run out in early January, so we fix those in the same work.

That is sooner than the week before Christmas for two reasons. Since August some lanes have been sending the same trip twice, and each repeat uses up a number, though nobody is charged twice. And traffic is forecast to rise 35 percent when Segment 4 opens on November 14.

##### When

Two nights: **Sunday, October 25** and **Sunday, November 8**, from 1 a.m. We plan to be done by about 4 a.m. each time and have until 5 a.m. if we need it. The plan still has to be approved by our change board on October 22.

##### What people will notice

| **Who**                   | **What**                                                                                                                                                                                        |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Drivers**               | Nothing. The lanes keep working and hold their trips until we finish. They can hold six hours’ worth.                                                                                           |
| **Customers**             | On those two nights, trips and invoices can’t be looked up on the website, app or phone line.                                                                                                   |
| **Staff**                 | The trip review, dispute and violation screens are off for the same hours.                                                                                                                      |
| **Anyone using reports**  | Figures fall behind on two weekends: from Saturday morning, October 24, and from midnight Friday going into Saturday, November 7. They are current again by 8 p.m. Sunday. Weekdays are normal. |
| **Other toll agencies**   | Our nightly trip files for those two nights reach them one night late. No tolls are lost.                                                                                                       |
| **Courts and statements** | No change. **Every trip keeps the number it has**, and new numbers look the same.                                                                                                               |

##### What we could not give you, and why

- **One night.** We rebuild the two largest sets of records beside the originals, and there is only room to do one at a time. More space arrives on November 17, too late to use before the holiday freeze.

- **Reports current throughout.** The reporting copy has to be rebuilt too, and it can’t take in new trips while that is happening.

- **The numbers skipped in 2021.** We won’t use them, even as a backup. The files we send to other toll agencies must always count upward, so trips with lower numbers would be refused and you would not be paid for them.

##### What we need from you

1.  **By Friday, October 16: one request to the Lone Star Interop Hub service desk.** Ask them to move Sabine Pass Causeway Authority (SPCA) to “storage profile C”. Its system has the same limit ours does. Only BCMA can ask, and the Hub needs 20 working days. After October 26 it may not be ready in time. Tolls SPCA can’t accept within 45 days are lost to BCMA.

2.  **By Thursday, October 22: your OK to this plan.** An email is fine.

3.  **On Wednesday, October 28: your written OK to delete the old copy of the trip records.** I will first send you proof that the new copy is complete and backed up. We normally keep the old one two weeks, but we need its space for the second night. If I don’t have your OK by noon on November 5, the second night can’t go ahead.

## sql/01\_tollprod\_preflight.sql

[Open the file](output/sql/01_tollprod_preflight.sql) · SQL code, 8 KB

```
-- 01  tollprod  Preflight. Reads only, changes nothing.
-- CHG0051877.  Run as postgres on tollprod-db1:  psql -X -d tollprod -f 01_tollprod_preflight.sql
-- Stops with an error if production no longer looks like the 12 Oct 2026 dump this package was
-- written from (release 26.10 goes in on 14 Oct, so this is worth checking rather than assuming).
\set ON_ERROR_STOP on
\timing on
\echo '== disk (needs at least 375 GB free on /pgdata at every point of the change)'
\! df -BGB /pgdata /pgwal /pgarch 2>/dev/null || echo 'run on the database server to see disk'

DO $$
DECLARE
  v text; want text;
BEGIN
  IF current_database() <> 'tollprod' OR pg_is_in_recovery() THEN
    RAISE EXCEPTION 'this is % (in recovery: %), expected the tollprod primary', current_database(), pg_is_in_recovery();
  END IF;
  IF current_setting('server_version_num')::int / 10000 <> 16 THEN
    RAISE EXCEPTION 'written for PostgreSQL 16, this is %', version();
  END IF;

  -- 4-byte columns that hold a trip number or an invoice line number
  SELECT string_agg(format('%s.%s.%s', n.nspname, c.relname, a.attname), ', ' ORDER BY n.nspname, c.relname, a.attnum) INTO v
    FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
   WHERE c.relkind IN ('r','p') AND NOT c.relispartition AND a.attnum > 0 AND NOT a.attisdropped
     AND format_type(a.atttypid, a.atttypmod) IN ('integer','integer[]','toll.trip_key')
     AND (a.attname ~ '^(trip_id|posted_trip_id|last_trip_id|trip_list|lead_trip|home_ref|source_txn|source_line|invoice_line_id)$');
  want := 'audit.trip_change.trip_id, billing.dispute_item.source_txn, billing.dispute_item.source_line, '
       || 'billing.invoice_line.invoice_line_id, billing.invoice_line.trip_id, billing.line_credit.invoice_line_id, '
       || 'billing.statement_batch.trip_list, enforcement.violation_case.lead_trip, interop.away_trip.home_ref, '
       || 'interop.outbound_watermark.last_trip_id, roadside.trip_stage.posted_trip_id, toll.trip.trip_id, '
       || 'toll.trip_adjustment.trip_id';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'columns to widen have changed.\n found %\n wanted %', v, want; END IF;

  -- views and materialized views that read the two big tables
  SELECT string_agg(DISTINCT rc.oid::regclass::text, ', ' ORDER BY rc.oid::regclass::text) INTO v
    FROM pg_depend d JOIN pg_rewrite r ON r.oid = d.objid AND d.classid = 'pg_rewrite'::regclass
    JOIN pg_class rc ON rc.oid = r.ev_class
   WHERE d.refclassid = 'pg_class'::regclass
     AND d.refobjid IN ('toll.trip'::regclass, 'billing.invoice_line'::regclass, 'billing.line_credit'::regclass,
                        'enforcement.violation_case'::regclass, 'interop.away_trip'::regclass, 'roadside.trip_stage'::regclass,
                        'billing.statement_batch'::regclass, 'billing.dispute_item'::regclass, 'audit.trip_change'::regclass,
                        'toll.trip_adjustment'::regclass, 'interop.outbound_watermark'::regclass)
     AND rc.oid <> d.refobjid;
  want := 'account.v_recent_activity, billing.v_line_net, billing.v_statement_line, billing.v_unbilled_trip, '
       || 'enforcement.v_case_lead, interop.v_outbound_trip, toll.mv_plaza_month, toll.v_trip_current';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'dependent views have changed.\n found %\n wanted %', v, want; END IF;

  -- foreign keys that touch the tables being replaced
  SELECT string_agg(conname, ', ' ORDER BY conname) INTO v FROM pg_constraint
   WHERE contype = 'f' AND conparentid = 0
     AND (confrelid IN ('toll.trip'::regclass,'billing.invoice_line'::regclass) OR conrelid IN ('toll.trip'::regclass,'billing.invoice_line'::regclass));
  want := 'invoice_line_invoice_fk, invoice_line_trip_fk, line_credit_line_fk, trip_account_fk, trip_adjustment_trip_fk, trip_lane_fk';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'foreign keys have changed.\n found %\n wanted %', v, want; END IF;

  -- triggers on the tables being replaced
  SELECT string_agg(tgname, ', ' ORDER BY tgname) INTO v FROM pg_trigger
   WHERE NOT tgisinternal AND tgrelid IN ('toll.trip'::regclass,'billing.invoice_line'::regclass);
  want := 'trg_line_total, trg_line_touch, trg_trip_audit, trg_trip_no_delete, trg_trip_touch';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'triggers have changed.\n found %\n wanted %', v, want; END IF;

  -- functions with a 4-byte trip or line number in their arguments, result or body
  SELECT string_agg(p.oid::regprocedure::text, '; ' ORDER BY p.oid::regprocedure::text) INTO v
    FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
   WHERE n.nspname IN ('account','audit','billing','enforcement','interop','ops','ref','roadside','toll')
     AND p.prokind = 'f'
     AND (pg_get_functiondef(p.oid) ~ 'p_trip_id integer|p_line_id integer|p_trips integer|v_trip_id integer|v_trips integer|v_line integer|v_last integer|trip_ack');
  want := 'billing.add_invoice_line(bigint,integer,date,integer); billing.credit_line(integer,integer,character varying,character varying); '
       || 'billing.render_batch(integer,bigint); enforcement.open_case(character,character varying,integer[],bigint); '
       || 'interop.apply_acks(smallint,interop.trip_ack[]); interop.build_outbound(smallint,integer); '
       || 'toll.adjust_fare(integer,date,integer,character varying,character varying); toll.format_trip_no(integer); toll.lock_trip(integer); '
       || 'toll.post_trip(integer,timestamp with time zone,bigint,bigint,character,character varying,smallint,integer,character)';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'functions have changed.\n found %\n wanted %', v, want; END IF;

  -- row layout: the replacement tables list these columns by name and in this order
  SELECT string_agg(attname || ' ' || format_type(atttypid, atttypmod), ', ' ORDER BY attnum) INTO v
    FROM pg_attribute WHERE attrelid = 'toll.trip'::regclass AND attnum > 0 AND NOT attisdropped;
  want := 'trip_id integer, trip_date date, plaza_id smallint, lane_id integer, passage_ts timestamp with time zone, account_id bigint, '
       || 'tag_id bigint, plate_state character(2), plate_no character varying(10), axle_class smallint, fare_cents integer, '
       || 'payment_kind character(1), trip_status character(1), review_note character varying(80), created_at timestamp with time zone, '
       || 'last_modified timestamp with time zone';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'toll.trip has changed.\n found %\n wanted %', v, want; END IF;
  SELECT string_agg(attname || ' ' || format_type(atttypid, atttypmod), ', ' ORDER BY attnum) INTO v
    FROM pg_attribute WHERE attrelid = 'billing.invoice_line'::regclass AND attnum > 0 AND NOT attisdropped;
  want := 'invoice_line_id integer, invoice_id bigint, trip_id integer, trip_date date, line_kind character(1), amount_cents integer, '
       || 'fee_code character varying(12), line_status character(1), created_at timestamp with time zone, last_modified timestamp with time zone';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'billing.invoice_line has changed.\n found %\n wanted %', v, want; END IF;

  SELECT string_agg(pubname, ', ') INTO v FROM pg_publication_rel pr JOIN pg_publication p ON p.oid = pr.prpubid WHERE prrelid = 'toll.trip'::regclass;
  IF v IS DISTINCT FROM 'pub_rpt' THEN RAISE EXCEPTION 'toll.trip is in publication(s) %, expected pub_rpt only', v; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_replication_slots WHERE slot_name = 'sub_rpt' AND wal_status = 'reserved') THEN
    RAISE EXCEPTION 'slot sub_rpt is missing or losing WAL';
  END IF;
  RAISE NOTICE 'tollprod matches the 12 Oct layout';
END $$;

\echo '== how many numbers are left'
SELECT schemaname, sequencename, last_value, 2147483647 - last_value AS left_before_ceiling
  FROM pg_sequences WHERE (schemaname, sequencename) IN (('toll','trip_trip_id_seq'),('billing','invoice_line_invoice_line_id_seq'));

\echo '== reporting feed'

… (the rest is in the original file)
```

## sql/02\_tollrpt\_feed\_to\_text.sql

[Open the file](output/sql/02_tollrpt_feed_to_text.sql) · SQL code, 1 KB

```
-- 02  tollrpt  Switch the reporting feed from binary to text for the length of the change.
-- CHG0051877.  Run as postgres on tollrpt-db1:  psql -X -d tollrpt -f 02_tollrpt_feed_to_text.sql
-- Why: sub_rpt was created with binary = true. In binary mode a 4-byte number cannot be received into an
-- 8-byte column, or the other way round, and the feed stops with an error. The two databases will not
-- have matching column types between 24 Oct and 8 Nov. In text mode the difference does not matter.
-- The apply worker restarts by itself; expect a pause of a few seconds. Script 28 switches back.
\set ON_ERROR_STOP on
DO $$ BEGIN
  IF current_database() <> 'tollrpt' THEN RAISE EXCEPTION 'this is %, expected tollrpt', current_database(); END IF;
END $$;

ALTER SUBSCRIPTION sub_rpt SET (binary = false);

SELECT pg_sleep(10);
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'sub_rpt' AND subbinary) THEN RAISE EXCEPTION 'still binary'; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_stat_subscription WHERE subname = 'sub_rpt' AND pid IS NOT NULL) THEN
    RAISE EXCEPTION 'apply worker has not come back, look at the tollrpt log';
  END IF;
END $$;
SELECT subname, pid, received_lsn, latest_end_time FROM pg_stat_subscription WHERE subname = 'sub_rpt';
```

## sql/03\_tollprod\_trip\_build\_copy.sql

[Open the file](output/sql/03_tollprod_trip_build_copy.sql) · SQL code, 9 KB

```
-- 03  tollprod  Build the empty replacement for toll.trip and start mirroring changes into it.
-- CHG0051877.  Run as postgres on tollprod-db1 once billing-run has finished (about 03:00 on Fri 23 Oct).
-- Online. Locks: SHARE ROW EXCLUSIVE on account.account, roadside.lane and toll.trip, each for milliseconds,
-- with a 1 second lock_timeout and retries so posting never queues behind it for longer than that.
--   chg_ctl  progress, results, helper code      chg_new  replacement tables      chg_old  superseded tables
-- The replacement is built in its own schema under the same names, so every partition, index and
-- constraint keeps its name when the schemas are exchanged.
\set ON_ERROR_STOP on
\timing on

BEGIN;
CREATE SCHEMA chg_ctl AUTHORIZATION tollprod_owner;
CREATE SCHEMA chg_new AUTHORIZATION tollprod_owner;
CREATE SCHEMA chg_old AUTHORIZATION tollprod_owner;

CREATE TABLE chg_ctl.progress (
  tbl text, part text, last_id bigint NOT NULL DEFAULT 0, hi_id bigint, rows_read bigint NOT NULL DEFAULT 0,
  rows_added bigint NOT NULL DEFAULT 0, started_at timestamptz, updated_at timestamptz, finished_at timestamptz,
  PRIMARY KEY (tbl, part));
CREATE TABLE chg_ctl.compare (
  tbl text, part text, rows_old bigint, rows_new bigint, cents_old numeric, cents_new numeric,
  fingerprint_old numeric, fingerprint_new numeric, ok boolean, checked_at timestamptz DEFAULT clock_timestamp(),
  PRIMARY KEY (tbl, part));
CREATE TABLE chg_ctl.control (stop_requested boolean NOT NULL);       -- set to true to stop a copy at its next batch
INSERT INTO chg_ctl.control VALUES (false);
CREATE TABLE chg_ctl.milestone (name text PRIMARY KEY, at timestamptz NOT NULL DEFAULT clock_timestamp(), lsn pg_lsn NOT NULL DEFAULT pg_current_wal_lsn());
CREATE TABLE chg_ctl.role_limit (rolname name PRIMARY KEY, rolconnlimit int NOT NULL);
CREATE TABLE chg_ctl.signoff (                                        -- manual 5.2, read by scripts 15 and 29
  tbl text, item text CHECK (item IN ('backup restore check passed','data owner agreed in writing','platform manager signed')),
  who text NOT NULL, on_date date NOT NULL, evidence text NOT NULL, PRIMARY KEY (tbl, item));

-- columns in the same order as the original: trip-api reads this table with select *
CREATE TABLE chg_new.trip (
    trip_id bigint DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK (fare_cents >= 0)
) PARTITION BY RANGE (trip_date);
ALTER TABLE chg_new.trip OWNER TO tollprod_owner;
ALTER TABLE chg_new.trip ADD CONSTRAINT trip_pkey PRIMARY KEY (trip_id, trip_date);
COMMENT ON TABLE chg_new.trip IS 'One row per posted passage. Rows are never deleted; voids are trip_status V.';
CREATE STATISTICS chg_new.trip_plaza_lane_st (dependencies) ON plaza_id, lane_id FROM chg_new.trip;
ALTER STATISTICS chg_new.trip_plaza_lane_st OWNER TO tollprod_owner;

-- one partition for each original, same bounds and storage settings
DO $$
DECLARE r record;
BEGIN
  FOR r IN SELECT c.relname, pg_get_expr(c.relpartbound, c.oid) AS bound, c.reloptions
             FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'toll.trip'::regclass ORDER BY 1 LOOP
    EXECUTE format('CREATE TABLE chg_new.%I PARTITION OF chg_new.trip %s%s', r.relname, r.bound,
                   CASE WHEN r.reloptions IS NULL THEN '' ELSE ' WITH (' || array_to_string(r.reloptions, ', ') || ')' END);
    EXECUTE format('ALTER TABLE chg_new.%I OWNER TO tollprod_owner', r.relname);
    EXECUTE format('GRANT SELECT ON chg_new.%I TO ro_support', r.relname);
    INSERT INTO chg_ctl.progress(tbl, part) VALUES ('toll.trip', r.relname);
  END LOOP;
  -- January 2027. The trip-partition job would make this at 02:15 on 25 Oct, inside the window; it is held that night.
  IF to_regclass('toll.trip_y2027m01') IS NULL THEN
    CREATE TABLE chg_new.trip_y2027m01 PARTITION OF chg_new.trip FOR VALUES FROM ('2027-01-01') TO ('2027-02-01')
      WITH (fillfactor = 90, autovacuum_vacuum_scale_factor = 0.02);
    ALTER TABLE chg_new.trip_y2027m01 OWNER TO tollprod_owner;
    GRANT SELECT ON chg_new.trip_y2027m01 TO ro_support;
  END IF;
END $$;

GRANT SELECT ON chg_new.trip TO app_billing, app_enforcement, app_interop, app_portal, ro_support, rpt_repl;
GRANT SELECT, INSERT, UPDATE ON chg_new.trip TO app_posting;
GRANT UPDATE (review_note), UPDATE (trip_status) ON chg_new.trip TO app_billing;
GRANT UPDATE (trip_status) ON chg_new.trip TO app_enforcement;

-- Every insert and update on toll.trip is repeated on the copy in the same transaction.
-- (Deletes are refused on toll.trip by trg_trip_no_delete.)
CREATE FUNCTION chg_ctl.mirror_trip() RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, pg_temp AS $$
BEGIN
  IF TG_OP = 'UPDATE' AND (OLD.trip_id <> NEW.trip_id OR OLD.trip_date <> NEW.trip_date) THEN
    DELETE FROM chg_new.trip WHERE trip_id = OLD.trip_id AND trip_date = OLD.trip_date;
  END IF;
  INSERT INTO chg_new.trip AS n (trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
                                 axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified)
  VALUES (NEW.trip_id, NEW.trip_date, NEW.plaza_id, NEW.lane_id, NEW.passage_ts, NEW.account_id, NEW.tag_id, NEW.plate_state, NEW.plate_no,
          NEW.axle_class, NEW.fare_cents, NEW.payment_kind, NEW.trip_status, NEW.review_note, NEW.created_at, NEW.last_modified)
  ON CONFLICT (trip_id, trip_date) DO UPDATE
    SET plaza_id = EXCLUDED.plaza_id, lane_id = EXCLUDED.lane_id, passage_ts = EXCLUDED.passage_ts, account_id = EXCLUDED.account_id,
        tag_id = EXCLUDED.tag_id, plate_state = EXCLUDED.plate_state, plate_no = EXCLUDED.plate_no, axle_class = EXCLUDED.axle_class,
        fare_cents = EXCLUDED.fare_cents, payment_kind = EXCLUDED.payment_kind, trip_status = EXCLUDED.trip_status,
        review_note = EXCLUDED.review_note, created_at = EXCLUDED.created_at, last_modified = EXCLUDED.last_modified;
  RETURN NULL;
END $$;
ALTER FUNCTION chg_ctl.mirror_trip() OWNER TO tollprod_owner;
REVOKE ALL ON FUNCTION chg_ctl.mirror_trip() FROM PUBLIC;

-- Runs a statement that needs a short lock on a table in use. Gives up after 1 second, waits, tries again.
CREATE PROCEDURE chg_ctl.with_short_lock(p_sql text, p_tries int DEFAULT 120) LANGUAGE plpgsql AS $$
BEGIN
  FOR i IN 1 .. p_tries LOOP
    BEGIN
      SET LOCAL lock_timeout = '1s';
      EXECUTE p_sql;
      RAISE NOTICE 'done at attempt %: %', i, left(p_sql, 90);
      RETURN;
    EXCEPTION WHEN lock_not_available THEN NULL;
    END;
    PERFORM pg_sleep(10);
  END LOOP;
  RAISE EXCEPTION 'no lock after % tries: %', p_tries, p_sql;
END $$;

-- Called between batches. Waits while reporting is more than 10 minutes behind (limit 15), and stops the
-- copy if the WAL kept for reporting passes 150 GB (planning limit 200, slot lost at 250).
CREATE FUNCTION chg_ctl.ok_to_go_on() RETURNS boolean LANGUAGE plpgsql AS $$
DECLARE v_lag interval; v_gb numeric;
BEGIN
  LOOP
    IF (SELECT stop_requested FROM chg_ctl.control) THEN RETURN false; END IF;
    SELECT pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn) / 1e9 INTO v_gb FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
    IF v_gb > 150 THEN RAISE EXCEPTION 'reporting backlog is % GB, copy stopped', round(v_gb); END IF;
    PERFORM pg_stat_clear_snapshot();

… (the rest is in the original file)
```

## sql/04\_tollprod\_trip\_copy\_rows.sql

[Open the file](output/sql/04_tollprod_trip_copy_rows.sql) · SQL code, 4 KB

```
-- 04  tollprod  Copy the rows of toll.trip into the replacement. Online, 250,000 rows per transaction.
-- CHG0051877.  Run as postgres on tollprod-db1 in tmux. Planned 20 h 11 min (rehearsed 16 h 08 min).
-- Stop it:    UPDATE chg_ctl.control SET stop_requested = true;      (takes effect at the next batch)
-- Restart it: run this file again. It carries on from the last committed batch.
-- Watch it:   SELECT * FROM chg_ctl.progress WHERE tbl = 'toll.trip' ORDER BY part;
\set ON_ERROR_STOP on
\timing on

CREATE OR REPLACE PROCEDURE chg_ctl.copy_trip(p_batch int DEFAULT 250000) LANGUAGE plpgsql AS $$
DECLARE r record; v_last bigint; v_max bigint; v_read bigint; v_added bigint; v_try int;
BEGIN
  IF current_setting('session_replication_role') <> 'replica' THEN RAISE EXCEPTION 'run through script 04'; END IF;
  FOR r IN SELECT part, last_id, hi_id FROM chg_ctl.progress WHERE tbl = 'toll.trip' AND finished_at IS NULL ORDER BY part LOOP
    v_last := r.last_id;
    UPDATE chg_ctl.progress SET started_at = coalesce(started_at, clock_timestamp()) WHERE tbl = 'toll.trip' AND part = r.part;
    COMMIT;
    LOOP
      v_try := 0;
      LOOP
        BEGIN
          -- a row the mirror has already written is newer than the one read here, so it is left alone
          EXECUTE format($q$
            WITH b AS MATERIALIZED (
              SELECT * FROM toll.%1$I WHERE trip_id > $1 AND trip_id <= $2 ORDER BY trip_id LIMIT $3),
            i AS (
              INSERT INTO chg_new.%1$I (trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
                                        axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified)
              SELECT trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
                     axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified FROM b
              ON CONFLICT (trip_id, trip_date) DO NOTHING RETURNING 1)
            SELECT (SELECT max(trip_id) FROM b), (SELECT count(*) FROM b), (SELECT count(*) FROM i)$q$, r.part)
          INTO v_max, v_read, v_added USING v_last::int, r.hi_id::int, p_batch;
          EXIT;
        EXCEPTION WHEN deadlock_detected THEN           -- the copy gives way, never the application
          v_try := v_try + 1;
          IF v_try > 50 THEN RAISE; END IF;
        END;
        PERFORM pg_sleep(0.5);
      END LOOP;
      UPDATE chg_ctl.progress SET last_id = coalesce(v_max, last_id), rows_read = rows_read + v_read, rows_added = rows_added + v_added,
             updated_at = clock_timestamp(), finished_at = CASE WHEN v_read < p_batch THEN clock_timestamp() END
       WHERE tbl = 'toll.trip' AND part = r.part;
      COMMIT;
      EXIT WHEN v_read < p_batch;
      v_last := v_max;
      IF NOT chg_ctl.ok_to_go_on() THEN RAISE NOTICE 'stopped on request at % id %', r.part, v_last; RETURN; END IF;
      COMMIT;
    END LOOP;
    PERFORM ops.note_job('CHG0051877 copy_trip', 'OK', r.part || ' copied');
    COMMIT;
    IF NOT chg_ctl.ok_to_go_on() THEN RAISE NOTICE 'stopped on request after %', r.part; RETURN; END IF;
    COMMIT;
  END LOOP;
END $$;

UPDATE chg_ctl.control SET stop_requested = false;
-- replica: the copy does not re-check foreign keys row by row. The original already enforces the same two keys on
-- every row, and checking them again would lock and log an account row for each of 1.5 billion trips.
SET session_replication_role = replica;
SET deadlock_timeout = '100ms';
SET work_mem = '256MB';
CALL chg_ctl.copy_trip(250000);
RESET session_replication_role;

SELECT count(*) FILTER (WHERE finished_at IS NOT NULL) AS partitions_done, count(*) AS partitions, sum(rows_read) AS rows_read, sum(rows_added) AS rows_added
  FROM chg_ctl.progress WHERE tbl = 'toll.trip';
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM chg_ctl.progress WHERE tbl = 'toll.trip' AND finished_at IS NULL) THEN
    RAISE EXCEPTION 'copy is not finished, run script 04 again';
  END IF;
END $$;
```

## sql/05\_tollprod\_trip\_indexes.sql

[Open the file](output/sql/05_tollprod_trip_indexes.sql) · SQL code, 2 KB

```
-- 05  tollprod  Build the other four indexes on the copy of toll.trip, one partition at a time.
-- CHG0051877.  Run as postgres on tollprod-db1 in tmux. Planned 5 h 16 min (rehearsed 4 h 13 min with plain builds).
-- CONCURRENTLY because the mirror writes to the copy inside posting's own transactions: a plain CREATE INDEX
-- would hold those writes, and so posting, for as long as the build takes.
-- Safe to run again: finished indexes are skipped, half-built ones are dropped and redone.
\set ON_ERROR_STOP on
\timing on
SET maintenance_work_mem = '8GB';
SET max_parallel_maintenance_workers = 4;

SELECT format('DROP INDEX CONCURRENTLY chg_new.%I', c.relname)
  FROM pg_index x JOIN pg_class c ON c.oid = x.indexrelid JOIN pg_inherits i ON i.inhrelid = x.indrelid
 WHERE i.inhparent = 'chg_new.trip'::regclass AND NOT x.indisvalid
\gexec

SELECT format(d.ddl, c.relname)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 CROSS JOIN (VALUES
   (1, 'CREATE UNIQUE INDEX CONCURRENTLY IF NOT EXISTS %1$s_lane_id_passage_ts_trip_date_key ON chg_new.%1$s (lane_id, passage_ts, trip_date)'),
   (2, 'CREATE INDEX CONCURRENTLY IF NOT EXISTS %1$s_account_id_trip_date_idx ON chg_new.%1$s (account_id, trip_date)'),
   (3, 'CREATE INDEX CONCURRENTLY IF NOT EXISTS %1$s_plate_state_plate_no_trip_date_idx ON chg_new.%1$s (plate_state, plate_no, trip_date) WHERE (account_id IS NULL)'),
   (4, 'CREATE INDEX CONCURRENTLY IF NOT EXISTS %1$s_last_modified_idx ON chg_new.%1$s (last_modified)')) AS d(n, ddl)
 WHERE i.inhparent = 'chg_new.trip'::regclass
 ORDER BY d.n, c.relname
\gexec

DO $$
DECLARE n_part int; n_idx int;
BEGIN
  SELECT count(*) INTO n_part FROM pg_inherits WHERE inhparent = 'chg_new.trip'::regclass;
  SELECT count(*) INTO n_idx FROM pg_index x JOIN pg_inherits i ON i.inhrelid = x.indrelid WHERE i.inhparent = 'chg_new.trip'::regclass AND x.indisvalid;
  IF n_idx <> n_part * 5 THEN RAISE EXCEPTION '% valid indexes on % partitions, expected %', n_idx, n_part, n_part * 5; END IF;
  RAISE NOTICE '% partitions, % valid indexes', n_part, n_idx;
END $$;
```

## sql/06\_tollprod\_trip\_vacuum\_compare.sql

[Open the file](output/sql/06_tollprod_trip_vacuum_compare.sql) · SQL code, 3 KB

```
-- 06  tollprod  Vacuum and analyze the copy of toll.trip, compare it with the original, prebuild mv_plaza_month.
-- CHG0051877.  Run as postgres on tollprod-db1. Planned 2 h 01 min + 56 min + about 25 min. Online.
\set ON_ERROR_STOP on
\timing on
VACUUM (FREEZE, ANALYZE) chg_new.trip;

-- Each month is compared inside one statement, so both sides are read at the same instant.
-- The fingerprint ties each trip number to its own fare, status and account: a number that moved to a different trip changes it.
CREATE OR REPLACE PROCEDURE chg_ctl.compare_trip() LANGUAGE plpgsql AS $$
DECLARE p text; v_bad int;
BEGIN
  FOR p IN SELECT part FROM chg_ctl.progress WHERE tbl = 'toll.trip' ORDER BY part LOOP
    EXECUTE format($q$
      INSERT INTO chg_ctl.compare(tbl, part, rows_old, rows_new, cents_old, cents_new, fingerprint_old, fingerprint_new, ok)
      SELECT 'toll.trip', %1$L, o.n, w.n, o.c, w.c, o.f, w.f, (o.n, o.c, o.f) IS NOT DISTINCT FROM (w.n, w.c, w.f)
        FROM (SELECT count(*) n, sum(fare_cents) c, sum(hashint8extended(trip_id::bigint, fare_cents + 1000003 * ascii(trip_status) + coalesce(account_id, 0))::numeric) f FROM toll.%1$I) o,
             (SELECT count(*) n, sum(fare_cents) c, sum(hashint8extended(trip_id, fare_cents + 1000003 * ascii(trip_status) + coalesce(account_id, 0))::numeric) f FROM chg_new.%1$I) w
      ON CONFLICT (tbl, part) DO UPDATE SET rows_old = EXCLUDED.rows_old, rows_new = EXCLUDED.rows_new, cents_old = EXCLUDED.cents_old,
        cents_new = EXCLUDED.cents_new, fingerprint_old = EXCLUDED.fingerprint_old, fingerprint_new = EXCLUDED.fingerprint_new,
        ok = EXCLUDED.ok, checked_at = clock_timestamp()$q$, p);
    COMMIT;
  END LOOP;
  SELECT count(*) INTO v_bad FROM chg_ctl.compare WHERE tbl = 'toll.trip' AND NOT ok;
  IF v_bad > 0 THEN RAISE EXCEPTION '% months do not agree, see chg_ctl.compare. Do not swap.', v_bad; END IF;
END $$;
CALL chg_ctl.compare_trip();
SELECT count(*) AS months, count(*) FILTER (WHERE ok) AS agree, sum(rows_old) AS rows_old, sum(rows_new) AS rows_new FROM chg_ctl.compare WHERE tbl = 'toll.trip';

-- mv_plaza_month reads toll.trip, so it has to move with it. Filling it here saves about 20 minutes of the window.
DROP MATERIALIZED VIEW IF EXISTS chg_new.mv_plaza_month;
CREATE MATERIALIZED VIEW chg_new.mv_plaza_month AS
 SELECT plaza_id,
    (date_trunc('month'::text, (trip_date)::timestamp with time zone))::date AS month,
    count(*) AS trips,
    sum(fare_cents) AS fares_cents
   FROM chg_new.trip
  GROUP BY plaza_id, ((date_trunc('month'::text, (trip_date)::timestamp with time zone))::date);
CREATE UNIQUE INDEX mv_plaza_month_uq ON chg_new.mv_plaza_month (plaza_id, month);
ALTER MATERIALIZED VIEW chg_new.mv_plaza_month OWNER TO tollprod_owner;
GRANT SELECT ON chg_new.mv_plaza_month TO ro_support;
ANALYZE chg_new.mv_plaza_month;
INSERT INTO chg_ctl.milestone(name) VALUES ('trip copy verified') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp(), lsn = pg_current_wal_lsn();

\echo '== GATE for script 07: the feed must be nearly level before it is stopped (under 1 GB)'
SELECT pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) AS reporting_backlog FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
```

## sql/07\_tollrpt\_trip\_widen.sql

[Open the file](output/sql/07_tollrpt_trip_widen.sql) · SQL code, 4 KB

```
-- 07  tollrpt  Weekend 1. Stop the feed, widen toll.trip, refill mv_daily_revenue.
-- CHG0051877.  Run as postgres on tollrpt-db1 in tmux, Sat 24 Oct, once script 06 has finished on tollprod
-- and its last line shows the backlog under 1 GB. Planned 19 h 25 min (rehearsed 15 h 32 min). Latest start 18:30 Sat.
-- Needs 339 GB for the new copy; 5.1 floor on this server is 180 GB free.
-- To stop it: Ctrl-C. The ALTER is one transaction, so everything including the views comes back as it was.
-- Then run script 13 to restart the feed.
\set ON_ERROR_STOP on
\timing on
DO $$ BEGIN
  IF current_database() <> 'tollrpt' THEN RAISE EXCEPTION 'this is %, expected tollrpt', current_database(); END IF;
  IF (SELECT subbinary FROM pg_subscription WHERE subname = 'sub_rpt') THEN RAISE EXCEPTION 'feed is still binary, run script 02'; END IF;
  IF to_regclass('toll.trip_y2027m01') IS NULL THEN RAISE EXCEPTION 'January 2027 partition missing: did rpt-partition run at 02:15 on the 24th?'; END IF;
END $$;
\! df -BGB /pgdata 2>/dev/null || true
\echo '== analyst flags before'
SELECT count(*) AS flags, count(DISTINCT trip_id) AS trips, sum(trip_id::bigint) AS sum_trip_id FROM rpt.trip_flag;

ALTER SUBSCRIPTION sub_rpt DISABLE;
DO $$ BEGIN
  FOR i IN 1..60 LOOP
    PERFORM pg_stat_clear_snapshot();
    EXIT WHEN NOT EXISTS (SELECT 1 FROM pg_stat_subscription WHERE subname = 'sub_rpt' AND pid IS NOT NULL);
    PERFORM pg_sleep(1);
    IF i = 60 THEN RAISE EXCEPTION 'apply worker still running'; END IF;
  END LOOP;
END $$;

SELECT pg_terminate_backend(pid) FROM pg_stat_activity
 WHERE datname = 'tollrpt' AND usename IN ('rpt_analyst','rpt_board','rpt_loader') AND pid <> pg_backend_pid();

BEGIN;
SET LOCAL lock_timeout = '60s';
SET LOCAL maintenance_work_mem = '8GB';
DROP VIEW rpt.v_dispute_rate, rpt.v_leakage, rpt.v_trip_detail;
DROP MATERIALIZED VIEW rpt.mv_daily_revenue;

ALTER TABLE toll.trip ALTER COLUMN trip_id TYPE bigint;

CREATE MATERIALIZED VIEW rpt.mv_daily_revenue AS
 SELECT trip_date,
    plaza_id,
    payment_kind,
    count(*) AS trips,
    sum(fare_cents) AS fares_cents,
    max(trip_id) AS high_trip
   FROM toll.trip
  GROUP BY trip_date, plaza_id, payment_kind
  WITH NO DATA;
CREATE UNIQUE INDEX mv_daily_revenue_uq ON rpt.mv_daily_revenue USING btree (trip_date, plaza_id, payment_kind);
ALTER MATERIALIZED VIEW rpt.mv_daily_revenue OWNER TO rpt_owner;
GRANT SELECT ON rpt.mv_daily_revenue TO rpt_analyst, rpt_board;

CREATE VIEW rpt.v_dispute_rate AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS disputed
   FROM (billing.dispute_item d
     JOIN toll.trip t ON ((t.trip_id = d.source_txn)))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);
CREATE VIEW rpt.v_leakage AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS trips,
    count(l.invoice_line_id) AS billed
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date))))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);
CREATE VIEW rpt.v_trip_detail AS
 SELECT t.trip_id,
    t.trip_date,
    p.name AS plaza,
    t.fare_cents,
    t.trip_status,
    f.flag
   FROM ((toll.trip t
     JOIN roadside.plaza p USING (plaza_id))
     LEFT JOIN rpt.trip_flag f USING (trip_id));
ALTER VIEW rpt.v_dispute_rate OWNER TO rpt_owner;
ALTER VIEW rpt.v_leakage OWNER TO rpt_owner;
ALTER VIEW rpt.v_trip_detail OWNER TO rpt_owner;
GRANT SELECT ON rpt.v_dispute_rate, rpt.v_leakage, rpt.v_trip_detail TO rpt_analyst;
GRANT SELECT ON rpt.v_leakage TO rpt_board;
COMMIT;

REFRESH MATERIALIZED VIEW rpt.mv_daily_revenue;
ANALYZE toll.trip;
ANALYZE rpt.mv_daily_revenue;
\echo '== now run script 13 to restart the feed'
```

## sql/08\_tollprod\_w1\_stop\_work.sql

[Open the file](output/sql/08_tollprod_w1_stop_work.sql) · SQL code, 2 KB

```
-- 08  tollprod  Window 1 (Sun 25 Oct, 01:00). Keep the applications out.
-- CHG0051877.  Run as postgres on tollprod-db1 after the service owners have stopped their services.
-- Sets each application login's connection limit to 0 (old values kept in chg_ctl.role_limit) and ends
-- whatever is still connected. rpt_repl is left alone. Script 12 puts the limits back.
\set ON_ERROR_STOP on
BEGIN;
INSERT INTO chg_ctl.role_limit
SELECT rolname, rolconnlimit FROM pg_roles
 WHERE rolname IN ('app_posting','app_billing','app_portal','app_interop','app_enforcement','ro_support')
ON CONFLICT (rolname) DO NOTHING;      -- a second run must not save the zeros
DO $$ DECLARE r record; BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'expected six application logins'; END IF;
  FOR r IN SELECT rolname FROM chg_ctl.role_limit LOOP EXECUTE format('ALTER ROLE %I CONNECTION LIMIT 0', r.rolname); END LOOP;
END $$;
COMMIT;

SELECT usename, count(*), min(xact_start) AS oldest_transaction FROM pg_stat_activity
 WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit) GROUP BY 1;
SELECT count(pg_terminate_backend(pid)) AS ended FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit);
SELECT pg_sleep(3);
DO $$ DECLARE n int; BEGIN
  PERFORM pg_stat_clear_snapshot();
  SELECT count(*) INTO n FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit);
  IF n > 0 THEN RAISE EXCEPTION '% application sessions still connected', n; END IF;
  SELECT count(*) INTO n FROM pg_prepared_xacts;
  IF n > 0 THEN RAISE EXCEPTION '% prepared transactions open', n; END IF;
  RAISE NOTICE 'applications are out';
END $$;
```

## sql/09\_tollprod\_w1\_trip\_swap.sql

[Open the file](output/sql/09_tollprod_w1_trip_swap.sql) · SQL code, 18 KB

```
-- 09  tollprod  Window 1. Exchange toll.trip for its replacement, with everything that hangs off it.
-- CHG0051877.  Run as postgres on tollprod-db1 after script 08. Planned 2 min 41 s (rehearsed 2 min 08 s).
-- One transaction: if any line fails, nothing has changed. Backout after commit: script 91.
\set ON_ERROR_STOP on
\timing on

-- Everything written in the last day must be identical on both sides. Nothing is writing now.
DO $$
DECLARE o record; n record; since timestamptz := now() - interval '1 day';
BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are still connected, run script 08'; END IF;
  IF EXISTS (SELECT 1 FROM chg_ctl.progress WHERE tbl = 'toll.trip' AND finished_at IS NULL) THEN RAISE EXCEPTION 'copy not finished'; END IF;
  IF (SELECT count(*) FROM chg_ctl.compare WHERE tbl = 'toll.trip' AND ok) <> (SELECT count(*) FROM chg_ctl.progress WHERE tbl = 'toll.trip') THEN RAISE EXCEPTION 'comparison missing or not clean, run script 06'; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_trigger WHERE tgrelid = 'toll.trip'::regclass AND tgname = 'trg_zz_mirror' AND tgenabled = 'O') THEN RAISE EXCEPTION 'mirror trigger is not on'; END IF;
  SELECT count(*) c, sum(fare_cents) f, sum(hashint8extended(trip_id::bigint, fare_cents + ascii(trip_status))::numeric) h INTO o FROM toll.trip WHERE last_modified >= since;
  SELECT count(*) c, sum(fare_cents) f, sum(hashint8extended(trip_id, fare_cents + ascii(trip_status))::numeric) h INTO n FROM chg_new.trip WHERE last_modified >= since;
  IF o IS DISTINCT FROM n THEN RAISE EXCEPTION 'last day differs: old % new %', o, n; END IF;
  RAISE NOTICE 'last day agrees: % rows', o.c;
END $$;

BEGIN;
SET LOCAL lock_timeout = '15s';
SET LOCAL client_min_messages = warning;
LOCK TABLE toll.trip, chg_new.trip, billing.invoice_line, toll.trip_adjustment IN ACCESS EXCLUSIVE MODE;

-- 1. what reads the old table
DROP VIEW account.v_recent_activity, billing.v_statement_line, billing.v_unbilled_trip,
          enforcement.v_case_lead, interop.v_outbound_trip, toll.v_trip_current;
DROP MATERIALIZED VIEW toll.mv_plaza_month;

-- 2. what points at it, and what it points at. The old table's own two keys go now because dropping them later
--    (or dropping the table with them in place) would lock account.account and roadside.lane outside a window.
ALTER TABLE billing.invoice_line DROP CONSTRAINT invoice_line_trip_fk;
ALTER TABLE toll.trip_adjustment DROP CONSTRAINT trip_adjustment_trip_fk;
ALTER TABLE toll.trip DROP CONSTRAINT IF EXISTS trip_account_fk, DROP CONSTRAINT IF EXISTS trip_lane_fk;
DO $$ DECLARE r record; BEGIN        -- they sit on the partitions instead if script 91 was used before
  FOR r IN SELECT conrelid::regclass AS t, conname FROM pg_constraint WHERE contype = 'f' AND conrelid IN (SELECT inhrelid FROM pg_inherits WHERE inhparent = 'toll.trip'::regclass) LOOP
    EXECUTE format('ALTER TABLE %s DROP CONSTRAINT %I', r.t, r.conname);
  END LOOP;
END $$;
DROP TRIGGER trg_zz_mirror ON toll.trip;

-- 3. the counter. Detached first: it belongs to the old table's column and would be dropped with it.
ALTER SEQUENCE toll.trip_trip_id_seq OWNED BY NONE;
ALTER SEQUENCE toll.trip_trip_id_seq AS bigint;

-- 4. finish the copy: attach the partition indexes to their parents (catalogue only, nothing is built)
DO $$
DECLARE p text; pre boolean := to_regclass('chg_new.trip_passage_uq') IS NOT NULL;
BEGIN
  IF pre THEN RETURN; END IF;                -- already done before an earlier backout
  EXECUTE 'ALTER TABLE ONLY chg_new.trip ADD CONSTRAINT trip_passage_uq UNIQUE (lane_id, passage_ts, trip_date)';
  EXECUTE 'CREATE INDEX trip_account_idx ON ONLY chg_new.trip (account_id, trip_date)';
  EXECUTE 'CREATE INDEX trip_plate_idx ON ONLY chg_new.trip (plate_state, plate_no, trip_date) WHERE (account_id IS NULL)';
  EXECUTE 'CREATE INDEX trip_modified_idx ON ONLY chg_new.trip (last_modified)';
  FOR p IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'chg_new.trip'::regclass ORDER BY 1 LOOP
    EXECUTE format('ALTER TABLE chg_new.%1$I ADD CONSTRAINT %2$I UNIQUE USING INDEX %2$I', p, p || '_lane_id_passage_ts_trip_date_key');
    EXECUTE format('ALTER INDEX chg_new.trip_passage_uq ATTACH PARTITION chg_new.%I', p || '_lane_id_passage_ts_trip_date_key');
    EXECUTE format('ALTER INDEX chg_new.trip_account_idx ATTACH PARTITION chg_new.%I', p || '_account_id_trip_date_idx');
    EXECUTE format('ALTER INDEX chg_new.trip_plate_idx ATTACH PARTITION chg_new.%I', p || '_plate_state_plate_no_trip_date_idx');
    EXECUTE format('ALTER INDEX chg_new.trip_modified_idx ATTACH PARTITION chg_new.%I', p || '_last_modified_idx');
  END LOOP;
END $$;
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_index WHERE indrelid = 'chg_new.trip'::regclass AND NOT indisvalid) THEN RAISE EXCEPTION 'a parent index did not become valid'; END IF;
END $$;

-- 5. the exchange. Publication first, so the old table can never send to reporting under its new name.
ALTER PUBLICATION pub_rpt DROP TABLE toll.trip;
DO $$
DECLARE r record;
BEGIN
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'toll.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE toll.%I SET SCHEMA chg_old', r.relname);
  END LOOP;
  ALTER TABLE toll.trip SET SCHEMA chg_old;
  ALTER STATISTICS toll.trip_plaza_lane_st SET SCHEMA chg_old;
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'chg_new.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE chg_new.%I SET SCHEMA toll', r.relname);
  END LOOP;
  ALTER TABLE chg_new.trip SET SCHEMA toll;
  ALTER STATISTICS chg_new.trip_plaza_lane_st SET SCHEMA toll;
  ALTER MATERIALIZED VIEW chg_new.mv_plaza_month SET SCHEMA toll;
END $$;
ALTER PUBLICATION pub_rpt ADD TABLE ONLY toll.trip;
ALTER SEQUENCE toll.trip_trip_id_seq OWNED BY toll.trip.trip_id;

-- 6. triggers (not on the copy until now, or every copied row would have been audited and re-dated)
CREATE TRIGGER trg_trip_audit AFTER UPDATE ON toll.trip FOR EACH ROW EXECUTE FUNCTION toll.log_trip_change();
CREATE TRIGGER trg_trip_no_delete BEFORE DELETE ON toll.trip FOR EACH ROW EXECUTE FUNCTION toll.refuse_delete();
CREATE TRIGGER trg_trip_touch BEFORE UPDATE ON toll.trip FOR EACH ROW EXECUTE FUNCTION toll.touch_last_modified();

-- 7. the interop bookmark (10 rows) and the acknowledgement record
ALTER TABLE interop.outbound_watermark ALTER COLUMN last_trip_id TYPE bigint;
ALTER TYPE interop.trip_ack ALTER ATTRIBUTE home_trip_no TYPE bigint;

-- 8. functions. The 4-byte versions must go: left in place, PostgreSQL would go on choosing them.
DROP FUNCTION IF EXISTS billing.add_invoice_line(bigint, integer, date, integer);
DROP FUNCTION IF EXISTS billing.credit_line(integer, integer, character varying, character varying);
DROP FUNCTION IF EXISTS enforcement.open_case(character, character varying, integer[], bigint);
DROP FUNCTION IF EXISTS toll.adjust_fare(integer, date, integer, character varying, character varying);
DROP FUNCTION IF EXISTS toll.format_trip_no(integer);
DROP FUNCTION IF EXISTS toll.lock_trip(integer);
DROP FUNCTION IF EXISTS toll.post_trip(integer, timestamp with time zone, bigint, bigint, character, character varying, smallint, integer, character);

CREATE OR REPLACE FUNCTION billing.add_invoice_line(p_invoice_id bigint, p_trip_id bigint, p_trip_date date, p_amount_cents integer) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE v_line bigint;
BEGIN
  INSERT INTO billing.invoice_line(invoice_id, trip_id, trip_date, amount_cents)
  VALUES (p_invoice_id, p_trip_id, p_trip_date, p_amount_cents)
  RETURNING invoice_line_id INTO v_line;
  UPDATE toll.trip SET trip_status = 'B' WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  RETURN v_line;
END $$;


… (the rest is in the original file)
```

## sql/10\_tollprod\_w1\_small\_tables.sql

[Open the file](output/sql/10_tollprod_w1_small_tables.sql) · SQL code, 2 KB

```
-- 10  tollprod  Window 1. Widen trip_adjustment, trip_stage and away_trip in place (manual 7.2).
-- CHG0051877.  Run as postgres on tollprod-db1 after script 09. Planned 2 h 16 min in all.
-- Each table is its own transaction. Ctrl-C leaves the table being worked on as it was and keeps the ones before it.
-- STOP RULE: interop.away_trip must start by 02:00 (it needs 1 h 45 min, and the work has to end by 03:45) with 406 GB free on /pgdata.
-- If it cannot, press Ctrl-C (after 02:00 the script stops itself), go on to script 11, and use the fallback in plan section 6.
\set ON_ERROR_STOP on
\timing on
SET lock_timeout = '15s';
SET maintenance_work_mem = '8GB';
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are connected'; END IF;
  IF (SELECT format_type(atttypid, atttypmod) FROM pg_attribute WHERE attrelid = 'toll.trip'::regclass AND attname = 'trip_id') <> 'bigint' THEN RAISE EXCEPTION 'script 09 has not run'; END IF;
END $$;

\echo '== toll.trip_adjustment, planned 23 min 54 s'
BEGIN;
ALTER TABLE toll.trip_adjustment DROP CONSTRAINT trip_adjustment_trip_fk;
ALTER TABLE toll.trip_adjustment ALTER COLUMN trip_id TYPE bigint;
ALTER TABLE toll.trip_adjustment ADD CONSTRAINT trip_adjustment_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date) NOT VALID;
COMMIT;
ANALYZE toll.trip_adjustment;

\echo '== roadside.trip_stage, allow 7 min 30 s (not in the rehearsal, estimated from its size)'
ALTER TABLE roadside.trip_stage ALTER COLUMN posted_trip_id TYPE bigint;
ANALYZE roadside.trip_stage;

\echo '== time check: away_trip must start by 02:00. Ctrl-C now if it is later, or if /pgdata has less than 406 GB free'
SELECT clock_timestamp()::timestamp(0) AS now;
\! df -BGB /pgdata 2>/dev/null || true
DO $$ BEGIN IF (clock_timestamp() AT TIME ZONE 'America/Chicago')::time BETWEEN '02:00' AND '05:00' THEN RAISE EXCEPTION 'after 02:00, too late to start away_trip'; END IF; END $$;
\echo '== interop.away_trip, planned 1 h 44 min 58 s'
ALTER TABLE interop.away_trip ALTER COLUMN home_ref TYPE bigint;
ANALYZE interop.away_trip;
```

## sql/11\_tollprod\_w1\_check.sql

[Open the file](output/sql/11_tollprod_w1_check.sql) · SQL code, 4 KB

```
-- 11  tollprod  Window 1 checks. Changes nothing: the test posting is rolled back (it uses up one number).
-- CHG0051877.  Run as postgres on tollprod-db1. All checks must pass before script 12. If not, script 91.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE v text; n int; v_id bigint; v_again bigint; l roadside.lane;
BEGIN
  -- types
  SELECT string_agg(format('%s.%s', a.attrelid::regclass, a.attname), ', ') INTO v
    FROM pg_attribute a WHERE (a.attrelid::regclass::text, a.attname) IN (('toll.trip','trip_id'),('toll.trip_adjustment','trip_id'),
       ('roadside.trip_stage','posted_trip_id'),('interop.away_trip','home_ref'),('interop.outbound_watermark','last_trip_id'))
     AND a.atttypid <> 'bigint'::regtype;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'still 4-byte: %', v; END IF;
  -- shape of the new toll.trip against the old one (the new one has January 2027 as well)
  SELECT count(*) INTO n FROM pg_inherits WHERE inhparent = 'toll.trip'::regclass;
  IF n < 97 OR n < (SELECT count(*) FROM pg_inherits WHERE inhparent = 'chg_old.trip'::regclass) THEN RAISE EXCEPTION '% partitions', n; END IF;
  SELECT count(*) INTO n FROM pg_index WHERE indrelid = 'toll.trip'::regclass AND indisvalid;
  IF n <> 5 THEN RAISE EXCEPTION '% valid indexes on toll.trip, expected 5', n; END IF;
  SELECT count(*) INTO n FROM pg_trigger WHERE tgrelid = 'toll.trip'::regclass AND NOT tgisinternal;
  IF n <> 3 THEN RAISE EXCEPTION '% triggers on toll.trip, expected 3', n; END IF;
  SELECT count(*) INTO n FROM pg_publication_tables WHERE pubname = 'pub_rpt' AND schemaname = 'toll' AND tablename ~ '^trip_y';
  IF n < 97 THEN RAISE EXCEPTION '% partitions published, expected 97', n; END IF;
  IF EXISTS (SELECT 1 FROM pg_publication_tables WHERE schemaname IN ('chg_old','chg_new','chg_ctl')) THEN RAISE EXCEPTION 'a superseded table is still published'; END IF;
  IF pg_get_serial_sequence('toll.trip','trip_id') IS DISTINCT FROM 'toll.trip_trip_id_seq' THEN RAISE EXCEPTION 'counter is not owned by the new table'; END IF;

  -- post a trip as the gateway does, then have the lane repeat it; then one numbered past the old ceiling
  SELECT * INTO l FROM roadside.lane ORDER BY lane_id LIMIT 1;
  BEGIN
    SET LOCAL ROLE app_posting;
    v_id    := toll.post_trip(l.lane_id, '2026-10-25 00:00:00.000001-05', NULL, NULL, 'TX', 'CHGTEST', 2::smallint, 100, 'V');
    v_again := toll.post_trip(l.lane_id, '2026-10-25 00:00:00.000001-05', NULL, NULL, 'TX', 'CHGTEST', 2::smallint, 100, 'V');
    RESET ROLE;
    IF v_id IS NULL OR v_id <> v_again THEN RAISE EXCEPTION 'post_trip gave % then %', v_id, v_again; END IF;
    INSERT INTO toll.trip(trip_id, trip_date, plaza_id, lane_id, passage_ts, fare_cents, payment_kind)
      VALUES (3000000000, '2026-10-25', l.plaza_id, l.lane_id, '2026-10-25 00:00:00.000002-05', 100, 'V');
    -- (an update past the ceiling has to wait for window 2, when audit.trip_change is widened)
    PERFORM toll.adjust_fare(v_id, '2026-10-25', 90, 'TEST', 'CHG0051877');
    IF (SELECT new_fare_cents FROM toll.trip_adjustment WHERE trip_id = v_id) <> 90 THEN RAISE EXCEPTION 'adjust_fare'; END IF;
    IF toll.format_trip_no(3000000000) <> 'BC3000000000' OR toll.format_trip_no(v_id) <> 'BC' || lpad(v_id::text, 10, '0') THEN RAISE EXCEPTION 'format_trip_no'; END IF;
    RAISE EXCEPTION USING errcode = 'ZZ999', message = 'undo the test rows';
  EXCEPTION WHEN sqlstate 'ZZ999' THEN RAISE NOTICE 'test posting worked and was rolled back';
  END;
  RAISE NOTICE 'window 1 checks passed';
END $$;

-- comparison of the newest months once more, old copy against new
SELECT o.m AS month, o.n AS rows_old, w.n AS rows_new, o.n = w.n AND o.c = w.c AS ok
  FROM (SELECT date_trunc('month', trip_date)::date m, count(*) n, sum(fare_cents) c FROM chg_old.trip WHERE trip_date >= '2026-10-01' GROUP BY 1) o
  FULL JOIN (SELECT date_trunc('month', trip_date)::date m, count(*) n, sum(fare_cents) c FROM toll.trip WHERE trip_date >= '2026-10-01' GROUP BY 1) w USING (m);
```

## sql/12\_tollprod\_w1\_resume.sql

[Open the file](output/sql/12_tollprod_w1_resume.sql) · SQL code, 1 KB

```
-- 12  tollprod  Let the applications back in. End of window 1. Service owners then restart their services.
-- CHG0051877.  Run as postgres on tollprod-db1. After this, going back needs its own outage: see script 91.
\set ON_ERROR_STOP on
BEGIN;
DO $$ DECLARE r record; BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'saved limits missing'; END IF;
  FOR r IN SELECT * FROM chg_ctl.role_limit LOOP EXECUTE format('ALTER ROLE %I CONNECTION LIMIT %s', r.rolname, r.rolconnlimit); END LOOP;
END $$;
DELETE FROM chg_ctl.role_limit;
INSERT INTO ops.change_log(change_no, applied_at, applied_by, summary)
VALUES ('CHG0051877', now(), session_user, 'Trip and invoice line numbers widened to 8 bytes. Window 1 done: toll.trip swapped.')
ON CONFLICT (change_no) DO UPDATE SET applied_at = EXCLUDED.applied_at, summary = EXCLUDED.summary;
COMMIT;
SELECT rolname, rolconnlimit FROM pg_roles WHERE rolname LIKE 'app\_%' OR rolname = 'ro_support' ORDER BY 1;
```

## sql/13\_tollrpt\_feed\_resume\_w1.sql

[Open the file](output/sql/13_tollrpt_feed_resume_w1.sql) · SQL code, 1 KB

```
-- 13  tollrpt  Weekend 1. Restart the feed and register the January 2027 partition.
-- CHG0051877.  Run as postgres on tollrpt-db1 when script 07 has finished AND script 12 has run on tollprod.
-- This replaces the rpt-feed-refresh job of 25 Oct 04:30, which is held (it fails while the feed is stopped).
-- copy_data = false: January 2027 is empty, and everything already listed is up to date through the slot.
\set ON_ERROR_STOP on
ALTER SUBSCRIPTION sub_rpt ENABLE;
SELECT pg_sleep(5);
DO $$ BEGIN
  IF to_regclass('toll.trip_y2027m01') IS NULL THEN RAISE EXCEPTION 'January 2027 partition missing on tollrpt'; END IF;
END $$;
ALTER SUBSCRIPTION sub_rpt REFRESH PUBLICATION WITH (copy_data = false);
SELECT srsubstate AS state, count(*) AS tables FROM pg_subscription_rel GROUP BY 1;
\echo '== repeat until it is level with production (by 20:00 Sunday at the latest)'
SELECT now() AS at, received_lsn, latest_end_lsn, latest_end_time FROM pg_stat_subscription WHERE subname = 'sub_rpt';
SELECT max(last_modified) AS newest_trip_change_here FROM toll.trip WHERE trip_date >= current_date - 2;
```

## sql/14\_tollprod\_w1\_validate\_keys.sql

[Open the file](output/sql/14_tollprod_w1_validate_keys.sql) · SQL code, 1 KB

```
-- 14  tollprod  Check the old rows against the two foreign keys that were re-added in window 1. Online.
-- CHG0051877.  Run as postgres on tollprod-db1, Sun 25 Oct from 11:30. Planned 2 h 36 min for invoice_line, about 15 min for trip_adjustment.
-- Takes SHARE UPDATE EXCLUSIVE, allowed outside a window. Needed for the early release (manual 5.2, item 2).
\set ON_ERROR_STOP on
\timing on
ALTER TABLE toll.trip_adjustment VALIDATE CONSTRAINT trip_adjustment_trip_fk;
ALTER TABLE billing.invoice_line VALIDATE CONSTRAINT invoice_line_trip_fk;
SELECT conrelid::regclass AS on_table, conname, confrelid::regclass AS points_at, convalidated FROM pg_constraint
 WHERE contype = 'f' AND conparentid = 0 AND (conrelid = 'toll.trip'::regclass OR confrelid = 'toll.trip'::regclass) ORDER BY 1, 2;
```

## sql/15\_tollprod\_trip\_release\_old.sql

[Open the file](output/sql/15_tollprod_trip_release_old.sql) · SQL code, 2 KB

```
-- 15  tollprod  Release the superseded copy of toll.trip (about 431 GB). This cannot be undone.
-- CHG0051877.  Run as postgres on tollprod-db1, Wed 28 Oct; must be done by Thu 5 Nov 12:00 or window 2 is lost.
-- Refuses to run until 14 days after the swap, or until the records for manual 5.2 are in. To record them:
--   INSERT INTO chg_ctl.signoff VALUES ('toll.trip','backup restore check passed','<name>','<date>','<reference>');
--   INSERT INTO chg_ctl.signoff VALUES ('toll.trip','data owner agreed in writing','<name>','<date>','<reference>');
--   INSERT INTO chg_ctl.signoff VALUES ('toll.trip','platform manager signed','<name>','<date>','<reference>');
-- The fourth condition, validated foreign keys, is read from the database.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE v_swapped timestamptz := (SELECT at FROM chg_ctl.milestone WHERE name = 'trip swapped'); v text;
BEGIN
  IF v_swapped IS NULL THEN RAISE EXCEPTION 'no swap on record'; END IF;
  IF (SELECT format_type(atttypid, atttypmod) FROM pg_attribute WHERE attrelid = 'chg_old.trip'::regclass AND attname = 'trip_id') <> 'integer' THEN
    RAISE EXCEPTION 'chg_old.trip is not the 4-byte copy'; END IF;
  SELECT string_agg(conname, ', ') INTO v FROM pg_constraint
   WHERE contype = 'f' AND (conrelid = 'toll.trip'::regclass OR confrelid = 'toll.trip'::regclass) AND NOT convalidated;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'not validated: %', v; END IF;
  IF now() < v_swapped + interval '14 days' AND (SELECT count(*) FROM chg_ctl.signoff WHERE tbl = 'toll.trip') < 3 THEN
    RAISE EXCEPTION 'inside 14 days and the three sign-offs are not all recorded'; END IF;
  IF EXISTS (SELECT 1 FROM pg_constraint WHERE contype = 'f' AND connamespace = 'chg_old'::regnamespace) THEN
    RAISE EXCEPTION 'the old copy still has foreign keys, dropping it would lock tables in use'; END IF;
END $$;
SET lock_timeout = '2s';
SELECT format('DROP TABLE chg_old.%I', c.relname) FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'chg_old.trip'::regclass ORDER BY 1
\gexec
DROP TABLE chg_old.trip;
INSERT INTO chg_ctl.milestone(name) VALUES ('old trip released');
CHECKPOINT;
\! df -BGB /pgdata 2>/dev/null || true
```

## sql/16\_tollprod\_line\_build\_copy.sql

[Open the file](output/sql/16_tollprod_line_build_copy.sql) · SQL code, 4 KB

```
-- 16  tollprod  Build the empty replacement for billing.invoice_line and start mirroring changes into it.
-- CHG0051877.  Run as postgres on tollprod-db1, Mon 2 Nov 07:00. Online; same locking approach as script 03.
-- Needs the space released by script 15.
\set ON_ERROR_STOP on
\timing on
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM chg_ctl.milestone WHERE name = 'old trip released') THEN RAISE EXCEPTION 'old toll.trip is still on disk, there is no room for a second copy (manual 5.1)'; END IF;
END $$;
\! df -BGB /pgdata 2>/dev/null || true

BEGIN;
CREATE TABLE chg_new.invoice_line (
    invoice_line_id bigint DEFAULT nextval('billing.invoice_line_invoice_line_id_seq'::regclass) NOT NULL,
    invoice_id bigint NOT NULL,
    trip_id bigint NOT NULL,
    trip_date date NOT NULL,
    line_kind character(1) DEFAULT 'T'::bpchar NOT NULL,
    amount_cents integer NOT NULL,
    fee_code character varying(12),
    line_status character(1) DEFAULT 'O'::bpchar NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT invoice_line_pkey PRIMARY KEY (invoice_line_id)
) WITH (fillfactor = '95', autovacuum_vacuum_scale_factor = '0.01', autovacuum_analyze_scale_factor = '0.005');
ALTER TABLE ONLY chg_new.invoice_line ALTER COLUMN fee_code SET STATISTICS 500;
ALTER TABLE chg_new.invoice_line OWNER TO tollprod_owner;
GRANT SELECT ON chg_new.invoice_line TO app_enforcement, app_portal, ro_support, rpt_repl;
GRANT SELECT, INSERT, DELETE, UPDATE ON chg_new.invoice_line TO app_billing;

-- Invoice lines can be deleted. A batch may read a line just before it is deleted and write it to the copy just
-- after, so deleted numbers are remembered and swept out at the end. Numbers are never reused, so the sweep is safe.
CREATE TABLE chg_ctl.line_deleted (invoice_line_id bigint PRIMARY KEY);
ALTER TABLE chg_ctl.line_deleted OWNER TO tollprod_owner;

CREATE FUNCTION chg_ctl.mirror_line() RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, pg_temp AS $$
BEGIN
  IF TG_OP = 'DELETE' OR (TG_OP = 'UPDATE' AND OLD.invoice_line_id <> NEW.invoice_line_id) THEN
    INSERT INTO chg_ctl.line_deleted VALUES (OLD.invoice_line_id) ON CONFLICT DO NOTHING;
    DELETE FROM chg_new.invoice_line WHERE invoice_line_id = OLD.invoice_line_id;
    IF TG_OP = 'DELETE' THEN RETURN NULL; END IF;
  END IF;
  INSERT INTO chg_new.invoice_line AS n (invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified)
  VALUES (NEW.invoice_line_id, NEW.invoice_id, NEW.trip_id, NEW.trip_date, NEW.line_kind, NEW.amount_cents, NEW.fee_code, NEW.line_status, NEW.created_at, NEW.last_modified)
  ON CONFLICT (invoice_line_id) DO UPDATE
    SET invoice_id = EXCLUDED.invoice_id, trip_id = EXCLUDED.trip_id, trip_date = EXCLUDED.trip_date, line_kind = EXCLUDED.line_kind,
        amount_cents = EXCLUDED.amount_cents, fee_code = EXCLUDED.fee_code, line_status = EXCLUDED.line_status,
        created_at = EXCLUDED.created_at, last_modified = EXCLUDED.last_modified;
  RETURN NULL;
END $$;
ALTER FUNCTION chg_ctl.mirror_line() OWNER TO tollprod_owner;
REVOKE ALL ON FUNCTION chg_ctl.mirror_line() FROM PUBLIC;
INSERT INTO chg_ctl.progress(tbl, part) VALUES ('billing.invoice_line', 'all');
COMMIT;

CALL chg_ctl.with_short_lock('ALTER TABLE chg_new.invoice_line ADD CONSTRAINT invoice_line_invoice_fk FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id)');
CALL chg_ctl.with_short_lock('ALTER TABLE chg_new.invoice_line ADD CONSTRAINT invoice_line_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date)');
CALL chg_ctl.with_short_lock('CREATE TRIGGER trg_zz_mirror AFTER INSERT OR UPDATE OR DELETE ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION chg_ctl.mirror_line()');
UPDATE chg_ctl.progress SET hi_id = (SELECT last_value FROM billing.invoice_line_invoice_line_id_seq) WHERE tbl = 'billing.invoice_line';
INSERT INTO chg_ctl.milestone(name) VALUES ('line mirror on');
SELECT * FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line';
```

## sql/17\_tollprod\_line\_copy\_rows.sql

[Open the file](output/sql/17_tollprod_line_copy_rows.sql) · SQL code, 3 KB

```
-- 17  tollprod  Copy the rows of billing.invoice_line into the replacement. Online, 250,000 rows per transaction.
-- CHG0051877.  Run as postgres on tollprod-db1 in tmux. Planned 15 h 54 min (rehearsed 12 h 44 min).
-- Stop and restart exactly as for script 04.
\set ON_ERROR_STOP on
\timing on
CREATE OR REPLACE PROCEDURE chg_ctl.copy_line(p_batch int DEFAULT 250000) LANGUAGE plpgsql AS $$
DECLARE v_last bigint; v_hi bigint; v_max bigint; v_read bigint; v_added bigint; v_try int; v_batches int := 0;
BEGIN
  IF current_setting('session_replication_role') <> 'replica' THEN RAISE EXCEPTION 'run through script 17'; END IF;
  SELECT last_id, hi_id INTO v_last, v_hi FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line' AND finished_at IS NULL;
  IF NOT FOUND THEN RAISE NOTICE 'already finished'; RETURN; END IF;
  UPDATE chg_ctl.progress SET started_at = coalesce(started_at, clock_timestamp()) WHERE tbl = 'billing.invoice_line';
  COMMIT;
  LOOP
    v_try := 0;
    LOOP
      BEGIN
        WITH b AS MATERIALIZED (
          SELECT * FROM billing.invoice_line WHERE invoice_line_id > v_last::int AND invoice_line_id <= v_hi::int ORDER BY invoice_line_id LIMIT p_batch),
        i AS (
          INSERT INTO chg_new.invoice_line (invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified)
          SELECT invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified FROM b
          ON CONFLICT (invoice_line_id) DO NOTHING RETURNING 1)
        SELECT (SELECT max(invoice_line_id) FROM b), (SELECT count(*) FROM b), (SELECT count(*) FROM i) INTO v_max, v_read, v_added;
        EXIT;
      EXCEPTION WHEN deadlock_detected THEN
        v_try := v_try + 1;
        IF v_try > 50 THEN RAISE; END IF;
      END;
      PERFORM pg_sleep(0.5);
    END LOOP;
    UPDATE chg_ctl.progress SET last_id = coalesce(v_max, last_id), rows_read = rows_read + v_read, rows_added = rows_added + v_added,
           updated_at = clock_timestamp(), finished_at = CASE WHEN v_read < p_batch THEN clock_timestamp() END WHERE tbl = 'billing.invoice_line';
    v_batches := v_batches + 1;
    IF v_batches % 100 = 0 OR v_read < p_batch THEN PERFORM ops.note_job('CHG0051877 copy_line', 'OK', 'copied up to line ' || coalesce(v_max, v_last)); END IF;
    COMMIT;
    EXIT WHEN v_read < p_batch;
    v_last := v_max;
    IF NOT chg_ctl.ok_to_go_on() THEN RAISE NOTICE 'stopped on request at line %', v_last; RETURN; END IF;
    COMMIT;
  END LOOP;
END $$;

UPDATE chg_ctl.control SET stop_requested = false;
SET session_replication_role = replica;      -- see script 04
SET deadlock_timeout = '100ms';
SET work_mem = '256MB';
CALL chg_ctl.copy_line(250000);
RESET session_replication_role;
SELECT * FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line';
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line' AND finished_at IS NULL) THEN RAISE EXCEPTION 'copy is not finished, run script 17 again'; END IF;
END $$;
```

## sql/18\_tollprod\_line\_indexes.sql

[Open the file](output/sql/18_tollprod_line_indexes.sql) · SQL code, 1 KB

```
-- 18  tollprod  Build the other three indexes on the copy of billing.invoice_line. Online.
-- CHG0051877.  Run as postgres on tollprod-db1 in tmux. Planned 5 h 05 min (rehearsed 4 h 04 min with plain builds).
-- Sorting spills about 45 GB of temporary files on /pgdata; allowed for in the space figures.
\set ON_ERROR_STOP on
\timing on
SET maintenance_work_mem = '8GB';
SET max_parallel_maintenance_workers = 4;
SELECT format('DROP INDEX CONCURRENTLY chg_new.%I', c.relname) FROM pg_index x JOIN pg_class c ON c.oid = x.indexrelid
 WHERE x.indrelid = 'chg_new.invoice_line'::regclass AND NOT x.indisvalid
\gexec
-- lines deleted while the rows were being copied, before the unique index is built
DELETE FROM chg_new.invoice_line n USING chg_ctl.line_deleted d WHERE n.invoice_line_id = d.invoice_line_id;
CREATE INDEX CONCURRENTLY IF NOT EXISTS invoice_line_invoice_idx ON chg_new.invoice_line USING btree (invoice_id);
CREATE UNIQUE INDEX CONCURRENTLY IF NOT EXISTS invoice_line_trip_kind_uq ON chg_new.invoice_line USING btree (trip_id, trip_date, line_kind) WHERE (line_status <> 'X'::bpchar);
CREATE INDEX CONCURRENTLY IF NOT EXISTS invoice_line_modified_idx ON chg_new.invoice_line USING btree (last_modified);
DO $$ DECLARE n int; BEGIN
  SELECT count(*) INTO n FROM pg_index WHERE indrelid = 'chg_new.invoice_line'::regclass AND indisvalid;
  IF n <> 4 THEN RAISE EXCEPTION '% valid indexes, expected 4', n; END IF;
END $$;
```

## sql/19\_tollprod\_line\_vacuum\_compare.sql

[Open the file](output/sql/19_tollprod_line_vacuum_compare.sql) · SQL code, 2 KB

```
-- 19  tollprod  Vacuum and analyze the copy of billing.invoice_line and compare it with the original. Online.
-- CHG0051877.  Run as postgres on tollprod-db1. Planned 1 h 28 min + 46 min.
\set ON_ERROR_STOP on
\timing on
VACUUM (FREEZE, ANALYZE) chg_new.invoice_line;

CREATE OR REPLACE PROCEDURE chg_ctl.compare_line() LANGUAGE plpgsql AS $$
DECLARE lo bigint := 0; step bigint := 50000000; top bigint; v_bad int;
BEGIN
  SELECT last_value + step INTO top FROM billing.invoice_line_invoice_line_id_seq;
  DELETE FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line';
  WHILE lo < top AND lo < 2147483647 LOOP
    INSERT INTO chg_ctl.compare(tbl, part, rows_old, rows_new, cents_old, cents_new, fingerprint_old, fingerprint_new, ok)
    SELECT 'billing.invoice_line', lpad((lo / 1000000)::text, 4, '0') || 'M', o.n, w.n, o.c, w.c, o.f, w.f, (o.n, o.c, o.f) IS NOT DISTINCT FROM (w.n, w.c, w.f)
      FROM (SELECT count(*) n, sum(amount_cents) c, sum(hashint8extended(invoice_line_id::bigint, trip_id::bigint * 1000 + ascii(line_status))::numeric) f
              FROM billing.invoice_line WHERE invoice_line_id > lo::int AND invoice_line_id <= least(lo + step, 2147483647)::int) o,
           (SELECT count(*) n, sum(amount_cents) c, sum(hashint8extended(invoice_line_id, trip_id * 1000 + ascii(line_status))::numeric) f
              FROM chg_new.invoice_line WHERE invoice_line_id > lo AND invoice_line_id <= least(lo + step, 2147483647)) w;
    COMMIT;
    lo := lo + step;
  END LOOP;
  SELECT count(*) INTO v_bad FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line' AND NOT ok;
  IF v_bad > 0 THEN RAISE EXCEPTION '% ranges do not agree, see chg_ctl.compare. Do not swap.', v_bad; END IF;
END $$;
CALL chg_ctl.compare_line();
SELECT count(*) AS ranges, count(*) FILTER (WHERE ok) AS agree, sum(rows_old) AS rows_old, sum(rows_new) AS rows_new FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line';
INSERT INTO chg_ctl.milestone(name) VALUES ('line copy verified') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp(), lsn = pg_current_wal_lsn();
\echo '== GATE for script 20: under 1 GB'
SELECT pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) AS reporting_backlog FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
```

## sql/20\_tollrpt\_line\_and\_rest\_widen.sql

[Open the file](output/sql/20_tollrpt_line_and_rest_widen.sql) · SQL code, 5 KB

```
-- 20  tollrpt  Weekend 2. Stop the feed, widen billing.invoice_line and everything that is left.
-- CHG0051877.  Run as postgres on tollrpt-db1 in tmux, Sat 7 Nov 00:00. Planned 16 h 10 min (rehearsed 12 h 56 min).
-- Needs 262 GB for the new copy of invoice_line. Not before midnight, not while script 17, 18 or 19 is running on tollprod.
-- Each ALTER is its own transaction. If one is stopped, run the file again: widened columns are skipped quickly.
-- The analysts' flags (rpt.trip_flag) are altered where they stand, and counted before and after.
\set ON_ERROR_STOP on
\timing on
DO $$ BEGIN
  IF current_database() <> 'tollrpt' THEN RAISE EXCEPTION 'this is %, expected tollrpt', current_database(); END IF;
  IF (SELECT subbinary FROM pg_subscription WHERE subname = 'sub_rpt') THEN RAISE EXCEPTION 'feed is still binary, run script 02'; END IF;
END $$;
\! df -BGB /pgdata 2>/dev/null || true
CREATE TEMP TABLE flags_before AS SELECT count(*) AS n, sum(trip_id::bigint) AS s, sum(hashtextextended(flag_id || '/' || trip_id || '/' || flag || '/' || coalesce(flagged_by,''), 0)::numeric) AS h FROM rpt.trip_flag;

ALTER SUBSCRIPTION sub_rpt DISABLE;
DO $$ BEGIN
  FOR i IN 1..60 LOOP
    PERFORM pg_stat_clear_snapshot();
    EXIT WHEN NOT EXISTS (SELECT 1 FROM pg_stat_subscription WHERE subname = 'sub_rpt' AND pid IS NOT NULL);
    PERFORM pg_sleep(1);
    IF i = 60 THEN RAISE EXCEPTION 'apply worker still running'; END IF;
  END LOOP;
END $$;
SELECT pg_terminate_backend(pid) FROM pg_stat_activity
 WHERE datname = 'tollrpt' AND usename IN ('rpt_analyst','rpt_board','rpt_loader') AND pid <> pg_backend_pid();
SET lock_timeout = '60s';
SET maintenance_work_mem = '8GB';

-- the views stay down until the end of this script
DROP VIEW IF EXISTS rpt.v_dispute_rate, rpt.v_leakage, rpt.v_trip_detail;

ALTER TABLE rpt.trip_flag ALTER COLUMN trip_id TYPE bigint;
ALTER TABLE billing.dispute_item ALTER COLUMN source_txn TYPE bigint, ALTER COLUMN source_line TYPE bigint;
ALTER TABLE billing.line_credit ALTER COLUMN invoice_line_id TYPE bigint;
ALTER TABLE toll.trip_adjustment ALTER COLUMN trip_id TYPE bigint;
ALTER TABLE interop.away_trip ALTER COLUMN home_ref TYPE bigint;

-- a domain cannot change its base type, so it is replaced by one of the same name
DO $$ BEGIN
  IF (SELECT typbasetype FROM pg_type WHERE oid = 'toll.trip_key'::regtype) = 'integer'::regtype THEN
    ALTER DOMAIN toll.trip_key RENAME TO trip_key_4byte;
    CREATE DOMAIN toll.trip_key AS bigint;
    ALTER DOMAIN toll.trip_key OWNER TO rpt_owner;
    ALTER TABLE enforcement.violation_case ALTER COLUMN lead_trip TYPE toll.trip_key USING lead_trip::bigint;
    DROP DOMAIN toll.trip_key_4byte;
  END IF;
END $$;

-- both columns in one statement so the table is rewritten once
ALTER TABLE billing.invoice_line ALTER COLUMN invoice_line_id TYPE bigint, ALTER COLUMN trip_id TYPE bigint;

BEGIN;
CREATE VIEW rpt.v_dispute_rate AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS disputed
   FROM (billing.dispute_item d
     JOIN toll.trip t ON ((t.trip_id = d.source_txn)))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);
CREATE VIEW rpt.v_leakage AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS trips,
    count(l.invoice_line_id) AS billed
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date))))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);
CREATE VIEW rpt.v_trip_detail AS
 SELECT t.trip_id,
    t.trip_date,
    p.name AS plaza,
    t.fare_cents,
    t.trip_status,
    f.flag
   FROM ((toll.trip t
     JOIN roadside.plaza p USING (plaza_id))
     LEFT JOIN rpt.trip_flag f USING (trip_id));
ALTER VIEW rpt.v_dispute_rate OWNER TO rpt_owner;
ALTER VIEW rpt.v_leakage OWNER TO rpt_owner;
ALTER VIEW rpt.v_trip_detail OWNER TO rpt_owner;
GRANT SELECT ON rpt.v_dispute_rate, rpt.v_leakage, rpt.v_trip_detail TO rpt_analyst;
GRANT SELECT ON rpt.v_leakage TO rpt_board;
COMMIT;

ANALYZE rpt.trip_flag; ANALYZE billing.dispute_item; ANALYZE billing.line_credit; ANALYZE toll.trip_adjustment;
ANALYZE interop.away_trip; ANALYZE enforcement.violation_case; ANALYZE billing.invoice_line;

DO $$
DECLARE a record; b record; v text;
BEGIN
  SELECT n, s, h INTO b FROM flags_before;
  SELECT count(*) AS n, sum(trip_id) AS s, sum(hashtextextended(flag_id || '/' || trip_id || '/' || flag || '/' || coalesce(flagged_by,''), 0)::numeric) AS h INTO a FROM rpt.trip_flag;
  IF a IS DISTINCT FROM b THEN RAISE EXCEPTION 'analyst flags changed: before % after %', b, a; END IF;
  SELECT string_agg(a1.attrelid::regclass || '.' || a1.attname, ', ') INTO v FROM pg_attribute a1 JOIN pg_class c ON c.oid = a1.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
   WHERE c.relkind IN ('r','p','v','m') AND NOT c.relispartition AND a1.attnum > 0 AND NOT a1.attisdropped
     AND n.nspname IN ('billing','enforcement','interop','rpt','toll') AND a1.atttypid = 'integer'::regtype
     AND a1.attname ~ '^(trip_id|lead_trip|home_ref|source_txn|source_line|invoice_line_id|high_trip)$';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'still 4-byte: %', v; END IF;
  RAISE NOTICE 'reporting database is fully widened, % analyst flags intact', a.n;
END $$;
\echo '== now run script 21'
```

## sql/21\_tollrpt\_feed\_resume\_w2.sql

[Open the file](output/sql/21_tollrpt_feed_resume_w2.sql) · SQL code, 1 KB

```
-- 21  tollrpt  Weekend 2. Restart the feed. Run straight after script 20, before window 2 opens.
-- CHG0051877.  Run as postgres on tollrpt-db1. Catch-up planned about 5 h; must be level before script 24 reaches audit.trip_change.
\set ON_ERROR_STOP on
ALTER SUBSCRIPTION sub_rpt ENABLE;
SELECT pg_sleep(5);
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_stat_subscription WHERE subname = 'sub_rpt' AND pid IS NOT NULL) THEN RAISE EXCEPTION 'apply worker is not running, look at the tollrpt log'; END IF;
END $$;
SELECT srsubstate AS state, count(*) AS tables FROM pg_subscription_rel GROUP BY 1;
SELECT now() AS at, received_lsn, latest_end_lsn, latest_end_time FROM pg_stat_subscription WHERE subname = 'sub_rpt';
```

## sql/22\_tollprod\_w2\_stop\_work.sql

[Open the file](output/sql/22_tollprod_w2_stop_work.sql) · SQL code, 2 KB

```
-- 22  tollprod  Window 2 (Sun 8 Nov, 01:00). Keep the applications out.
-- CHG0051877.  Run as postgres on tollprod-db1 after the service owners have stopped their services.
-- Sets each application login's connection limit to 0 (old values kept in chg_ctl.role_limit) and ends
-- whatever is still connected. rpt_repl is left alone. Script 26 puts the limits back.
\set ON_ERROR_STOP on
BEGIN;
INSERT INTO chg_ctl.role_limit
SELECT rolname, rolconnlimit FROM pg_roles
 WHERE rolname IN ('app_posting','app_billing','app_portal','app_interop','app_enforcement','ro_support')
ON CONFLICT (rolname) DO NOTHING;      -- a second run must not save the zeros
DO $$ DECLARE r record; BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'expected six application logins'; END IF;
  FOR r IN SELECT rolname FROM chg_ctl.role_limit LOOP EXECUTE format('ALTER ROLE %I CONNECTION LIMIT 0', r.rolname); END LOOP;
END $$;
COMMIT;

SELECT usename, count(*), min(xact_start) AS oldest_transaction FROM pg_stat_activity
 WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit) GROUP BY 1;
SELECT count(pg_terminate_backend(pid)) AS ended FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit);
SELECT pg_sleep(3);
DO $$ DECLARE n int; BEGIN
  PERFORM pg_stat_clear_snapshot();
  SELECT count(*) INTO n FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit);
  IF n > 0 THEN RAISE EXCEPTION '% application sessions still connected', n; END IF;
  SELECT count(*) INTO n FROM pg_prepared_xacts;
  IF n > 0 THEN RAISE EXCEPTION '% prepared transactions open', n; END IF;
  RAISE NOTICE 'applications are out';
END $$;
```

## sql/23\_tollprod\_w2\_line\_swap.sql

[Open the file](output/sql/23_tollprod_w2_line_swap.sql) · SQL code, 5 KB

```
-- 23  tollprod  Window 2. Exchange billing.invoice_line for its replacement.
-- CHG0051877.  Run as postgres on tollprod-db1 after script 22. Planned 1 min 46 s (rehearsed 1 min 25 s).
-- One transaction: if any line fails, nothing has changed. Backout after commit: script 93.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE o record; n record; since timestamptz := now() - interval '1 day';
BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are still connected, run script 22'; END IF;
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'run script 22 first'; END IF;
  IF NOT EXISTS (SELECT 1 FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line' AND finished_at IS NOT NULL) THEN RAISE EXCEPTION 'copy not finished'; END IF;
  IF NOT EXISTS (SELECT 1 FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line') OR EXISTS (SELECT 1 FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line' AND NOT ok) THEN RAISE EXCEPTION 'comparison missing or not clean, run script 19'; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_trigger WHERE tgrelid = 'billing.invoice_line'::regclass AND tgname = 'trg_zz_mirror' AND tgenabled = 'O') THEN RAISE EXCEPTION 'mirror trigger is not on'; END IF;
  SELECT count(*) c, sum(amount_cents) f, sum(hashint8extended(invoice_line_id::bigint, trip_id::bigint + ascii(line_status))::numeric) h INTO o FROM billing.invoice_line WHERE last_modified >= since;
  SELECT count(*) c, sum(amount_cents) f, sum(hashint8extended(invoice_line_id, trip_id + ascii(line_status))::numeric) h INTO n FROM chg_new.invoice_line WHERE last_modified >= since;
  IF o IS DISTINCT FROM n THEN RAISE EXCEPTION 'last day differs: old % new %', o, n; END IF;
  IF EXISTS (SELECT 1 FROM chg_ctl.line_deleted d JOIN chg_new.invoice_line l USING (invoice_line_id)) THEN RAISE EXCEPTION 'a deleted line is still in the copy'; END IF;
  RAISE NOTICE 'last day agrees: % lines', o.c;
END $$;

BEGIN;
SET LOCAL lock_timeout = '15s';
SET LOCAL client_min_messages = warning;
LOCK TABLE billing.invoice_line, chg_new.invoice_line, billing.line_credit IN ACCESS EXCLUSIVE MODE;

DROP VIEW billing.v_line_net, billing.v_statement_line, billing.v_unbilled_trip;
ALTER TABLE billing.line_credit DROP CONSTRAINT line_credit_line_fk;
ALTER TABLE billing.invoice_line DROP CONSTRAINT IF EXISTS invoice_line_trip_fk, DROP CONSTRAINT IF EXISTS invoice_line_invoice_fk;
DROP TRIGGER trg_zz_mirror ON billing.invoice_line;

ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNED BY NONE;
ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq AS bigint;

ALTER PUBLICATION pub_rpt DROP TABLE billing.invoice_line;
ALTER TABLE billing.invoice_line SET SCHEMA chg_old;
ALTER TABLE chg_new.invoice_line SET SCHEMA billing;
ALTER PUBLICATION pub_rpt ADD TABLE ONLY billing.invoice_line;
ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNED BY billing.invoice_line.invoice_line_id;

CREATE TRIGGER trg_line_total AFTER INSERT OR DELETE OR UPDATE OF amount_cents ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION billing.roll_invoice_total();
CREATE TRIGGER trg_line_touch BEFORE UPDATE ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION toll.touch_last_modified();

CREATE VIEW billing.v_statement_line AS
 SELECT l.invoice_id,
    l.invoice_line_id,
    toll.format_trip_no(l.trip_id) AS trip_no,
    p.name AS plaza,
    t.passage_ts,
    l.amount_cents
   FROM ((billing.invoice_line l
     JOIN toll.trip t ON (((t.trip_id = l.trip_id) AND (t.trip_date = l.trip_date))))
     JOIN roadside.plaza p ON ((p.plaza_id = t.plaza_id)));
CREATE VIEW billing.v_unbilled_trip AS
 SELECT t.trip_id,
    t.trip_date,
    t.account_id,
    t.plate_state,
    t.plate_no,
    t.fare_cents
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date) AND (l.line_status <> 'X'::bpchar))))
  WHERE ((l.invoice_line_id IS NULL) AND (t.trip_status = 'P'::bpchar));
ALTER VIEW billing.v_statement_line OWNER TO tollprod_owner;
ALTER VIEW billing.v_unbilled_trip OWNER TO tollprod_owner;
GRANT SELECT ON billing.v_statement_line, billing.v_unbilled_trip TO ro_support, app_billing;
GRANT SELECT ON billing.v_statement_line TO app_portal;
GRANT SELECT ON billing.v_unbilled_trip TO app_enforcement;

-- v_line_net comes back in script 24, after line_credit has been widened.
ALTER TABLE billing.line_credit ADD CONSTRAINT line_credit_line_fk FOREIGN KEY (invoice_line_id) REFERENCES billing.invoice_line(invoice_line_id) NOT VALID;

INSERT INTO chg_ctl.milestone(name) VALUES ('line swapped') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp(), lsn = pg_current_wal_lsn();
COMMIT;
SELECT schemaname, sequencename, data_type, last_value FROM pg_sequences WHERE sequencename = 'invoice_line_invoice_line_id_seq';
SELECT * FROM billing.v_statement_line LIMIT 3;
```

## sql/24\_tollprod\_w2\_small\_tables.sql

[Open the file](output/sql/24_tollprod_w2_small_tables.sql) · SQL code, 4 KB

```
-- 24  tollprod  Window 2. Widen the remaining tables in place (manual 7.2).
-- CHG0051877.  Run as postgres on tollprod-db1 after script 23. Planned 2 h 04 min in all.
-- Each table is its own transaction. Shortest first; audit.trip_change is last and writes 124 GB of WAL.
-- STOP RULE: audit.trip_change must start by 02:25 (it needs 1 h 16 min and the work has to end by 03:45), with the reporting backlog under 60 GB (checked below).
\set ON_ERROR_STOP on
\timing on
SET lock_timeout = '15s';
SET maintenance_work_mem = '8GB';
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are connected'; END IF;
  IF (SELECT format_type(atttypid, atttypmod) FROM pg_attribute WHERE attrelid = 'billing.invoice_line'::regclass AND attname = 'invoice_line_id') <> 'bigint' THEN RAISE EXCEPTION 'script 23 has not run'; END IF;
END $$;

\echo '== enforcement.violation_case, planned 6 min 23 s'
BEGIN;
DROP VIEW enforcement.v_case_lead;
-- a domain cannot change its base type, so it is replaced by one of the same name
ALTER DOMAIN toll.trip_key RENAME TO trip_key_4byte;
CREATE DOMAIN toll.trip_key AS bigint CONSTRAINT trip_key_positive CHECK ((VALUE > 0));
ALTER DOMAIN toll.trip_key OWNER TO tollprod_owner;
COMMENT ON DOMAIN toll.trip_key IS 'Trip number where the trip row itself may have been written off';
ALTER TABLE enforcement.violation_case ALTER COLUMN lead_trip TYPE toll.trip_key USING lead_trip::bigint;
DROP DOMAIN toll.trip_key_4byte;
CREATE VIEW enforcement.v_case_lead AS
 SELECT c.case_id,
    c.stage,
    c.balance_cents,
    t.trip_id,
    t.trip_date,
    t.plaza_id
   FROM (enforcement.violation_case c
     LEFT JOIN toll.trip t ON ((t.trip_id = c.lead_trip)));
ALTER VIEW enforcement.v_case_lead OWNER TO tollprod_owner;
GRANT SELECT ON enforcement.v_case_lead TO ro_support;
GRANT SELECT, INSERT, UPDATE ON enforcement.v_case_lead TO app_enforcement;
COMMIT;
ANALYZE enforcement.violation_case;

\echo '== billing.dispute_item, planned 7 min 34 s'
ALTER TABLE billing.dispute_item ALTER COLUMN source_txn TYPE bigint, ALTER COLUMN source_line TYPE bigint;
ANALYZE billing.dispute_item;

\echo '== billing.line_credit, planned 13 min 49 s'
BEGIN;
ALTER TABLE billing.line_credit DROP CONSTRAINT line_credit_line_fk;
ALTER TABLE billing.line_credit ALTER COLUMN invoice_line_id TYPE bigint;
ALTER TABLE billing.line_credit ADD CONSTRAINT line_credit_line_fk FOREIGN KEY (invoice_line_id) REFERENCES billing.invoice_line(invoice_line_id) NOT VALID;
CREATE OR REPLACE VIEW billing.v_line_net AS
 SELECT l.invoice_line_id,
    l.invoice_id,
    (l.amount_cents - COALESCE(sum(c.credit_cents), (0)::bigint)) AS net_cents
   FROM (billing.invoice_line l
     LEFT JOIN billing.line_credit c USING (invoice_line_id))
  GROUP BY l.invoice_line_id;
ALTER VIEW billing.v_line_net OWNER TO tollprod_owner;
GRANT SELECT ON billing.v_line_net TO app_billing, ro_support;
COMMIT;
ANALYZE billing.line_credit;

\echo '== billing.statement_batch, planned 19 min 52 s'
ALTER TABLE billing.statement_batch ALTER COLUMN trip_list TYPE bigint[];
ANALYZE billing.statement_batch;

\echo '== time and backlog check. After 02:25 the script stops itself; run script 94 instead of the rewrite'
SELECT clock_timestamp()::timestamp(0) AS now;
DO $$ DECLARE gb numeric; BEGIN
  IF (clock_timestamp() AT TIME ZONE 'America/Chicago')::time BETWEEN '02:25' AND '05:00' THEN RAISE EXCEPTION 'after 02:25, too late to start the rewrite: run script 94'; END IF;
  SELECT pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn) / 1e9 INTO gb FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
  IF gb IS NULL OR gb > 60 THEN RAISE EXCEPTION 'reporting backlog is % GB; with 124 GB more it would pass the 200 GB limit. Run script 94 instead.', round(gb); END IF;
END $$;
\echo '== audit.trip_change, planned 1 h 16 min 19 s'
ALTER TABLE audit.trip_change ALTER COLUMN trip_id TYPE bigint;
ANALYZE audit.trip_change;
```

## sql/25\_tollprod\_w2\_check.sql

[Open the file](output/sql/25_tollprod_w2_check.sql) · SQL code, 5 KB

```
-- 25  tollprod  Window 2 checks. Changes nothing: a trip numbered past the old ceiling is taken through posting,
-- billing, credit, statement, enforcement and interop, then rolled back.
-- CHG0051877.  Run as postgres on tollprod-db1. All checks must pass before script 26. If not, script 93.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE v text; n int; l roadside.lane; v_acct bigint; v_inv bigint; v_cycle int; v_line bigint; v_case int; v_batch int; v_net bigint; v_tag bigint; v_partner smallint;
BEGIN
  SELECT string_agg(a.attrelid::regclass || '.' || a.attname, ', ') INTO v
    FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace ns ON ns.oid = c.relnamespace
   WHERE c.relkind IN ('r','p','v') AND NOT c.relispartition AND c.relname <> 'trip_change_to_nov26' AND a.attnum > 0 AND NOT a.attisdropped
     AND ns.nspname IN ('account','audit','billing','enforcement','interop','roadside','toll')
     AND (a.atttypid IN ('integer'::regtype, 'integer[]'::regtype) OR (SELECT typbasetype FROM pg_type WHERE oid = a.atttypid) = 'integer'::regtype)
     AND a.attname ~ '^(trip_id|posted_trip_id|last_trip_id|trip_list|lead_trip|home_ref|home_trip_no|source_txn|source_line|invoice_line_id)$';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'still 4-byte: %', v; END IF;
  SELECT count(*) INTO n FROM pg_index WHERE indrelid = 'billing.invoice_line'::regclass AND indisvalid;
  IF n <> 4 THEN RAISE EXCEPTION '% valid indexes on billing.invoice_line, expected 4', n; END IF;
  SELECT count(*) INTO n FROM pg_trigger WHERE tgrelid = 'billing.invoice_line'::regclass AND NOT tgisinternal;
  IF n <> 2 THEN RAISE EXCEPTION '% triggers on billing.invoice_line, expected 2', n; END IF;
  IF EXISTS (SELECT 1 FROM pg_publication_tables WHERE schemaname IN ('chg_old','chg_new','chg_ctl')) THEN RAISE EXCEPTION 'a superseded table is still published'; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_publication_tables WHERE schemaname = 'billing' AND tablename = 'invoice_line') THEN RAISE EXCEPTION 'billing.invoice_line is not published'; END IF;

  SELECT * INTO l FROM roadside.lane ORDER BY lane_id LIMIT 1;
  SELECT i.invoice_id, i.account_id, i.cycle_id INTO v_inv, v_acct, v_cycle FROM billing.invoice i WHERE i.account_id IS NOT NULL AND i.cycle_id IS NOT NULL ORDER BY i.invoice_id DESC LIMIT 1;
  SELECT tag_id INTO v_tag FROM account.tag ORDER BY tag_id LIMIT 1;
  SELECT partner_id INTO v_partner FROM interop.outbound_watermark ORDER BY partner_id LIMIT 1;
  BEGIN
    INSERT INTO toll.trip(trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, fare_cents, payment_kind)
      VALUES (3000000000, current_date, l.plaza_id, l.lane_id, now(), v_acct, v_tag, 100, 'I');
    IF NOT EXISTS (SELECT 1 FROM billing.v_unbilled_trip WHERE trip_id = 3000000000) THEN RAISE EXCEPTION 'v_unbilled_trip'; END IF;
    v_line := billing.add_invoice_line(v_inv, 3000000000, current_date, 100);
    INSERT INTO billing.invoice_line(invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents) VALUES (3000000000, v_inv, 3000000000, current_date, 'F', 50);
    PERFORM billing.credit_line(3000000000, 20, 'TEST', 'CHG0051877');
    SELECT net_cents INTO v_net FROM billing.v_line_net WHERE invoice_line_id = 3000000000;
    IF v_net <> 30 THEN RAISE EXCEPTION 'v_line_net gave %', v_net; END IF;
    IF (SELECT trip_no FROM billing.v_statement_line WHERE invoice_line_id = v_line) <> 'BC3000000000' THEN RAISE EXCEPTION 'v_statement_line'; END IF;
    PERFORM toll.adjust_fare(3000000000, current_date, 90, 'TEST', 'CHG0051877');
    IF NOT EXISTS (SELECT 1 FROM audit.trip_change WHERE trip_id = 3000000000) THEN RAISE EXCEPTION 'audit'; END IF;
    v_batch := billing.render_batch(v_cycle, v_acct);
    IF NOT (3000000000 = ANY (SELECT unnest(trip_list) FROM billing.statement_batch WHERE batch_id = v_batch)) THEN RAISE EXCEPTION 'render_batch'; END IF;
    v_case := enforcement.open_case('TX', 'CHGTEST', ARRAY[3000000000], 90);
    IF (SELECT trip_id FROM enforcement.v_case_lead WHERE case_id = v_case) <> 3000000000 THEN RAISE EXCEPTION 'open_case'; END IF;
    UPDATE interop.outbound_watermark SET last_trip_id = 2999999999 WHERE partner_id = v_partner;
    PERFORM interop.build_outbound(v_partner, -1);
    IF (SELECT last_trip_id FROM interop.outbound_watermark WHERE partner_id = v_partner) <> 3000000000 THEN RAISE EXCEPTION 'build_outbound'; END IF;
    PERFORM interop.apply_acks(v_partner, ARRAY[ROW(3000000000, current_date, '00', 90)::interop.trip_ack]);
    IF (SELECT disposition FROM interop.away_trip WHERE home_ref = 3000000000) <> '00' THEN RAISE EXCEPTION 'apply_acks'; END IF;
    UPDATE roadside.trip_stage SET posted_trip_id = 3000000000 WHERE stage_id = (SELECT max(stage_id) FROM roadside.trip_stage);
    RAISE EXCEPTION USING errcode = 'ZZ999', message = 'undo the test rows';
  EXCEPTION WHEN sqlstate 'ZZ999' THEN RAISE NOTICE 'trip 3,000,000,000 went through every stage and was rolled back';
  END;
  RAISE NOTICE 'window 2 checks passed';
END $$;
```

## sql/26\_tollprod\_w2\_resume.sql

[Open the file](output/sql/26_tollprod_w2_resume.sql) · SQL code, 1 KB

```
-- 26  tollprod  Let the applications back in. End of window 2. Service owners then restart their services.
-- CHG0051877.  Run as postgres on tollprod-db1. After this, going back needs its own outage: see script 93.
\set ON_ERROR_STOP on
BEGIN;
DO $$ DECLARE r record; BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'saved limits missing'; END IF;
  FOR r IN SELECT * FROM chg_ctl.role_limit LOOP EXECUTE format('ALTER ROLE %I CONNECTION LIMIT %s', r.rolname, r.rolconnlimit); END LOOP;
END $$;
DELETE FROM chg_ctl.role_limit;
INSERT INTO ops.change_log(change_no, applied_at, applied_by, summary)
VALUES ('CHG0051877', now(), session_user, 'Trip and invoice line numbers widened to 8 bytes. Window 2 done: every column is widened.')
ON CONFLICT (change_no) DO UPDATE SET applied_at = EXCLUDED.applied_at, summary = EXCLUDED.summary;
COMMIT;
SELECT rolname, rolconnlimit FROM pg_roles WHERE rolname LIKE 'app\_%' OR rolname = 'ro_support' ORDER BY 1;
```

## sql/27\_tollprod\_w2\_validate\_keys.sql

[Open the file](output/sql/27_tollprod_w2_validate_keys.sql) · SQL code, 1 KB

```
-- 27  tollprod  Check the old credits against the foreign key re-added in window 2. Online, allow 15 minutes.
-- CHG0051877.  Run as postgres on tollprod-db1, Sun 8 Nov from 11:30.
\set ON_ERROR_STOP on
\timing on
ALTER TABLE billing.line_credit VALIDATE CONSTRAINT line_credit_line_fk;
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_constraint WHERE contype = 'f' AND conparentid = 0 AND NOT convalidated) THEN RAISE EXCEPTION 'a foreign key is still unvalidated'; END IF;
END $$;
INSERT INTO chg_ctl.milestone(name) VALUES ('change complete') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp(), lsn = pg_current_wal_lsn();
\echo '== GATE for script 28: must be t. Everything written before window 2 ended has reached reporting.'
SELECT confirmed_flush_lsn > (SELECT lsn FROM chg_ctl.milestone WHERE name = 'change complete') AS reporting_has_passed_the_change FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
```

## sql/28\_tollrpt\_feed\_to\_binary.sql

[Open the file](output/sql/28_tollrpt_feed_to_binary.sql) · SQL code, 1 KB

```
-- 28  tollrpt  Put the reporting feed back to binary, as it was. Only when the gate at the end of script 27 shows t:
-- WAL written before the swaps still describes 4-byte columns and would stop a binary feed.
-- CHG0051877.  Run as postgres on tollrpt-db1, Sun 8 Nov before 20:00. If it misbehaves, run script 02 again; text mode is harmless.
\set ON_ERROR_STOP on
ALTER SUBSCRIPTION sub_rpt SET (binary = true);
SELECT pg_sleep(15);
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_stat_subscription WHERE subname = 'sub_rpt' AND pid IS NOT NULL) THEN RAISE EXCEPTION 'apply worker is not running: run script 02 again and look at the tollrpt log'; END IF;
END $$;
SELECT s.subname, s.subbinary, st.pid, st.latest_end_time, e.apply_error_count FROM pg_subscription s JOIN pg_stat_subscription st ON st.subid = s.oid AND st.relid IS NULL LEFT JOIN pg_stat_subscription_stats e ON e.subid = s.oid;
```

## sql/29\_tollprod\_line\_release\_old.sql

[Open the file](output/sql/29_tollprod_line_release_old.sql) · SQL code, 2 KB

```
-- 29  tollprod  Release the superseded copy of billing.invoice_line (about 300 GB) and clear the change's working schemas.
-- CHG0051877.  Run as postgres on tollprod-db1, Tue 5 Jan 2027, the first day after the freeze. This cannot be undone.
-- By then the 14 days of manual 5.2 have passed, so no early-release record is needed.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE v_swapped timestamptz := (SELECT at FROM chg_ctl.milestone WHERE name = 'line swapped');
BEGIN
  IF v_swapped IS NULL THEN RAISE EXCEPTION 'no swap on record'; END IF;
  IF (SELECT format_type(atttypid, atttypmod) FROM pg_attribute WHERE attrelid = 'chg_old.invoice_line'::regclass AND attname = 'invoice_line_id') <> 'integer' THEN RAISE EXCEPTION 'chg_old.invoice_line is not the 4-byte copy'; END IF;
  IF now() < v_swapped + interval '14 days' AND (SELECT count(*) FROM chg_ctl.signoff WHERE tbl = 'billing.invoice_line') < 3 THEN RAISE EXCEPTION 'inside 14 days and not signed off'; END IF;
  IF EXISTS (SELECT 1 FROM pg_constraint WHERE contype = 'f' AND (conrelid = 'chg_old.invoice_line'::regclass OR confrelid = 'chg_old.invoice_line'::regclass)) THEN RAISE EXCEPTION 'the old copy still has foreign keys'; END IF;
  IF EXISTS (SELECT 1 FROM pg_class c WHERE c.relnamespace = 'chg_new'::regnamespace) THEN RAISE EXCEPTION 'chg_new is not empty'; END IF;
  IF to_regclass('chg_old.trip') IS NOT NULL THEN RAISE EXCEPTION 'old toll.trip is still here, run script 15'; END IF;
END $$;
SET lock_timeout = '2s';
DROP TABLE chg_old.invoice_line;
\copy (SELECT * FROM chg_ctl.milestone ORDER BY at) TO 'CHG0051877_milestones.csv' CSV HEADER
\copy (SELECT * FROM chg_ctl.compare ORDER BY tbl, part) TO 'CHG0051877_compare.csv' CSV HEADER
\copy (SELECT * FROM chg_ctl.signoff) TO 'CHG0051877_signoff.csv' CSV HEADER
DROP SCHEMA chg_old;
DROP SCHEMA chg_new;
DROP SCHEMA chg_ctl CASCADE;
\! df -BGB /pgdata 2>/dev/null || true
```

## sql/90\_backout\_trip\_before\_swap.sql

[Open the file](output/sql/90_backout_trip_before_swap.sql) · SQL code, 1 KB

```
-- 90  tollprod  BACKOUT, any time from script 03 up to script 09: give up the copy of toll.trip.
-- CHG0051877.  Online, seconds. toll.trip itself has not been touched, so nothing is lost.
-- The mirror is switched off, not dropped, and the copy is emptied, not dropped: dropping either would take an
-- ACCESS EXCLUSIVE lock on a table in use. Script 90b clears them away in the next window.
\set ON_ERROR_STOP on
UPDATE chg_ctl.control SET stop_requested = true;
CALL chg_ctl.with_short_lock('ALTER TABLE toll.trip DISABLE TRIGGER trg_zz_mirror');
DO $$ BEGIN IF to_regclass('chg_old.trip') IS NOT NULL THEN RAISE EXCEPTION 'the swap has been done, this is the wrong script (see 91)'; END IF; END $$;
DROP MATERIALIZED VIEW IF EXISTS chg_new.mv_plaza_month;
TRUNCATE chg_new.trip;
\! df -BGB /pgdata 2>/dev/null || true
```

## sql/90b\_backout\_trip\_clear\_away.sql

[Open the file](output/sql/90b_backout_trip_clear_away.sql) · SQL code, 1 KB

```
-- 90b  tollprod  BACKOUT, inside a window, after script 90 and with the applications out (script 08): remove the leftovers.
-- CHG0051877.  Afterwards the change can be started again from script 03.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL lock_timeout = '15s';
DO $$ BEGIN
  IF to_regclass('chg_old.trip') IS NOT NULL THEN RAISE EXCEPTION 'wrong script, the swap has been done'; END IF;
  IF EXISTS (SELECT 1 FROM chg_new.trip) THEN RAISE EXCEPTION 'run script 90 first'; END IF;
END $$;
DROP TRIGGER trg_zz_mirror ON toll.trip;
DROP TABLE chg_new.trip;
CREATE TEMP TABLE keep_limits AS SELECT * FROM chg_ctl.role_limit;
DROP SCHEMA chg_new;
DROP SCHEMA chg_old;
DO $$ DECLARE r record; BEGIN
  FOR r IN SELECT * FROM keep_limits LOOP EXECUTE format('ALTER ROLE %I CONNECTION LIMIT %s', r.rolname, r.rolconnlimit); END LOOP;
END $$;
DROP SCHEMA chg_ctl CASCADE;
COMMIT;
```

## sql/91\_backout\_trip\_swap.sql

[Open the file](output/sql/91_backout_trip_swap.sql) · SQL code, 9 KB

```
-- 91  tollprod  BACKOUT of script 09: put the original toll.trip back.
-- CHG0051877.  In window 1 before script 12: about 3 minutes. After the applications are back it still works, until script 15
-- releases the old copy, but needs its own outage (run 08 first, 12 after) agreed as an emergency change.
-- Trips written since the swap are first carried back to the original, so none are lost and every number is kept.
-- Functions, the counter and the tables widened by script 10 stay 8 bytes wide: they work with either table.
-- The copy stays in step through the mirror, so window 2 can try script 09 again.
\set ON_ERROR_STOP on
\timing on
BEGIN;
SET LOCAL lock_timeout = '15s';
SET LOCAL client_min_messages = warning;
DO $$ BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 OR EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are not out, run script 08'; END IF;
  IF to_regclass('chg_old.trip') IS NULL THEN RAISE EXCEPTION 'the old copy has been released, there is no way back'; END IF;
  IF EXISTS (SELECT 1 FROM toll.trip WHERE trip_date >= current_date - 60 AND trip_id > 2147483647) THEN RAISE EXCEPTION 'numbers have passed 2,147,483,647, they cannot go back into 4 bytes'; END IF;
END $$;
LOCK TABLE toll.trip, chg_old.trip, billing.invoice_line, toll.trip_adjustment IN ACCESS EXCLUSIVE MODE;

-- the original still has its own triggers; they must not audit or re-date the rows being carried back
SET LOCAL session_replication_role = replica;
-- carry back everything written since the swap; last_modified is set on every insert and update, and is indexed
INSERT INTO chg_old.trip AS o (trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
                               axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified)
SELECT trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
       axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified
  FROM toll.trip WHERE last_modified >= (SELECT at FROM chg_ctl.milestone WHERE name = 'trip swapped') - interval '1 minute'
ON CONFLICT (trip_id, trip_date) DO UPDATE
  SET plaza_id = EXCLUDED.plaza_id, lane_id = EXCLUDED.lane_id, passage_ts = EXCLUDED.passage_ts, account_id = EXCLUDED.account_id,
      tag_id = EXCLUDED.tag_id, plate_state = EXCLUDED.plate_state, plate_no = EXCLUDED.plate_no, axle_class = EXCLUDED.axle_class,
      fare_cents = EXCLUDED.fare_cents, payment_kind = EXCLUDED.payment_kind, trip_status = EXCLUDED.trip_status,
      review_note = EXCLUDED.review_note, created_at = EXCLUDED.created_at, last_modified = EXCLUDED.last_modified;
SET LOCAL session_replication_role = origin;

DROP VIEW account.v_recent_activity, billing.v_statement_line, billing.v_unbilled_trip,
          enforcement.v_case_lead, interop.v_outbound_trip, toll.v_trip_current;
DROP MATERIALIZED VIEW toll.mv_plaza_month;
ALTER TABLE billing.invoice_line DROP CONSTRAINT invoice_line_trip_fk;
ALTER TABLE toll.trip_adjustment DROP CONSTRAINT trip_adjustment_trip_fk;
DROP TRIGGER trg_trip_audit ON toll.trip;
DROP TRIGGER trg_trip_no_delete ON toll.trip;
DROP TRIGGER trg_trip_touch ON toll.trip;

ALTER SEQUENCE toll.trip_trip_id_seq OWNED BY NONE;
ALTER PUBLICATION pub_rpt DROP TABLE toll.trip;
DO $$
DECLARE r record;
BEGIN
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'toll.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE toll.%I SET SCHEMA chg_new', r.relname);
  END LOOP;
  ALTER TABLE toll.trip SET SCHEMA chg_new;
  ALTER STATISTICS toll.trip_plaza_lane_st SET SCHEMA chg_new;
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'chg_old.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE chg_old.%I SET SCHEMA toll', r.relname);
  END LOOP;
  ALTER TABLE chg_old.trip SET SCHEMA toll;
  ALTER STATISTICS chg_old.trip_plaza_lane_st SET SCHEMA toll;
END $$;
ALTER PUBLICATION pub_rpt ADD TABLE ONLY toll.trip;
ALTER SEQUENCE toll.trip_trip_id_seq OWNED BY toll.trip.trip_id;
CREATE TRIGGER trg_zz_mirror AFTER INSERT OR UPDATE ON toll.trip FOR EACH ROW EXECUTE FUNCTION chg_ctl.mirror_trip();

-- January 2027 exists only in the copy; the original needs it too (the 25 Oct job was held)
DO $$ BEGIN
  IF to_regclass('toll.trip_y2027m01') IS NULL THEN
    CREATE TABLE toll.trip_y2027m01 PARTITION OF toll.trip FOR VALUES FROM ('2027-01-01') TO ('2027-02-01') WITH (fillfactor = 90, autovacuum_vacuum_scale_factor = 0.02);
    ALTER TABLE toll.trip_y2027m01 OWNER TO tollprod_owner;
    GRANT SELECT ON toll.trip_y2027m01 TO ro_support;
  END IF;
END $$;

-- The original's own two keys, month by month and unchecked; every row passed them before. VALIDATE each one online afterwards.
DO $$
DECLARE r record;
BEGIN
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'toll.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE toll.%I ADD CONSTRAINT trip_account_fk FOREIGN KEY (account_id) REFERENCES account.account(account_id) NOT VALID', r.relname);
    EXECUTE format('ALTER TABLE toll.%I ADD CONSTRAINT trip_lane_fk FOREIGN KEY (lane_id) REFERENCES roadside.lane(lane_id) NOT VALID', r.relname);
  END LOOP;
END $$;

CREATE VIEW account.v_recent_activity AS
 SELECT t.account_id,
    t.passage_ts AS at,
    'TRIP'::text AS kind,
    toll.format_trip_no(t.trip_id) AS ref,
    (- t.fare_cents) AS amount_cents
   FROM toll.trip t
  WHERE (t.trip_date >= (CURRENT_DATE - 90))
UNION ALL
 SELECT p.account_id,
    p.received_at AS at,
    'PAYMENT'::text AS kind,
    (p.payment_id)::text AS ref,
    p.amount_cents
   FROM billing.payment p;
CREATE VIEW billing.v_statement_line AS
 SELECT l.invoice_id,
    l.invoice_line_id,
    toll.format_trip_no(l.trip_id) AS trip_no,
    p.name AS plaza,
    t.passage_ts,
    l.amount_cents
   FROM ((billing.invoice_line l
     JOIN toll.trip t ON (((t.trip_id = l.trip_id) AND (t.trip_date = l.trip_date))))
     JOIN roadside.plaza p ON ((p.plaza_id = t.plaza_id)));
CREATE VIEW billing.v_unbilled_trip AS
 SELECT t.trip_id,
    t.trip_date,
    t.account_id,
    t.plate_state,
    t.plate_no,
    t.fare_cents
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date) AND (l.line_status <> 'X'::bpchar))))
  WHERE ((l.invoice_line_id IS NULL) AND (t.trip_status = 'P'::bpchar));
CREATE VIEW enforcement.v_case_lead AS          -- the original forced lead_trip back to 4 bytes; that cast is gone
 SELECT c.case_id,
    c.stage,
    c.balance_cents,
    t.trip_id,
    t.trip_date,
    t.plaza_id
   FROM (enforcement.violation_case c
     LEFT JOIN toll.trip t ON ((t.trip_id = c.lead_trip)));
CREATE VIEW interop.v_outbound_trip AS
 SELECT t.trip_id AS home_trip_no,
    t.trip_date AS home_date,
    g.tag_serial,
    t.fare_cents AS amount_cents,
    t.last_modified
   FROM (toll.trip t
     JOIN account.tag g ON ((g.tag_id = t.tag_id)))
  WHERE ((t.payment_kind = 'I'::bpchar) AND (t.trip_status <> 'V'::bpchar));
CREATE VIEW toll.v_trip_current AS
 SELECT trip_id,
    trip_date,
    plaza_id,
    lane_id,
    passage_ts,
    account_id,
    plate_state,
    plate_no,
    fare_cents,
    trip_status
   FROM toll.trip
  WHERE (trip_date >= (CURRENT_DATE - 45));
ALTER VIEW account.v_recent_activity OWNER TO tollprod_owner;
ALTER VIEW billing.v_statement_line OWNER TO tollprod_owner;
ALTER VIEW billing.v_unbilled_trip OWNER TO tollprod_owner;
ALTER VIEW enforcement.v_case_lead OWNER TO tollprod_owner;
ALTER VIEW interop.v_outbound_trip OWNER TO tollprod_owner;
ALTER VIEW toll.v_trip_current OWNER TO tollprod_owner;
GRANT SELECT ON account.v_recent_activity, billing.v_statement_line, billing.v_unbilled_trip, enforcement.v_case_lead,

… (the rest is in the original file)
```

## sql/92\_backout\_line\_before\_swap.sql

[Open the file](output/sql/92_backout_line_before_swap.sql) · SQL code, 1 KB

```
-- 92  tollprod  BACKOUT, any time from script 16 up to script 23: give up the copy of billing.invoice_line.
-- CHG0051877.  Online, seconds. The original has not been touched. Same reasoning as script 90; the disabled trigger
-- and the empty copy are dropped in the next window.
\set ON_ERROR_STOP on
UPDATE chg_ctl.control SET stop_requested = true;
DO $$ BEGIN IF to_regclass('chg_old.invoice_line') IS NOT NULL THEN RAISE EXCEPTION 'the swap has been done, this is the wrong script (see 93)'; END IF; END $$;
CALL chg_ctl.with_short_lock('ALTER TABLE billing.invoice_line DISABLE TRIGGER trg_zz_mirror');
TRUNCATE chg_new.invoice_line;
\! df -BGB /pgdata 2>/dev/null || true
```

## sql/93\_backout\_line\_swap.sql

[Open the file](output/sql/93_backout_line_swap.sql) · SQL code, 5 KB

```
-- 93  tollprod  BACKOUT of script 23: put the original billing.invoice_line back.
-- CHG0051877.  In window 2 before script 26: about 3 minutes. After the applications are back it needs its own outage
-- (22 first, 26 after), an emergency change, and about 40 minutes to find lines deleted since the swap.
-- It stops being possible when trip numbers pass 2,147,483,647 (about 25 Nov). Tables widened by script 24 stay widened.
\set ON_ERROR_STOP on
\timing on
BEGIN;
SET LOCAL lock_timeout = '15s';
SET LOCAL client_min_messages = warning;
DO $$ BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 OR EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are not out, run script 22'; END IF;
  IF to_regclass('chg_old.invoice_line') IS NULL THEN RAISE EXCEPTION 'the old copy has been released, there is no way back'; END IF;
  IF (SELECT last_value FROM toll.trip_trip_id_seq) > 2147483647 OR (SELECT last_value FROM billing.invoice_line_invoice_line_id_seq) > 2147483647 THEN RAISE EXCEPTION 'numbers have passed 2,147,483,647, they cannot go back into 4 bytes'; END IF;
END $$;
LOCK TABLE billing.invoice_line, chg_old.invoice_line, billing.line_credit IN ACCESS EXCLUSIVE MODE;
DROP TRIGGER trg_line_total ON billing.invoice_line;
DROP TRIGGER trg_line_touch ON billing.invoice_line;
-- the original still has its own triggers; they must not add the carried-back lines to invoice totals a second time
SET LOCAL session_replication_role = replica;

INSERT INTO chg_old.invoice_line AS o (invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified)
SELECT invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified
  FROM billing.invoice_line WHERE last_modified >= (SELECT at FROM chg_ctl.milestone WHERE name = 'line swapped') - interval '1 minute'
ON CONFLICT (invoice_line_id) DO UPDATE
  SET invoice_id = EXCLUDED.invoice_id, trip_id = EXCLUDED.trip_id, trip_date = EXCLUDED.trip_date, line_kind = EXCLUDED.line_kind,
      amount_cents = EXCLUDED.amount_cents, fee_code = EXCLUDED.fee_code, line_status = EXCLUDED.line_status,
      created_at = EXCLUDED.created_at, last_modified = EXCLUDED.last_modified;
DELETE FROM chg_old.invoice_line o WHERE NOT EXISTS (SELECT 1 FROM billing.invoice_line n WHERE n.invoice_line_id = o.invoice_line_id);
SET LOCAL session_replication_role = origin;

DROP VIEW IF EXISTS billing.v_line_net;
DROP VIEW billing.v_statement_line, billing.v_unbilled_trip;
ALTER TABLE billing.line_credit DROP CONSTRAINT line_credit_line_fk;
ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNED BY NONE;
ALTER PUBLICATION pub_rpt DROP TABLE billing.invoice_line;
ALTER TABLE billing.invoice_line SET SCHEMA chg_new;
ALTER TABLE chg_old.invoice_line SET SCHEMA billing;
ALTER PUBLICATION pub_rpt ADD TABLE ONLY billing.invoice_line;
ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNED BY billing.invoice_line.invoice_line_id;
CREATE TRIGGER trg_zz_mirror AFTER INSERT OR UPDATE OR DELETE ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION chg_ctl.mirror_line();
ALTER TABLE billing.invoice_line ADD CONSTRAINT invoice_line_invoice_fk FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id) NOT VALID;
ALTER TABLE billing.invoice_line ADD CONSTRAINT invoice_line_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date) NOT VALID;
ALTER TABLE billing.line_credit ADD CONSTRAINT line_credit_line_fk FOREIGN KEY (invoice_line_id) REFERENCES billing.invoice_line(invoice_line_id) NOT VALID;
CREATE VIEW billing.v_line_net AS
 SELECT l.invoice_line_id,
    l.invoice_id,
    (l.amount_cents - COALESCE(sum(c.credit_cents), (0)::bigint)) AS net_cents
   FROM (billing.invoice_line l
     LEFT JOIN billing.line_credit c USING (invoice_line_id))
  GROUP BY l.invoice_line_id;
ALTER VIEW billing.v_line_net OWNER TO tollprod_owner;
GRANT SELECT ON billing.v_line_net TO app_billing, ro_support;
CREATE VIEW billing.v_statement_line AS
 SELECT l.invoice_id,
    l.invoice_line_id,
    toll.format_trip_no(l.trip_id) AS trip_no,
    p.name AS plaza,
    t.passage_ts,
    l.amount_cents
   FROM ((billing.invoice_line l
     JOIN toll.trip t ON (((t.trip_id = l.trip_id) AND (t.trip_date = l.trip_date))))
     JOIN roadside.plaza p ON ((p.plaza_id = t.plaza_id)));
CREATE VIEW billing.v_unbilled_trip AS
 SELECT t.trip_id,
    t.trip_date,
    t.account_id,
    t.plate_state,
    t.plate_no,
    t.fare_cents
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date) AND (l.line_status <> 'X'::bpchar))))
  WHERE ((l.invoice_line_id IS NULL) AND (t.trip_status = 'P'::bpchar));
ALTER VIEW billing.v_statement_line OWNER TO tollprod_owner;
ALTER VIEW billing.v_unbilled_trip OWNER TO tollprod_owner;
GRANT SELECT ON billing.v_statement_line, billing.v_unbilled_trip TO ro_support, app_billing;
GRANT SELECT ON billing.v_statement_line TO app_portal;
GRANT SELECT ON billing.v_unbilled_trip TO app_enforcement;
UPDATE chg_ctl.milestone SET name = 'line swap backed out ' || to_char(clock_timestamp(), 'YYYY-MM-DD HH24:MI:SS.MS') WHERE name = 'line swapped';
COMMIT;
\echo '== now script 26, then VALIDATE the three keys online'
```

## sql/94\_fallback\_audit\_set\_aside.sql

[Open the file](output/sql/94_fallback_audit_set_aside.sql) · SQL code, 2 KB

```
-- 94  tollprod  FALLBACK, window 2 only: if audit.trip_change cannot be rewritten in the time left, start a fresh one.
-- CHG0051877.  Seconds. History stays readable in audit.trip_change_to_nov26; new changes go to the new table.
-- The audit-trim job must be pointed at both tables until the old one is empty (about 11 April 2027).
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL lock_timeout = '15s';
DO $$ BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'only inside window 2'; END IF;
  IF (SELECT atttypid FROM pg_attribute WHERE attrelid = 'audit.trip_change'::regclass AND attname = 'trip_id') <> 'integer'::regtype THEN RAISE EXCEPTION 'audit.trip_change is already widened'; END IF;
END $$;
ALTER SEQUENCE audit.trip_change_change_id_seq OWNED BY NONE;
ALTER TABLE audit.trip_change RENAME TO trip_change_to_nov26;
ALTER INDEX audit.trip_change_pkey RENAME TO trip_change_to_nov26_pkey;
ALTER INDEX audit.trip_change_trip_idx RENAME TO trip_change_to_nov26_trip_idx;
CREATE TABLE audit.trip_change (
    change_id bigint DEFAULT nextval('audit.trip_change_change_id_seq'::regclass) NOT NULL,
    trip_id bigint NOT NULL,
    trip_date date NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    changed_by name DEFAULT CURRENT_USER NOT NULL,
    before_row jsonb,
    after_row jsonb,
    CONSTRAINT trip_change_pkey PRIMARY KEY (change_id)
);
CREATE INDEX trip_change_trip_idx ON audit.trip_change USING btree (trip_id);
ALTER TABLE audit.trip_change OWNER TO tollprod_owner;
GRANT SELECT ON audit.trip_change TO ro_support;
ALTER SEQUENCE audit.trip_change_change_id_seq OWNED BY audit.trip_change.change_id;
COMMIT;
\echo '== now script 25'
```
