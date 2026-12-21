# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Mart handover notes - Austin.docx

[Open the file](inputs/Mart%20handover%20notes%20-%20Austin.docx) · Word document, 39 KB

#### Mart handover notes

Austin Lawson, May 8, 2026. For Fatima. Everything I could think of about the mart schema in schg_dw that is not obvious from the table definitions. The load script (load_mart.sql) is the truth for how numbers are worked out.

##### What runs

- nightly_mart, 2:15 am. Dimensions first (load_dims.py), then sessions, faults, port days and utility bills (load_mart.sql). Deletes and reloads the last 35 days of sessions, faults and port days, because refunds and late CPMS corrections keep coming in for about a month.

- month_end_stmt. Run by hand on the 5th business day for the month just ended. Writes draft statements. Kimberly reviews and marks them issued, Elijah marks them paid.

- rebuild_2024. One-off full reload on 11/16/2024. Anything older than the reload window at that point carries its batch_id (1001).

- History starts 7/1/2023, when we moved to the current CPMS (charge point management system, the network software the chargers talk to). Sites were live before that but those sessions were never loaded.

##### Where each table comes from

| Table                                    | Source                                                                      | Load                                             |
|------------------------------------------|-----------------------------------------------------------------------------|--------------------------------------------------|
| dim_date                                 | Script, 2023 through 2027                                                   | Once. Needs extending before 2028                |
| dim_host, dim_host_agreement             | Kimberly's host register (Google Sheet)                                     | Nightly, overwrites                              |
| dim_site                                 | Host register                                                               | Nightly, versioned                               |
| dim_port                                 | CPMS, plus Yasmin's asset list for serial no., rated kW and FSE ID          | Nightly, overwrites                              |
| dim_driver                               | CPMS app accounts                                                           | Nightly, overwrites                              |
| dim_price_plan                           | CPMS tariffs                                                                | Nightly, versioned                               |
| dim_fault_code                           | Yasmin's list                                                               | By hand when she adds one                        |
| dim_utility_account, bridge_site_utility | Elijah's utility sheet                                                      | Nightly, overwrites                              |
| fact_session                             | CPMS sessions, Stripe for fees and refunds                                  | Nightly, 35-day reload                           |
| fact_fault_event                         | CPMS fault log                                                              | Nightly, 35-day reload, plus anything still open |
| fact_port_day                            | Built from sessions and faults                                              | Nightly, 35-day reload                           |
| fact_utility_bill                        | Elijah's bill entry sheet, typed from the PDF bills                         | Nightly, adds or corrects                        |
| fact_host_statement                      | Built from sessions, bills and agreements. Manual adjustments from Kimberly | Monthly                                          |
| etl_batch                                | The jobs themselves                                                         | Every run                                        |

##### Keys and versions

- The \_key columns are numbers we make up. They mean nothing outside the mart. The codes people use are host_no, site_cd, port_id, agreement_no, plan_cd, statement_no.

- dim_site keeps versions. A change of host, site name or access type closes the old row and starts a new one with a new site_key. Anything else (address, utility) is overwritten on every version. site_cd never changes. Current row: is_current = true and eff_to = 9999-12-31. eff_from and eff_to are both inclusive.

- dim_price_plan works the same way, one row per plan per price change.

- The facts carry the site_key that was right on the day: day the session started, day the fault opened, the port day itself. Statements use the version in force on the last day of the month, and the same goes for the agreement.

- All the other dimensions are overwritten, so they only show how things are now. They are rewritten in full every night, so updated_ts is just the last good run, not when something changed.

- driver_key 0 is the walk-up driver, for sessions with no app account.

- Site codes are three letters for the neighborhood plus a number. Port IDs are the site code plus a two-digit position, KTN01-03.

##### Joins the database does not enforce

- site_cd in dim_port, dim_host_agreement and bridge_site_utility, and home_site_cd in dim_driver. They point at the site as a whole, not at one version, so there is nothing unique in dim_site to reference. Join them to v_site_current, which has exactly one row per site.

- fact_port_day: date_key, port_key, site_key. I dropped the foreign keys in January 2025 to speed up the reload. The values are all good.

- batch_id in fact_session, fact_fault_event and fact_port_day points at etl_batch. Never had a foreign key.

bridge_site_utility is there because a site can have two meters and one meter can feed two sites (VNY01 and VNY02 since February 2025). alloc_pct is the part of that account's bill the site carries. It adds up to 1 per account. Multiply by it or you will count the bill twice. Sites where the charging runs off the host's own meter have no utility account and no row in the bridge.

##### Time

- start_ts and end_ts in fact_session have no time zone and are local Pacific time. Every other \_ts column is stored with its zone. All date keys are the Pacific date.

- A session belongs to the start date in fact_port_day and to the end date on host statements. Overnight sessions on the last of the month are why the two never quite agree.

- minutes_plugged in fact_port_day is the whole length of the sessions that started that day, so it can be more than 1,440.

- minutes_in_day is 1,440 except on clock-change days, 1,380 or 1,500.

- Port days start 2/1/2024. Faults go back to November 2023, when we switched the log on.

##### Percents

- rev_share_pct and alloc_pct are fractions, 0.2000 is 20%. uptime_pct is 0 to 100. I know.

- Do not average uptime_pct. Add up the minutes and work it out again.

##### Changed since the 2024 dictionary

| Was                                   | Now                                                 |
|---------------------------------------|-----------------------------------------------------|
| dim_charger (charger_key, charger_id) | dim_port (port_key, port_id)                        |
| dim_owner (owner_key, owner_no)       | dim_host (host_key, host_no)                        |
| dim_site.owner_key                    | dim_site.host_key                                   |
| fact_session.charger_key              | fact_session.port_key                               |
| fact_session.energy_kwh               | fact_session.kwh_delivered                          |
| fact_session.total_amt                | fact_session.gross_amt                              |
| fact_session.promo_cd                 | Gone. We stopped promo codes                        |
| dim_site, one row per site            | One row per version, filled in back to each go-live |

All of that went in with the November 2024 rebuild. The tables that are not in the 2024 dictionary at all were added in or after it.

##### Leftovers and odds and ends

- fact_session_bak_202411 is my copy from before the rebuild. Nothing reads it. Leave it off the diagram and mark it do not use. I left it out of the profile too.

- Holidays in dim_date are the SCE time-of-use holidays, not our office ones.

- Elijah files the quarterly LCFS report (state low carbon fuel credits) on kwh_delivered for ports with an lcfs_fse_id. Free and test sessions count for that.

- is_billable is false for free plans, test sessions and anything under 0.1 kWh. The money columns are 0 on those rows.

- Amounts are US dollars. refund_amt and processing_fee_amt are stored as positive numbers and subtracted.

##### Personal data

- dim_host.contact_name and contact_email.

- dim_driver.driver_ref is a hash, not a name, but it still follows one person around, so treat it as personal. Same for cpms_session_id in fact_session, since anyone with CPMS access can look up the driver from it. home_site_cd says where a resident lives.

## RE words on the host statement.eml

[Open the file](inputs/RE%20words%20on%20the%20host%20statement.eml) · email, 3 KB

```
From: Yasmin Gonzales <yasmin@sepulvedacharge.com>
To: Fatima Santos <fatima@sepulvedacharge.com>
Cc: Kimberly Maldonado <kimberly@sepulvedacharge.com>
Date: Wed, 13 May 2026 08:41:17 -0700
Subject: RE: words on the host statement

Morning. My part, for the field side:

Port: one plug. A charger with two cables is two ports. We count ports, never chargers.

Session: plug in to unplug. Plugged time is the whole thing, charging time is only while power is flowing. Idle is what's left after charging stops, less the grace minutes on the price plan.

Fault: one thing the charger reported, from when it opened to when it cleared. Not every fault takes the port down. A dead screen or card reader doesn't, people can still charge from the app.

Down: the port can't charge a car. Two faults at once only count once.

Excluded: down time that isn't ours to answer for. Vandalism, power off on the host's side or at the utility, and maintenance we planned. It still shows as down, we just don't hold it against uptime.

Uptime: share of the day's minutes the port was up, with excluded time counted as up. Our target is 97% over a month.

Suspended ports (S) are off but still bolted to the wall, so they stay in the uptime numbers. EGR01-04 is the only one right now.

FO ticket: only exists if one of us had to do something.

Yasmin

-----Original Message-----
From: Kimberly Maldonado
Sent: Tuesday, May 12, 2026 4:56 PM
To: Fatima Santos; Yasmin Gonzales
Subject: words on the host statement

Hi Fatima, here is how I explain the statement lines to hosts. Yasmin, can you do the uptime ones?

- Host: whoever we have the agreement with and pay. Usually the owner, sometimes the HOA or a garage operator, which is why we dropped "owner".
- Site: one address. A host with two buildings gets two statements.
- Gross revenue: what drivers paid for billable sessions that finished in the month, after refunds. Electricity, idle fees and session fees are all in it. Card fees have not come out yet.
- Electricity cost: our utility bills for the site, by the month the bill period ends in. Zero if the chargers run off the host's own meter.
- Electricity reimbursement: for those hosts, kWh delivered times the rate in their agreement. We pay it on top of the share.
- Share basis: the amount the percentage is applied to. Gross agreements use gross revenue. Net agreements take off card fees, electricity cost and any reimbursement, and never go below zero.
- Host share: basis times their percentage. The percentage on the statement is the one that applied when it was run, so old statements do not move if the agreement is renewed.
- Minimum top-up: if the share is under the monthly minimum in the agreement, we make up the difference.
- Adjustment: anything I add by hand, plus or minus. Mostly refunds that came through after the statement went out.
- Amount payable: share + top-up + reimbursement + adjustment.

Once a statement is issued I do not change it. If it is wrong I void it and issue a new one with -R1 on the end of the number, so leave the V ones out of any totals.

Kimberly
```

## code\_lists.csv

[Open the file](inputs/code_lists.csv) · CSV table, 3 KB

| list\_name | code | label | note |
|---|---|---|---|
| host\_type\_cd | MF | Multifamily, rental |   |
| host\_type\_cd | HO | Homeowners association |   |
| host\_type\_cd | RT | Retail |   |
| host\_type\_cd | OF | Office or medical office |   |
| host\_type\_cd | PK | Parking operator |   |
| statement\_delivery\_cd | E | Email |   |
| statement\_delivery\_cd | P | Post |   |
| utility\_cd | DWP | Los Angeles Department of Water and Power |   |
| utility\_cd | SCE | Southern California Edison |   |
| utility\_cd | BWP | Burbank Water and Power |   |
| utility\_cd | GWP | Glendale Water and Power |   |
| access\_type\_cd | R | Residents only |   |
| access\_type\_cd | G | Residents and their guests (gate code) |   |
| access\_type\_cd | P | Public, anyone can park and charge |   |
| level\_cd | L2 | Level 2, 208/240 V AC |   |
| level\_cd | DC | DC fast charging |   |
| connector\_cd | J1772 | J1772, standard Level 2 plug |   |
| connector\_cd | CCS | CCS1, DC fast |   |
| connector\_cd | CHAdeMO | CHAdeMO, DC fast, older Nissan/Mitsubishi | one left, NOH01, retired 9/30/2025 |
| connector\_cd | NACS | NACS / J3400 (Tesla style), L2 or DC |   |
| port\_status\_cd | A | Active |   |
| port\_status\_cd | S | Suspended, off for now but not removed | no new sessions, still gets port\_day rows |
| port\_status\_cd | R | Retired, removed | retired\_date is filled |
| driver\_type\_cd | R | Resident of a host building |   |
| driver\_type\_cd | G | Guest, has the app but is not a registered resident |   |
| driver\_type\_cd | W | Walk-up, no app account | driver\_key 0 only |
| driver\_type\_cd | T | Staff test account |   |
| share\_basis\_cd | G | Gross: host share is a % of gross revenue |   |
| share\_basis\_cd | N | Net: host share is a % of what is left after card fees and electricity |   |
| severity\_cd | 1 | Safety or hardware, send someone same day |   |
| severity\_cd | 2 | Port unusable, fix within 2 business days |   |
| severity\_cd | 3 | Minor or planned |   |
| payment\_method\_cd | AP | App wallet (card on file) |   |
| payment\_method\_cd | CC | Card at the reader |   |
| payment\_method\_cd | RF | RFID badge, billed to the building monthly | no card fee. GLN02 only so far |
| payment\_method\_cd | NA | No payment, free or test session |   |
| stop\_reason\_cd | LOCAL | Driver pressed stop or tapped card |   |
| stop\_reason\_cd | EVDISC | Driver unplugged |   |
| stop\_reason\_cd | REMOTE | Stopped from the app or by us |   |
| stop\_reason\_cd | PWRLOSS | Power lost |   |
| stop\_reason\_cd | EVFAULT | Car would not accept charge |   |
| stop\_reason\_cd | UNK | Unknown | old firmware, none after Feb 2024 |
| resolution\_cd | SR | Self recovered |   |
| resolution\_cd | RS | Remote reset |   |
| resolution\_cd | RR | Repaired on site |   |
| resolution\_cd | RP | Part or whole unit replaced |   |
| resolution\_cd | PM | Planned maintenance finished |   |
| resolution\_cd | HP | Host or utility restored power |   |
| statement\_status\_cd | D | Draft |   |
| statement\_status\_cd | I | Issued to host, not paid yet |   |
| statement\_status\_cd | P | Paid |   |
| statement\_status\_cd | V | Void, replaced by a reissue |   |
| batch\_status\_cd | R | Running | only seen mid-run |
| batch\_status\_cd | S | Succeeded |   |
| batch\_status\_cd | F | Failed | finished\_ts and rows\_loaded stay blank |
| utility\_season | H | High season, June to September |   |
| utility\_season | L | Low season, October to May |   |

## load\_mart.sql

[Open the file](inputs/load_mart.sql) · SQL code, 11 KB

```
-- load_mart.sql
-- fact loads for the mart schema. dims are loaded first by load_dims.py
-- A. Lawson   last change 2026-02-19
--
-- nightly_mart   : sections 1-4     psql -v batch_id=... -v from_date="'YYYY-MM-DD'"   (from_date = today - 35 days)
-- month_end_stmt : section 5        psql -v month="'YYYY-MM-01'"
--
-- db timezone is America/Los_Angeles, so ::date and "at time zone" below give Pacific dates

\if :{?month}
\else

------------------------------------------------------------------
-- 1. fact_session
------------------------------------------------------------------
DELETE FROM mart.fact_session WHERE start_date_key >= to_char(:from_date::date, 'YYYYMMDD')::int;

INSERT INTO mart.fact_session (
    cpms_session_id, port_key, site_key, driver_key, price_plan_key, start_date_key, end_date_key,
    start_ts, end_ts, plug_minutes, charge_minutes, idle_minutes, kwh_delivered,
    energy_amt, idle_amt, session_fee_amt, gross_amt, refund_amt, processing_fee_amt, net_amt,
    payment_method_cd, stop_reason_cd, is_billable, batch_id)
WITH s AS (
    SELECT c.*,
           c.start_utc AT TIME ZONE 'America/Los_Angeles' AS start_ts,
           c.end_utc   AT TIME ZONE 'America/Los_Angeles' AS end_ts,
           round(extract(epoch FROM c.end_utc - c.start_utc) / 60)::int AS plug_minutes
    FROM stg.cpms_session c
    WHERE c.start_utc >= :from_date::date
), p AS (
    SELECT s.*, pt.port_key, si.site_key, pp.price_plan_key, coalesce(d.driver_key, 0) AS driver_key,
           greatest(s.plug_minutes - s.charge_minutes - pp.idle_grace_min, 0) AS idle_minutes,
           pp.price_per_kwh, pp.idle_fee_per_min, pp.session_fee_amt AS plan_session_fee,
           (s.kwh >= 0.1 AND pp.plan_cd NOT IN ('FREE', 'TEST')) AS is_billable
    FROM s
    JOIN mart.dim_port pt       ON pt.port_id = s.port_id
    JOIN mart.dim_site si       ON si.site_cd = pt.site_cd AND s.start_ts::date BETWEEN si.eff_from AND si.eff_to
    JOIN mart.dim_price_plan pp ON pp.plan_cd = s.plan_cd  AND s.start_ts::date BETWEEN pp.eff_from AND pp.eff_to
    LEFT JOIN mart.dim_driver d ON d.driver_ref = s.driver_ref
), a AS (
    SELECT p.*,
           CASE WHEN is_billable THEN round(kwh * price_per_kwh, 2) ELSE 0 END             AS energy_amt,
           CASE WHEN is_billable THEN round(idle_minutes * idle_fee_per_min, 2) ELSE 0 END AS idle_amt,
           CASE WHEN is_billable THEN plan_session_fee ELSE 0 END                          AS session_fee_amt
    FROM p
), t AS (
    SELECT cpms_session_id,
           sum(amt) FILTER (WHERE txn_type = 'refund') AS refund_amt,     -- positive number
           sum(fee_amt)                                AS fee_amt         -- Stripe keeps its fee on refunds
    FROM stg.card_txn GROUP BY cpms_session_id
)
SELECT a.cpms_session_id, port_key, site_key, driver_key, price_plan_key,
       to_char(start_ts, 'YYYYMMDD')::int, to_char(end_ts, 'YYYYMMDD')::int,
       start_ts, end_ts, plug_minutes, charge_minutes, idle_minutes, kwh,
       energy_amt, idle_amt, session_fee_amt,
       energy_amt + idle_amt + session_fee_amt,
       coalesce(t.refund_amt, 0), coalesce(t.fee_amt, 0),
       energy_amt + idle_amt + session_fee_amt - coalesce(t.refund_amt, 0) - coalesce(t.fee_amt, 0),
       payment_method_cd, stop_reason_cd, is_billable, :batch_id
FROM a LEFT JOIN t ON t.cpms_session_id = a.cpms_session_id;

------------------------------------------------------------------
-- 2. fact_fault_event
------------------------------------------------------------------
DELETE FROM mart.fact_fault_event
WHERE opened_date_key >= to_char(:from_date::date, 'YYYYMMDD')::int OR cleared_ts IS NULL;

INSERT INTO mart.fact_fault_event (
    port_key, site_key, fault_key, opened_date_key, cleared_date_key, opened_ts, cleared_ts,
    minutes_open, ticket_no, resolution_cd, batch_id)
SELECT pt.port_key, si.site_key, fc.fault_key,
       to_char(f.opened_utc, 'YYYYMMDD')::int, to_char(f.cleared_utc, 'YYYYMMDD')::int,
       f.opened_utc, f.cleared_utc,
       round(extract(epoch FROM f.cleared_utc - f.opened_utc) / 60)::int,
       f.ticket_no, f.resolution_cd, :batch_id
FROM stg.cpms_fault f
JOIN mart.dim_port pt       ON pt.port_id = f.port_id
JOIN mart.dim_site si       ON si.site_cd = pt.site_cd AND f.opened_utc::date BETWEEN si.eff_from AND si.eff_to
JOIN mart.dim_fault_code fc ON fc.fault_cd = f.fault_cd
WHERE NOT EXISTS (SELECT 1 FROM mart.fact_fault_event x
                  WHERE x.port_key = pt.port_key AND x.fault_key = fc.fault_key AND x.opened_ts = f.opened_utc);

------------------------------------------------------------------
-- 3. fact_port_day      (uptime tracking starts 2024-02-01)
------------------------------------------------------------------
DELETE FROM mart.fact_port_day WHERE date_key >= to_char(:from_date::date, 'YYYYMMDD')::int;

INSERT INTO mart.fact_port_day (
    date_key, port_key, site_key, minutes_in_day, minutes_down, minutes_excluded, uptime_pct,
    session_cnt, minutes_plugged, kwh_delivered, batch_id)
WITH d AS (
    SELECT dd.date_key, pt.port_key, si.site_key,
           tstzrange(dd.cal_date::timestamptz, (dd.cal_date + 1)::timestamptz) AS day_rng,
           (extract(epoch FROM (dd.cal_date + 1)::timestamptz - dd.cal_date::timestamptz) / 60)::int AS minutes_in_day
    FROM mart.dim_date dd
    JOIN mart.dim_port pt ON dd.cal_date BETWEEN pt.commissioned_date AND coalesce(pt.retired_date, '9999-12-31')
    JOIN mart.dim_site si ON si.site_cd = pt.site_cd AND dd.cal_date BETWEEN si.eff_from AND si.eff_to
    WHERE dd.cal_date >= greatest(:from_date::date, '2024-02-01'::date) AND dd.cal_date < current_date
), f AS (   -- overlapping faults on a port are merged so a minute is only counted once
    SELECT d.date_key, d.port_key,
           range_agg(tstzrange(fe.opened_ts, fe.cleared_ts) * d.day_rng) AS down_rng,
           range_agg(tstzrange(fe.opened_ts, fe.cleared_ts) * d.day_rng) FILTER (WHERE fc.is_excludable) AS excl_rng
    FROM d
    JOIN mart.fact_fault_event fe ON fe.port_key = d.port_key AND tstzrange(fe.opened_ts, fe.cleared_ts) && d.day_rng
    JOIN mart.dim_fault_code fc   ON fc.fault_key = fe.fault_key AND fc.counts_as_down
    GROUP BY d.date_key, d.port_key
), m AS (
    SELECT date_key, port_key,
           (SELECT round(sum(extract(epoch FROM upper(r) - lower(r))) / 60)::int FROM unnest(down_rng) r) AS minutes_down,
           (SELECT round(sum(extract(epoch FROM upper(r) - lower(r))) / 60)::int FROM unnest(excl_rng) r) AS minutes_excluded
    FROM f
), s AS (
    SELECT start_date_key, port_key, count(*) AS session_cnt, sum(plug_minutes) AS minutes_plugged, sum(kwh_delivered) AS kwh_delivered
    FROM mart.fact_session GROUP BY start_date_key, port_key
)
SELECT d.date_key, d.port_key, d.site_key, d.minutes_in_day,
       coalesce(m.minutes_down, 0), coalesce(m.minutes_excluded, 0),
       round(100.0 * (d.minutes_in_day - (coalesce(m.minutes_down, 0) - coalesce(m.minutes_excluded, 0))) / d.minutes_in_day, 2),
       coalesce(s.session_cnt, 0), coalesce(s.minutes_plugged, 0), coalesce(s.kwh_delivered, 0), :batch_id
FROM d
LEFT JOIN m ON m.date_key = d.date_key AND m.port_key = d.port_key
LEFT JOIN s ON s.start_date_key = d.date_key AND s.port_key = d.port_key;

------------------------------------------------------------------
-- 4. fact_utility_bill   (Elijah's bill entry sheet, accounts we hold only)
------------------------------------------------------------------
INSERT INTO mart.fact_utility_bill (
    utility_acct_key, period_start_date_key, period_end_date_key, bill_date_key, billed_kwh, peak_kw,
    energy_charge_amt, demand_charge_amt, other_charge_amt, total_amt, bill_doc_ref, entered_ts)
SELECT ua.utility_acct_key,
       to_char(b.period_start, 'YYYYMMDD')::int, to_char(b.period_end, 'YYYYMMDD')::int, to_char(b.bill_date, 'YYYYMMDD')::int,
       b.billed_kwh, b.peak_kw, b.energy_charge, b.demand_charge, b.other_charge,
       b.energy_charge + b.demand_charge + b.other_charge,
       b.bill_doc_ref, b.entered_ts
FROM stg.bill_entry b JOIN mart.dim_utility_account ua ON ua.meter_no = b.meter_no
ON CONFLICT (utility_acct_key, period_end_date_key) DO UPDATE
SET billed_kwh = excluded.billed_kwh, peak_kw = excluded.peak_kw, energy_charge_amt = excluded.energy_charge_amt,
    demand_charge_amt = excluded.demand_charge_amt, other_charge_amt = excluded.other_charge_amt, total_amt = excluded.total_amt;

\endif
\if :{?month}

------------------------------------------------------------------
-- 5. fact_host_statement   (drafts for one calendar month)
------------------------------------------------------------------
INSERT INTO mart.fact_host_statement (
    statement_no, month_date_key, host_key, site_key, agreement_key, session_cnt, kwh_delivered,
    gross_revenue_amt, processing_fee_amt, energy_cost_amt, elec_reimb_amt, share_basis_amt, rev_share_pct,
    share_amt, min_topup_amt, adjustment_amt, adjustment_note, payable_amt, statement_status_cd)
WITH mo AS (
    SELECT :month::date AS m_start, (:month::date + interval '1 month' - interval '1 day')::date AS m_end
), s AS (   -- month is decided by the day the session ENDED
    SELECT si.site_cd, count(*) AS session_cnt, sum(fs.kwh_delivered) AS kwh,
           sum(fs.gross_amt - fs.refund_amt) AS gross_rev, sum(fs.processing_fee_amt) AS proc_fee
    FROM mart.fact_session fs
    JOIN mart.dim_site si ON si.site_key = fs.site_key
    JOIN mart.dim_date dd ON dd.date_key = fs.end_date_key
    JOIN mo ON dd.month_start = mo.m_start
    WHERE fs.is_billable
    GROUP BY si.site_cd
), e AS (   -- bills whose service period ends in the month
    SELECT b.site_cd, round(sum(ub.total_amt * b.alloc_pct), 2) AS energy_cost
    FROM mart.fact_utility_bill ub
    JOIN mart.bridge_site_utility b ON b.utility_acct_key = ub.utility_acct_key
    JOIN mart.dim_date dd ON dd.date_key = ub.period_end_date_key
    JOIN mo ON dd.month_start = mo.m_start
    GROUP BY b.site_cd
), x AS (
    SELECT mo.m_start, si.site_cd, si.site_key, ag.host_key, ag.agreement_key, ag.share_basis_cd, ag.rev_share_pct, ag.min_monthly_amt,
           coalesce(s.session_cnt, 0) AS session_cnt, coalesce(s.kwh, 0) AS kwh,
           coalesce(s.gross_rev, 0) AS gross_rev, coalesce(s.proc_fee, 0) AS proc_fee, coalesce(e.energy_cost, 0) AS energy_cost,
           round(coalesce(s.kwh, 0) * ag.elec_reimb_rate, 2) AS elec_reimb,
           coalesce(j.adj_amt, 0) AS adj_amt, j.adj_note
    FROM mo
    JOIN mart.dim_host_agreement ag ON ag.start_date <= mo.m_end AND coalesce(ag.end_date, '9999-12-31') >= mo.m_end
    JOIN mart.dim_site si ON si.site_cd = ag.site_cd AND mo.m_end BETWEEN si.eff_from AND si.eff_to
    LEFT JOIN s ON s.site_cd = ag.site_cd
    LEFT JOIN e ON e.site_cd = ag.site_cd
    LEFT JOIN stg.statement_adj j ON j.site_cd = ag.site_cd AND j.month_start = mo.m_start
), y AS (
    SELECT x.*, CASE share_basis_cd WHEN 'G' THEN gross_rev
                                    WHEN 'N' THEN greatest(gross_rev - proc_fee - energy_cost - elec_reimb, 0) END AS basis
    FROM x
), z AS (
    SELECT y.*, round(basis * rev_share_pct, 2) AS share_amt FROM y
)
SELECT 'ST-' || to_char(m_start, 'YYYYMM') || '-' || site_cd, to_char(m_start, 'YYYYMMDD')::int, host_key, site_key, agreement_key,
       session_cnt, kwh, gross_rev, proc_fee, energy_cost, elec_reimb, basis, rev_share_pct,
       share_amt, greatest(min_monthly_amt - share_amt, 0), adj_amt, adj_note,
       share_amt + greatest(min_monthly_amt - share_amt, 0) + elec_reimb + adj_amt, 'D'
FROM z;

\endif
```

## mart\_column\_profile\_20260512.csv

[Open the file](inputs/mart_column_profile_20260512.csv) · CSV table, 17 KB

| table\_name | column\_name | row\_count | null\_count | distinct\_count | min\_value | max\_value | top\_values |
|---|---|---|---|---|---|---|---|
| bridge\_site\_utility | site\_cd | 30 | 0 | 27 | BUR01 | WLA02 | HWD01 \| NOH01 \| VNY02 |
| bridge\_site\_utility | utility\_acct\_key | 30 | 0 | 29 | 1 | 29 | 6 \| 1 \| 10 |
| bridge\_site\_utility | alloc\_pct | 30 | 0 | 3 | 0.4000 | 1.0000 | 1.0000 (28) \| 0.4000 (1) \| 0.6000 (1) |
| bridge\_site\_utility | updated\_ts | 30 | 0 | 1 | 2026-05-12 02:16:09-07 | 2026-05-12 02:16:09-07 | 2026-05-12 02:16:09-07 (30) |
| dim\_date | date\_key | 1826 | 0 | 1826 | 20230101 | 20271231 | 20230101 \| 20230102 \| 20230103 |
| dim\_date | cal\_date | 1826 | 0 | 1826 | 2023-01-01 | 2027-12-31 | 2023-01-01 \| 2023-01-02 \| 2023-01-03 |
| dim\_date | day\_of\_week | 1826 | 0 | 7 | 1 | 7 | 1 (261) \| 2 (261) \| 3 (261) \| 4 (261) \| 5 (261) \| 7 (261) \| 6 (260) |
| dim\_date | day\_name | 1826 | 0 | 7 | Friday | Wednesday | Friday (261) \| Monday (261) \| Sunday (261) \| Thursday (261) \| Tuesday (261) \| Wednesday (261) \| Saturday (260) |
| dim\_date | is\_weekend | 1826 | 0 | 2 |   |   | false (1305) \| true (521) |
| dim\_date | is\_holiday | 1826 | 0 | 2 |   |   | false (1786) \| true (40) |
| dim\_date | month\_start | 1826 | 0 | 60 | 2023-01-01 | 2027-12-01 | 2023-01-01 \| 2023-03-01 \| 2023-05-01 |
| dim\_date | month\_name | 1826 | 0 | 12 | April | September | August (155) \| December (155) \| January (155) \| July (155) \| March (155) \| May (155) \| October (155) \| April (150) \| June (150) \| November (150) \| September (150) \| February (141) |
| dim\_date | cal\_quarter | 1826 | 0 | 20 | 2023Q1 | 2027Q4 | 2023Q3 \| 2023Q4 \| 2024Q3 |
| dim\_date | cal\_year | 1826 | 0 | 5 | 2023 | 2027 | 2024 (366) \| 2023 (365) \| 2025 (365) \| 2026 (365) \| 2027 (365) |
| dim\_date | utility\_season | 1826 | 0 | 2 | H | L | L (1216) \| H (610) |
| dim\_driver | driver\_key | 5994 | 0 | 5994 | 0 | 5993 | 0 \| 1 \| 10 |
| dim\_driver | driver\_ref | 5994 | 1 | 5993 | (masked) | (masked) | (masked) |
| dim\_driver | driver\_type\_cd | 5994 | 0 | 4 | G | W | G (5200) \| R (790) \| T (3) \| W (1) |
| dim\_driver | home\_site\_cd | 5994 | 5204 | 26 | BUR02 | WLA02 | MDR01 \| NOH03 \| WLA02 |
| dim\_driver | home\_zip3 | 5994 | 1062 | 14 | 900 | 926 | 900 \| 914 \| 904 |
| dim\_driver | signup\_date | 5994 | 1 | 1304 | 2022-08-20 | 2026-05-06 | 2026-03-15 \| 2026-04-15 \| 2025-07-28 |
| dim\_driver | is\_marketing\_ok | 5994 | 0 | 2 |   |   | false (4156) \| true (1838) |
| dim\_driver | updated\_ts | 5994 | 0 | 1 | 2026-05-12 02:16:05-07 | 2026-05-12 02:16:05-07 | 2026-05-12 02:16:05-07 (5994) |
| dim\_fault\_code | fault\_key | 13 | 0 | 13 | 1 | 13 | 1 \| 10 \| 11 |
| dim\_fault\_code | fault\_cd | 13 | 0 | 13 | CBLDMG | VANDAL | CBLDMG \| COMMISO \| CONNLOCK |
| dim\_fault\_code | fault\_desc | 13 | 0 | 13 | Cabinet over temperature, output reduced | Vandalism or cable theft | Cabinet over temperature, output reduced \| Cable or connector damaged \| Card reader not responding, app still works |
| dim\_fault\_code | severity\_cd | 13 | 0 | 3 | 1 | 3 | 1 (5) \| 3 (5) \| 2 (3) |
| dim\_fault\_code | counts\_as\_down | 13 | 0 | 2 |   |   | true (9) \| false (4) |
| dim\_fault\_code | is\_excludable | 13 | 0 | 2 |   |   | false (10) \| true (3) |
| dim\_host | host\_key | 27 | 0 | 27 | 1 | 27 | 1 \| 10 \| 11 |
| dim\_host | host\_no | 27 | 0 | 27 | H-0103 | H-0181 | H-0103 \| H-0106 \| H-0109 |
| dim\_host | legal\_name | 27 | 0 | 27 | 1027 Euclid Homeowners Association | Yosemite Drive Investors LLC | 1027 Euclid Homeowners Association \| Arizona Avenue Homeowners Assn \| Barrington Wilcox Equities LLC |
| dim\_host | dba\_name | 27 | 21 | 6 | Eastside Lofts | WCR Apartments | Eastside Lofts (1) \| Eucalyptus Gardens (1) \| Palisade Crest (1) \| Tri-Park (1) \| Valley Garden Apts (1) \| WCR Apartments (1) |
| dim\_host | host\_type\_cd | 27 | 0 | 5 | HO | RT | MF (14) \| OF (5) \| HO (4) \| RT (3) \| PK (1) |
| dim\_host | contact\_name | 27 | 1 | 26 | (masked) | (masked) | (masked) |
| dim\_host | contact\_email | 27 | 1 | 26 | (masked) | (masked) | (masked) |
| dim\_host | statement\_delivery\_cd | 27 | 0 | 2 | E | P | E (23) \| P (4) |
| dim\_host | onboard\_date | 27 | 0 | 27 | 2022-07-05 | 2025-12-06 | 2022-07-05 \| 2022-10-03 \| 2022-12-11 |
| dim\_host | is\_active | 27 | 0 | 2 |   |   | true (25) \| false (2) |
| dim\_host | updated\_ts | 27 | 0 | 1 | 2026-05-12 02:16:04-07 | 2026-05-12 02:16:04-07 | 2026-05-12 02:16:04-07 (27) |
| dim\_host\_agreement | agreement\_key | 45 | 0 | 45 | 1 | 45 | 1 \| 10 \| 11 |
| dim\_host\_agreement | agreement\_no | 45 | 0 | 45 | AG-0101 | AG-0145 | AG-0101 \| AG-0102 \| AG-0103 |
| dim\_host\_agreement | host\_key | 45 | 0 | 27 | 1 | 27 | 1 \| 3 \| 2 |
| dim\_host\_agreement | site\_cd | 45 | 0 | 38 | BUR01 | WLA02 | CUL01 \| ECH01 \| GLN01 |
| dim\_host\_agreement | share\_basis\_cd | 45 | 0 | 2 | G | N | G (24) \| N (21) |
| dim\_host\_agreement | rev\_share\_pct | 45 | 0 | 10 | 0.0500 | 0.3000 | 0.1000 (10) \| 0.2000 (9) \| 0.0500 (6) \| 0.0800 (6) \| 0.2500 (5) \| 0.2200 (3) \| 0.2700 (2) \| 0.3000 (2) \| 0.0700 (1) \| 0.1200 (1) |
| dim\_host\_agreement | min\_monthly\_amt | 45 | 0 | 4 | 0.00 | 100.00 | 0.00 (19) \| 75.00 (13) \| 50.00 (9) \| 100.00 (4) |
| dim\_host\_agreement | elec\_reimb\_rate | 45 | 0 | 4 | 0.0000 | 0.2600 | 0.0000 (34) \| 0.2200 (4) \| 0.2600 (4) \| 0.2400 (3) |
| dim\_host\_agreement | start\_date | 45 | 0 | 45 | 2022-08-15 | 2026-05-01 | 2022-08-15 \| 2022-10-03 \| 2022-11-14 |
| dim\_host\_agreement | end\_date | 45 | 38 | 7 | 2024-08-31 | 2026-04-30 | 2024-08-31 (1) \| 2025-07-31 (1) \| 2025-09-30 (1) \| 2025-10-31 (1) \| 2025-12-31 (1) \| 2026-01-31 (1) \| 2026-04-30 (1) |
| dim\_host\_agreement | prior\_agreement\_key | 45 | 38 | 7 | 1 | 17 | 1 (1) \| 11 (1) \| 17 (1) \| 3 (1) \| 4 (1) \| 5 (1) \| 8 (1) |
| dim\_host\_agreement | signed\_doc\_ref | 45 | 0 | 45 | HSA\_BUR01\_20230525.pdf | HSA\_WLA02\_20241201.pdf | HSA\_BUR01\_20230525.pdf \| HSA\_BUR02\_20240624.pdf \| HSA\_CUL01\_20230326.pdf |
| dim\_host\_agreement | updated\_ts | 45 | 0 | 1 | 2026-05-12 02:16:08-07 | 2026-05-12 02:16:08-07 | 2026-05-12 02:16:08-07 (45) |
| dim\_port | port\_key | 224 | 0 | 224 | 1 | 224 | 1 \| 10 \| 100 |
| dim\_port | port\_id | 224 | 0 | 224 | BUR01-01 | WLA02-08 | BUR01-01 \| BUR01-02 \| BUR01-03 |
| dim\_port | site\_cd | 224 | 0 | 38 | BUR01 | WLA02 | HWD01 \| KTN03 \| CUL01 |
| dim\_port | make\_model | 224 | 0 | 5 | Autel MaxiCharger AC Pro | Wallbox Pulsar Pro | Enel X JuiceBox Pro 48 (76) \| Wallbox Pulsar Pro (56) \| Autel MaxiCharger AC Pro (50) \| ChargePoint CPF50 (32) \| Autel MaxiCharger DC Compact (10) |
| dim\_port | serial\_no | 224 | 0 | 224 | AM23102972 | WP25985655 | AM23102972 \| AM23302479 \| AM23333886 |
| dim\_port | level\_cd | 224 | 0 | 2 | DC | L2 | L2 (214) \| DC (10) |

… (129 more rows in the original file)

## mart\_data\_dictionary\_2024.xlsx

[Open the file](inputs/mart_data_dictionary_2024.xlsx) · Excel workbook, 77 KB

**Sheet: Tables**

| Table | Type | One row is | What it is for | Comes from | Loaded | Primary key | Rows (as of 9/6/2024) |
|---|---|---|---|---|---|---|---|
| dim\_charger | Dimension | One charger port | Look up make, power and status of a port | CPMS + asset list | Nightly, overwritten | charger\_key | 138 |
| dim\_date | Dimension | One calendar day | Group anything by month, quarter, weekday | Script | Once | date\_key | 1826 |
| dim\_driver | Dimension | One app account | Split residents from guests | CPMS | Nightly, overwritten | driver\_key | 2569 |
| dim\_owner | Dimension | One building owner | Who we pay | Host register | Nightly, overwritten | owner\_key | 18 |
| dim\_site | Dimension | One site | Where the chargers are | Host register | Nightly, overwritten | site\_key | 23 |
| fact\_session | Fact | One charging session | Usage and revenue | CPMS + Stripe | Nightly | session\_key | 24152 |

**Sheet: Columns**

| Table | # | Column | Type | Can be blank? | Key | Definition | Example or allowed values | How it is worked out | Personal data? | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| dim\_charger | 1 | charger\_key | integer | No | PK | Internal ID for the port | 12 |   | No |   |
| dim\_charger | 2 | charger\_id | varchar(8) | No | Unique | Port ID painted on the unit | KTN01-03 |   | No | Site code + position |
| dim\_charger | 3 | site\_cd | varchar(5) | No |   | Site the port is at | KTN01 |   | No |   |
| dim\_charger | 4 | make\_model | varchar(60) | No |   | Manufacturer and model | ChargePoint CPF50 |   | No |   |
| dim\_charger | 5 | serial\_no | varchar(24) | No |   | Manufacturer serial number |   |   | No |   |
| dim\_charger | 6 | level\_cd | char(2) | No |   | Charging level | L2, DC |   | No | See Codes |
| dim\_charger | 7 | connector\_cd | varchar(8) | No |   | Plug type | J1772, CCS, CHAdeMO, NACS |   | No | See Codes |
| dim\_charger | 8 | rated\_kw | numeric(5,1) | No |   | Maximum power the port can deliver, in kW | 11.5 |   | No | Nameplate, cars usually take less |
| dim\_charger | 9 | commissioned\_date | date | No |   | First day in service | 2023-05-08 |   | No |   |
| dim\_charger | 10 | retired\_date | date | Yes |   | Last day in service, blank if still in use |   |   | No |   |
| dim\_charger | 11 | port\_status\_cd | char(1) | No |   | Current status | A, S, R |   | No | See Codes |
| dim\_charger | 12 | updated\_ts | timestamptz | No |   | Last load |   |   | No |   |
| dim\_date | 1 | date\_key | integer | No | PK | Date as a number, yyyymmdd | 20240906 |   | No |   |
| dim\_date | 2 | cal\_date | date | No | Unique | Calendar date | 2024-09-06 |   | No |   |
| dim\_date | 3 | day\_of\_week | smallint | No |   | Day number, Monday = 1 | 5 |   | No |   |
| dim\_date | 4 | day\_name | varchar(9) | No |   | Day name | Friday |   | No |   |
| dim\_date | 5 | is\_weekend | boolean | No |   | Saturday or Sunday | true, false |   | No |   |
| dim\_date | 6 | is\_holiday | boolean | No |   | Utility holiday | true, false |   | No |   |
| dim\_date | 7 | month\_start | date | No |   | First day of the month, use for monthly totals | 2024-09-01 |   | No |   |
| dim\_date | 8 | month\_name | varchar(9) | No |   | Month name | September |   | No |   |
| dim\_date | 9 | cal\_quarter | char(6) | No |   | Calendar quarter | 2024Q3 |   | No |   |
| dim\_date | 10 | cal\_year | smallint | No |   | Calendar year | 2024 |   | No |   |
| dim\_date | 11 | utility\_season | char(1) | No |   | Season for electricity rates | H, L |   | No | See Codes |
| dim\_driver | 1 | driver\_key | integer | No | PK | Internal ID for the driver |   |   | No | 0 = no app account |
| dim\_driver | 2 | driver\_ref | char(16) | Yes |   | Hashed app user ID |   |   | Yes | No names or emails in the mart |
| dim\_driver | 3 | driver\_type\_cd | char(1) | No |   | Kind of driver | R, G, W, T |   | No | See Codes |
| dim\_driver | 4 | home\_site\_cd | varchar(5) | Yes |   | Building the resident lives in | KTN01 |   | Yes | Residents only |
| dim\_driver | 5 | home\_zip3 | char(3) | Yes |   | First 3 digits of home ZIP | 900 |   | No |   |
| dim\_driver | 6 | signup\_date | date | Yes |   | Date the app account was opened |   |   | No |   |
| dim\_driver | 7 | is\_marketing\_ok | boolean | No |   | Driver said yes to marketing email | true, false |   | No |   |
| dim\_driver | 8 | updated\_ts | timestamptz | No |   | Last load |   |   | No |   |
| dim\_owner | 1 | owner\_key | integer | No | PK | Internal ID for the owner |   |   | No |   |
| dim\_owner | 2 | owner\_no | varchar(8) | No | Unique | Owner number from the register | H-0103 |   | No |   |
| dim\_owner | 3 | legal\_name | varchar(120) | No |   | Legal name on the agreement |   |   | No |   |
| dim\_owner | 4 | dba\_name | varchar(120) | Yes |   | Trading name if different |   |   | No |   |
| dim\_owner | 5 | host\_type\_cd | char(2) | No |   | Kind of property | MF, HO, RT, OF, PK |   | No | See Codes |
| dim\_owner | 6 | contact\_name | varchar(80) | Yes |   | Person we deal with |   |   | Yes |   |
| dim\_owner | 7 | contact\_email | varchar(120) | Yes |   | Where statements go |   |   | Yes |   |
| dim\_owner | 8 | statement\_delivery\_cd | char(1) | No |   | How they get the statement | E, P |   | No | See Codes |
| dim\_owner | 9 | onboard\_date | date | No |   | Date added to the register |   |   | No |   |
| dim\_owner | 10 | is\_active | boolean | No |   | Has at least one live site | true, false |   | No |   |
| dim\_owner | 11 | updated\_ts | timestamptz | No |   | Last load |   |   | No |   |
| dim\_site | 1 | site\_key | integer | No | PK | Internal ID for the site |   |   | No |   |
| dim\_site | 2 | site\_cd | varchar(5) | No | Unique | Site code | KTN01 |   | No | 3 letters for the neighborhood + number |
| dim\_site | 3 | site\_name | varchar(80) | No |   | Name we use for the building | Kenmore Court |   | No |   |
| dim\_site | 4 | owner\_key | integer | No | FK to dim\_owner | Owner |   |   | No |   |
| dim\_site | 5 | street\_addr | varchar(120) | No |   | Street address |   |   | No |   |
| dim\_site | 6 | city | varchar(40) | No |   | City as in the mailing address | Van Nuys |   | No | LA neighborhoods appear as their own city |
| dim\_site | 7 | zip | char(5) | No |   | ZIP code | 90020 |   | No |   |
| dim\_site | 8 | utility\_cd | varchar(4) | No |   | Electric utility that serves the address | DWP, SCE, BWP, GWP |   | No | See Codes |
| dim\_site | 9 | access\_type\_cd | char(1) | No |   | Who can use the chargers | R, G, P |   | No | See Codes |
| dim\_site | 10 | go\_live\_date | date | No |   | First day the site was open to drivers | 2022-08-15 |   | No |   |
| dim\_site | 11 | updated\_ts | timestamptz | No |   | Last load |   |   | No |   |
| fact\_session | 1 | session\_key | bigint | No | PK | Internal ID for the session |   |   | No |   |
| fact\_session | 2 | cpms\_session\_id | varchar(20) | No | Unique | Session number in the CPMS | CS-004148311 |   | Yes |   |
| fact\_session | 3 | charger\_key | integer | No | FK to dim\_charger | Port used |   |   | No |   |
| fact\_session | 4 | site\_key | integer | No | FK to dim\_site | Site |   |   | No |   |
| fact\_session | 5 | driver\_key | integer | No | FK to dim\_driver | Driver |   |   | No |   |
| fact\_session | 6 | start\_date\_key | integer | No | FK to dim\_date | Date the driver plugged in | 20240906 |   | No |   |

… (7 more rows in the original file)

**Sheet: Joins**

| From table | From column | To table | To column | How many | Enforced by the database? | Notes |
|---|---|---|---|---|---|---|
| dim\_site | owner\_key | dim\_owner | owner\_key | Many sites to one owner | Yes |   |
| dim\_charger | site\_cd | dim\_site | site\_cd | Many ports to one site | No |   |
| dim\_driver | home\_site\_cd | dim\_site | site\_cd | Many drivers to one site, can be blank | No | Residents only |
| fact\_session | charger\_key | dim\_charger | charger\_key | Many sessions to one port | Yes |   |
| fact\_session | site\_key | dim\_site | site\_key | Many sessions to one site | Yes |   |
| fact\_session | driver\_key | dim\_driver | driver\_key | Many sessions to one driver | Yes |   |
| fact\_session | start\_date\_key | dim\_date | date\_key | Many sessions to one day | Yes |   |

**Sheet: Codes**

| Column | Code | Meaning | Notes |
|---|---|---|---|
| host\_type\_cd | MF | Multifamily, rental |   |
| host\_type\_cd | HO | Homeowners association |   |
| host\_type\_cd | RT | Retail |   |
| host\_type\_cd | OF | Office or medical office |   |
| host\_type\_cd | PK | Parking operator |   |
| statement\_delivery\_cd | E | Email |   |
| statement\_delivery\_cd | P | Post |   |
| utility\_cd | DWP | Los Angeles Department of Water and Power |   |
| utility\_cd | SCE | Southern California Edison |   |
| utility\_cd | BWP | Burbank Water and Power |   |
| utility\_cd | GWP | Glendale Water and Power |   |
| access\_type\_cd | R | Residents only |   |
| access\_type\_cd | G | Residents and their guests (gate code) |   |
| access\_type\_cd | P | Public, anyone can park and charge |   |
| level\_cd | L2 | Level 2, 208/240 V AC |   |
| level\_cd | DC | DC fast charging |   |
| connector\_cd | J1772 | J1772, standard Level 2 plug |   |
| connector\_cd | CCS | CCS1, DC fast |   |
| connector\_cd | CHAdeMO | CHAdeMO, DC fast, older Nissan/Mitsubishi |   |
| connector\_cd | NACS | NACS / J3400 (Tesla style), L2 or DC |   |
| port\_status\_cd | A | Active |   |
| port\_status\_cd | S | Suspended, off for now but not removed |   |
| port\_status\_cd | R | Retired, removed |   |
| driver\_type\_cd | R | Resident of a host building |   |
| driver\_type\_cd | G | Guest, has the app but is not a registered resident |   |
| driver\_type\_cd | W | Walk-up, no app account |   |
| driver\_type\_cd | T | Staff test account |   |
| payment\_method\_cd | AP | App wallet (card on file) |   |
| payment\_method\_cd | CC | Card at the reader |   |
| payment\_method\_cd | NA | No payment, free or test session |   |
| utility\_season | H | High season, June to September |   |
| utility\_season | L | Low season, October to May |   |

## mart\_schema\_20260512.sql

[Open the file](inputs/mart_schema_20260512.sql) · SQL code, 26 KB

```
--
-- PostgreSQL database dump
--


-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: mart; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA mart;


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: bridge_site_utility; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.bridge_site_utility (
    site_cd character varying(5) NOT NULL,
    utility_acct_key integer NOT NULL,
    alloc_pct numeric(5,4) NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: dim_date; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_date (
    date_key integer NOT NULL,
    cal_date date NOT NULL,
    day_of_week smallint NOT NULL,
    day_name character varying(9) NOT NULL,
    is_weekend boolean NOT NULL,
    is_holiday boolean NOT NULL,
    month_start date NOT NULL,
    month_name character varying(9) NOT NULL,
    cal_quarter character(6) NOT NULL,
    cal_year smallint NOT NULL,
    utility_season character(1) NOT NULL
);


--
-- Name: COLUMN dim_date.day_of_week; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_date.day_of_week IS 'ISO, 1 = Monday';


--
-- Name: COLUMN dim_date.utility_season; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_date.utility_season IS 'H = June-Sept, L = Oct-May. Same months for DWP and SCE';


--
-- Name: dim_driver; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_driver (
    driver_key integer NOT NULL,
    driver_ref character(16),
    driver_type_cd character(1) NOT NULL,
    home_site_cd character varying(5),
    home_zip3 character(3),
    signup_date date,
    is_marketing_ok boolean DEFAULT false NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN dim_driver.driver_ref; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_driver.driver_ref IS 'SHA-256 of app user id, first 16 chars';


--
-- Name: COLUMN dim_driver.home_site_cd; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_driver.home_site_cd IS 'Building the resident registered from. Residents only';


--
-- Name: dim_fault_code; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_fault_code (
    fault_key integer NOT NULL,
    fault_cd character varying(12) NOT NULL,
    fault_desc character varying(120) NOT NULL,
    severity_cd character(1) NOT NULL,
    counts_as_down boolean NOT NULL,
    is_excludable boolean NOT NULL
);


--
-- Name: dim_host; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_host (
    host_key integer NOT NULL,
    host_no character varying(8) NOT NULL,
    legal_name character varying(120) NOT NULL,
    dba_name character varying(120),
    host_type_cd character(2) NOT NULL,
    contact_name character varying(80),
    contact_email character varying(120),
    statement_delivery_cd character(1) NOT NULL,
    onboard_date date NOT NULL,
    is_active boolean NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: dim_host_agreement; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_host_agreement (
    agreement_key integer NOT NULL,
    agreement_no character varying(8) NOT NULL,
    host_key integer NOT NULL,
    site_cd character varying(5) NOT NULL,
    share_basis_cd character(1) NOT NULL,
    rev_share_pct numeric(5,4) NOT NULL,
    min_monthly_amt numeric(8,2) DEFAULT 0 NOT NULL,
    elec_reimb_rate numeric(6,4) DEFAULT 0 NOT NULL,
    start_date date NOT NULL,
    end_date date,
    prior_agreement_key integer,
    signed_doc_ref character varying(40) NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN dim_host_agreement.elec_reimb_rate; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_host_agreement.elec_reimb_rate IS '$/kWh paid back to host where charging runs off the house meter. 0 = we hold the utility account';


--
-- Name: COLUMN dim_host_agreement.prior_agreement_key; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_host_agreement.prior_agreement_key IS 'Agreement this one replaced at the same site';


--
-- Name: dim_port; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_port (
    port_key integer NOT NULL,
    port_id character varying(8) NOT NULL,
    site_cd character varying(5) NOT NULL,
    make_model character varying(60) NOT NULL,
    serial_no character varying(24) NOT NULL,
    level_cd character(2) NOT NULL,
    connector_cd character varying(8) NOT NULL,
    rated_kw numeric(5,1) NOT NULL,
    lcfs_fse_id character varying(12),
    commissioned_date date NOT NULL,
    retired_date date,
    port_status_cd character(1) NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN dim_port.rated_kw; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_port.rated_kw IS 'Nameplate max output';


--
-- Name: COLUMN dim_port.lcfs_fse_id; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_port.lcfs_fse_id IS 'ID from CARB when the port is registered for LCFS credits. Blank = not registered';


--
-- Name: dim_price_plan; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_price_plan (
    price_plan_key integer NOT NULL,
    plan_cd character varying(8) NOT NULL,
    plan_name character varying(60) NOT NULL,
    price_per_kwh numeric(6,4) NOT NULL,
    session_fee_amt numeric(6,2) NOT NULL,
    idle_fee_per_min numeric(6,4) NOT NULL,
    idle_grace_min smallint NOT NULL,
    eff_from date NOT NULL,
    eff_to date DEFAULT '9999-12-31'::date NOT NULL,
    is_current boolean NOT NULL
);


--
-- Name: dim_site; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_site (
    site_key integer NOT NULL,
    site_cd character varying(5) NOT NULL,
    site_name character varying(80) NOT NULL,
    host_key integer NOT NULL,
    street_addr character varying(120) NOT NULL,
    city character varying(40) NOT NULL,
    zip character(5) NOT NULL,
    utility_cd character varying(4) NOT NULL,
    access_type_cd character(1) NOT NULL,
    go_live_date date NOT NULL,
    eff_from date NOT NULL,
    eff_to date DEFAULT '9999-12-31'::date NOT NULL,
    is_current boolean NOT NULL,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: TABLE dim_site; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON TABLE mart.dim_site IS 'Versioned. New row when host, site name or access type changes.';


--
-- Name: dim_utility_account; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.dim_utility_account (
    utility_acct_key integer NOT NULL,
    acct_last4 character(4) NOT NULL,
    utility_cd character varying(4) NOT NULL,
    rate_sched character varying(20) NOT NULL,
    meter_no character varying(16) NOT NULL,
    opened_date date NOT NULL,
    closed_date date,
    updated_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN dim_utility_account.rate_sched; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.dim_utility_account.rate_sched IS 'As printed on the bill';


--
-- Name: etl_batch; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.etl_batch (
    batch_id integer NOT NULL,
    job_name character varying(30) NOT NULL,
    started_ts timestamp with time zone NOT NULL,
    finished_ts timestamp with time zone,
    batch_status_cd character(1) NOT NULL,
    rows_loaded integer,
    message character varying(200)
);


--
-- Name: COLUMN etl_batch.rows_loaded; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.etl_batch.rows_loaded IS 'Inserts + updates, all tables in the job';


--
-- Name: fact_fault_event; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_fault_event (
    fault_event_key integer NOT NULL,
    port_key integer NOT NULL,
    site_key integer NOT NULL,
    fault_key integer NOT NULL,
    opened_date_key integer NOT NULL,
    cleared_date_key integer,
    opened_ts timestamp with time zone NOT NULL,
    cleared_ts timestamp with time zone,
    minutes_open integer,
    ticket_no character varying(10),
    resolution_cd character(2),
    batch_id integer NOT NULL
);


--
-- Name: COLUMN fact_fault_event.ticket_no; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.fact_fault_event.ticket_no IS 'Field ops ticket, if one was opened';


--
-- Name: fact_fault_event_fault_event_key_seq; Type: SEQUENCE; Schema: mart; Owner: -
--

ALTER TABLE mart.fact_fault_event ALTER COLUMN fault_event_key ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mart.fact_fault_event_fault_event_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: fact_host_statement; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_host_statement (
    statement_key integer NOT NULL,
    statement_no character varying(20) NOT NULL,
    month_date_key integer NOT NULL,
    host_key integer NOT NULL,
    site_key integer NOT NULL,
    agreement_key integer NOT NULL,
    session_cnt integer NOT NULL,
    kwh_delivered numeric(10,3) NOT NULL,
    gross_revenue_amt numeric(10,2) NOT NULL,
    processing_fee_amt numeric(10,2) NOT NULL,
    energy_cost_amt numeric(10,2) NOT NULL,
    elec_reimb_amt numeric(10,2) NOT NULL,
    share_basis_amt numeric(10,2) NOT NULL,
    rev_share_pct numeric(5,4) NOT NULL,
    share_amt numeric(10,2) NOT NULL,
    min_topup_amt numeric(10,2) NOT NULL,
    adjustment_amt numeric(10,2) DEFAULT 0 NOT NULL,
    adjustment_note character varying(200),
    payable_amt numeric(10,2) NOT NULL,
    statement_status_cd character(1) DEFAULT 'D'::bpchar NOT NULL,
    issued_date date,
    paid_date date
);


--
-- Name: COLUMN fact_host_statement.adjustment_amt; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.fact_host_statement.adjustment_amt IS 'Manual, +/-. Reason in adjustment_note';


--
-- Name: fact_host_statement_statement_key_seq; Type: SEQUENCE; Schema: mart; Owner: -
--

ALTER TABLE mart.fact_host_statement ALTER COLUMN statement_key ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mart.fact_host_statement_statement_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: fact_port_day; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_port_day (
    date_key integer NOT NULL,
    port_key integer NOT NULL,
    site_key integer NOT NULL,
    minutes_in_day smallint NOT NULL,
    minutes_down smallint NOT NULL,
    minutes_excluded smallint NOT NULL,
    uptime_pct numeric(5,2) NOT NULL,
    session_cnt smallint NOT NULL,
    minutes_plugged integer NOT NULL,
    kwh_delivered numeric(9,3) NOT NULL,
    batch_id integer NOT NULL
);


--
-- Name: fact_session; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_session (
    session_key bigint NOT NULL,
    cpms_session_id character varying(20) NOT NULL,
    port_key integer NOT NULL,
    site_key integer NOT NULL,
    driver_key integer DEFAULT 0 NOT NULL,
    price_plan_key integer NOT NULL,
    start_date_key integer NOT NULL,
    end_date_key integer NOT NULL,
    start_ts timestamp without time zone NOT NULL,
    end_ts timestamp without time zone NOT NULL,
    plug_minutes integer NOT NULL,
    charge_minutes integer NOT NULL,
    idle_minutes integer NOT NULL,
    kwh_delivered numeric(8,3) NOT NULL,
    energy_amt numeric(8,2) NOT NULL,
    idle_amt numeric(8,2) NOT NULL,
    session_fee_amt numeric(8,2) NOT NULL,
    gross_amt numeric(8,2) NOT NULL,
    refund_amt numeric(8,2) DEFAULT 0 NOT NULL,
    processing_fee_amt numeric(8,2) DEFAULT 0 NOT NULL,
    net_amt numeric(8,2) NOT NULL,
    payment_method_cd character(2) NOT NULL,
    stop_reason_cd character varying(8) NOT NULL,
    is_billable boolean NOT NULL,
    batch_id integer NOT NULL
);


--
-- Name: TABLE fact_session; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON TABLE mart.fact_session IS 'One row per charging session. Restated nightly for last 35 days.';


--
-- Name: fact_session_bak_202411; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_session_bak_202411 (
    session_key bigint,
    cpms_session_id character varying(20),
    charger_key integer,
    site_key integer,
    driver_key integer,
    start_date_key integer,
    start_ts timestamp without time zone,
    end_ts timestamp without time zone,
    plug_minutes integer,
    energy_kwh numeric(8,3),
    total_amt numeric(8,2),
    promo_cd character varying(12),
    payment_method_cd character(2)
);


--
-- Name: TABLE fact_session_bak_202411; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON TABLE mart.fact_session_bak_202411 IS 'copy before Nov 2024 rebuild - AL';


--
-- Name: fact_session_session_key_seq; Type: SEQUENCE; Schema: mart; Owner: -
--

ALTER TABLE mart.fact_session ALTER COLUMN session_key ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mart.fact_session_session_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: fact_utility_bill; Type: TABLE; Schema: mart; Owner: -
--

CREATE TABLE mart.fact_utility_bill (
    bill_key integer NOT NULL,
    utility_acct_key integer NOT NULL,
    period_start_date_key integer NOT NULL,
    period_end_date_key integer NOT NULL,
    bill_date_key integer NOT NULL,
    billed_kwh numeric(10,1) NOT NULL,
    peak_kw numeric(7,2),
    energy_charge_amt numeric(10,2) NOT NULL,
    demand_charge_amt numeric(10,2) NOT NULL,
    other_charge_amt numeric(10,2) NOT NULL,
    total_amt numeric(10,2) NOT NULL,
    bill_doc_ref character varying(40) NOT NULL,
    entered_ts timestamp with time zone NOT NULL
);


--
-- Name: COLUMN fact_utility_bill.peak_kw; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.fact_utility_bill.peak_kw IS 'Billed demand. Null when the bill does not show one';


--
-- Name: COLUMN fact_utility_bill.other_charge_amt; Type: COMMENT; Schema: mart; Owner: -
--

COMMENT ON COLUMN mart.fact_utility_bill.other_charge_amt IS 'Fixed charges, taxes, surcharges, credits (net)';


--
-- Name: fact_utility_bill_bill_key_seq; Type: SEQUENCE; Schema: mart; Owner: -
--

ALTER TABLE mart.fact_utility_bill ALTER COLUMN bill_key ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME mart.fact_utility_bill_bill_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: v_site_current; Type: VIEW; Schema: mart; Owner: -
--

CREATE VIEW mart.v_site_current AS
 SELECT site_key,
    site_cd,
    site_name,
    host_key,
    street_addr,
    city,
    zip,
    utility_cd,
    access_type_cd,
    go_live_date,
    eff_from,
    eff_to,
    is_current,
    updated_ts
   FROM mart.dim_site
  WHERE is_current;


--
-- Name: bridge_site_utility bridge_site_utility_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.bridge_site_utility
    ADD CONSTRAINT bridge_site_utility_pkey PRIMARY KEY (site_cd, utility_acct_key);


--
-- Name: dim_date dim_date_cal_date_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_date
    ADD CONSTRAINT dim_date_cal_date_key UNIQUE (cal_date);


--
-- Name: dim_date dim_date_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_date
    ADD CONSTRAINT dim_date_pkey PRIMARY KEY (date_key);


--
-- Name: dim_driver dim_driver_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_driver
    ADD CONSTRAINT dim_driver_pkey PRIMARY KEY (driver_key);


--
-- Name: dim_fault_code dim_fault_code_fault_cd_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_fault_code
    ADD CONSTRAINT dim_fault_code_fault_cd_key UNIQUE (fault_cd);


--
-- Name: dim_fault_code dim_fault_code_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_fault_code
    ADD CONSTRAINT dim_fault_code_pkey PRIMARY KEY (fault_key);


--
-- Name: dim_host_agreement dim_host_agreement_agreement_no_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host_agreement
    ADD CONSTRAINT dim_host_agreement_agreement_no_key UNIQUE (agreement_no);


--
-- Name: dim_host_agreement dim_host_agreement_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host_agreement
    ADD CONSTRAINT dim_host_agreement_pkey PRIMARY KEY (agreement_key);


--
-- Name: dim_host dim_host_host_no_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host
    ADD CONSTRAINT dim_host_host_no_key UNIQUE (host_no);


--
-- Name: dim_host dim_host_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host
    ADD CONSTRAINT dim_host_pkey PRIMARY KEY (host_key);


--
-- Name: dim_port dim_port_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_port
    ADD CONSTRAINT dim_port_pkey PRIMARY KEY (port_key);


--
-- Name: dim_port dim_port_port_id_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_port
    ADD CONSTRAINT dim_port_port_id_key UNIQUE (port_id);


--
-- Name: dim_price_plan dim_price_plan_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_price_plan
    ADD CONSTRAINT dim_price_plan_pkey PRIMARY KEY (price_plan_key);


--
-- Name: dim_site dim_site_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_site
    ADD CONSTRAINT dim_site_pkey PRIMARY KEY (site_key);


--
-- Name: dim_utility_account dim_utility_account_meter_no_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_utility_account
    ADD CONSTRAINT dim_utility_account_meter_no_key UNIQUE (meter_no);


--
-- Name: dim_utility_account dim_utility_account_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_utility_account
    ADD CONSTRAINT dim_utility_account_pkey PRIMARY KEY (utility_acct_key);


--
-- Name: etl_batch etl_batch_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.etl_batch
    ADD CONSTRAINT etl_batch_pkey PRIMARY KEY (batch_id);


--
-- Name: fact_fault_event fact_fault_event_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fact_fault_event_pkey PRIMARY KEY (fault_event_key);


--
-- Name: fact_host_statement fact_host_statement_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fact_host_statement_pkey PRIMARY KEY (statement_key);


--
-- Name: fact_host_statement fact_host_statement_statement_no_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fact_host_statement_statement_no_key UNIQUE (statement_no);


--
-- Name: fact_port_day fact_port_day_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_port_day
    ADD CONSTRAINT fact_port_day_pkey PRIMARY KEY (date_key, port_key);


--
-- Name: fact_session fact_session_cpms_session_id_key; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fact_session_cpms_session_id_key UNIQUE (cpms_session_id);


--
-- Name: fact_session fact_session_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fact_session_pkey PRIMARY KEY (session_key);


--
-- Name: fact_utility_bill fact_utility_bill_pkey; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fact_utility_bill_pkey PRIMARY KEY (bill_key);


--
-- Name: fact_utility_bill uq_bill_period; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT uq_bill_period UNIQUE (utility_acct_key, period_end_date_key);


--
-- Name: dim_price_plan uq_plan_version; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_price_plan
    ADD CONSTRAINT uq_plan_version UNIQUE (plan_cd, eff_from);


--
-- Name: dim_site uq_site_version; Type: CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_site
    ADD CONSTRAINT uq_site_version UNIQUE (site_cd, eff_from);


--
-- Name: ix_session_end_date; Type: INDEX; Schema: mart; Owner: -
--

CREATE INDEX ix_session_end_date ON mart.fact_session USING btree (end_date_key);


--
-- Name: ix_session_port; Type: INDEX; Schema: mart; Owner: -
--

CREATE INDEX ix_session_port ON mart.fact_session USING btree (port_key);


--
-- Name: ix_session_start_date; Type: INDEX; Schema: mart; Owner: -
--

CREATE INDEX ix_session_start_date ON mart.fact_session USING btree (start_date_key);


--
-- Name: dim_host_agreement fk_agreement_host; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host_agreement
    ADD CONSTRAINT fk_agreement_host FOREIGN KEY (host_key) REFERENCES mart.dim_host(host_key);


--
-- Name: dim_host_agreement fk_agreement_prior; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_host_agreement
    ADD CONSTRAINT fk_agreement_prior FOREIGN KEY (prior_agreement_key) REFERENCES mart.dim_host_agreement(agreement_key);


--
-- Name: fact_utility_bill fk_bill_acct; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fk_bill_acct FOREIGN KEY (utility_acct_key) REFERENCES mart.dim_utility_account(utility_acct_key);


--
-- Name: fact_utility_bill fk_bill_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fk_bill_date FOREIGN KEY (bill_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_utility_bill fk_bill_period_end; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fk_bill_period_end FOREIGN KEY (period_end_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_utility_bill fk_bill_period_start; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_utility_bill
    ADD CONSTRAINT fk_bill_period_start FOREIGN KEY (period_start_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: bridge_site_utility fk_bridge_acct; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.bridge_site_utility
    ADD CONSTRAINT fk_bridge_acct FOREIGN KEY (utility_acct_key) REFERENCES mart.dim_utility_account(utility_acct_key);


--
-- Name: fact_fault_event fk_fault_cleared_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_cleared_date FOREIGN KEY (cleared_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_fault_event fk_fault_code; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_code FOREIGN KEY (fault_key) REFERENCES mart.dim_fault_code(fault_key);


--
-- Name: fact_fault_event fk_fault_opened_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_opened_date FOREIGN KEY (opened_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_fault_event fk_fault_port; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_port FOREIGN KEY (port_key) REFERENCES mart.dim_port(port_key);


--
-- Name: fact_fault_event fk_fault_site; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_fault_event
    ADD CONSTRAINT fk_fault_site FOREIGN KEY (site_key) REFERENCES mart.dim_site(site_key);


--
-- Name: fact_session fk_session_driver; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_driver FOREIGN KEY (driver_key) REFERENCES mart.dim_driver(driver_key);


--
-- Name: fact_session fk_session_end_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_end_date FOREIGN KEY (end_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_session fk_session_plan; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_plan FOREIGN KEY (price_plan_key) REFERENCES mart.dim_price_plan(price_plan_key);


--
-- Name: fact_session fk_session_port; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_port FOREIGN KEY (port_key) REFERENCES mart.dim_port(port_key);


--
-- Name: fact_session fk_session_site; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_site FOREIGN KEY (site_key) REFERENCES mart.dim_site(site_key);


--
-- Name: fact_session fk_session_start_date; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_session
    ADD CONSTRAINT fk_session_start_date FOREIGN KEY (start_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: dim_site fk_site_host; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.dim_site
    ADD CONSTRAINT fk_site_host FOREIGN KEY (host_key) REFERENCES mart.dim_host(host_key);


--
-- Name: fact_host_statement fk_stmt_agreement; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fk_stmt_agreement FOREIGN KEY (agreement_key) REFERENCES mart.dim_host_agreement(agreement_key);


--
-- Name: fact_host_statement fk_stmt_host; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fk_stmt_host FOREIGN KEY (host_key) REFERENCES mart.dim_host(host_key);


--
-- Name: fact_host_statement fk_stmt_month; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fk_stmt_month FOREIGN KEY (month_date_key) REFERENCES mart.dim_date(date_key);


--
-- Name: fact_host_statement fk_stmt_site; Type: FK CONSTRAINT; Schema: mart; Owner: -
--

ALTER TABLE ONLY mart.fact_host_statement
    ADD CONSTRAINT fk_stmt_site FOREIGN KEY (site_key) REFERENCES mart.dim_site(site_key);


--
-- PostgreSQL database dump complete
--
```
