# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Hour\_Bank\_Posting\_Rules\_Rev6.pdf

[Open the file](inputs/Hour_Bank_Posting_Rules_Rev6.pdf) · PDF, 67 KB

```
--- page 1 of 2 ---
Columbia Plateau Building Trades Health & Welfare Trust
Hour Bank Posting Rules
Kept by Lilac City Trust Administrators for the eligibility desk and for programming.  Revision 6, March 18, 2026 (adds the 
Residential plan change adopted by the trustees for July 2026 coverage).
A.  Months and cutoff
1
Hours worked in a month pay for coverage in the second month after it. Work month May pays for 
coverage month July.
2
The cutoff for a run is the end of the day, midnight, on the 20th of the month after the work month. It 
does not move for weekends or holidays. An employer report counts from when it is accepted, 
meaning in balance and paid. An adjustment counts from when it is entered.
3
Each run takes every accepted report and every adjustment that made the cutoff, has not been posted 
before, and belongs to that work month or an earlier one. What misses the cutoff goes into the next 
run. Held and replaced reports are never posted.
B.  Who gets a ledger line
4
Every member who had a line in the run before, whether or not any hours came in, and every member 
whose first hours or first adjustment are in this run. A first line opens at zero. A closed account gets no 
line for its closed month or after.
C.  Working out a member's line
5
Available hours are the opening balance (last run's closing balance), plus all hours from all employers 
in the run, plus the net of all adjustments in the run.
6
A member who was covered in any of the 12 coverage months just before this one is covered if 
available hours are at least the monthly charge. Anyone else, new or returning, is covered only if 
available hours are at least the initial requirement.
7
If the member is covered, the monthly charge is taken from the bank. If not, nothing is taken and the 
hours stay in the bank.
8
The bank maximum is applied last, to what is left after the charge. Hours above the maximum are 
dropped and shown as over maximum.
9
The charge, the maximum and the initial requirement are those in effect for the coverage month, not 
the work month.
D.  Plan figures
Plan
Effective with coverage month
Monthly charge
Bank maximum
Initial requirement
A  Commercial
January 2025
125
750
300
A  Commercial
January 2026
130
780
300
R  Residential
January 2025
110
660
250
R  Residential
July 2026
115
690
250
M  Maintenance
January 2025
120
480
240
Hour Bank Posting Rules, Rev. 6, 3/18/2026

--- page 2 of 2 ---
E.  Adjustments
Code
What it is
Sign
DIS
Disability credit: 8 hours a day, up to 20 hours a week, while on time loss or short-term 
disability
+
RCI
Reciprocity in: hours worked under another trust and sent here as the home trust
+
RCO
Reciprocity out: hours worked here and sent to the member's home trust
-
COR
Correction to a report that has already been posted. Posted reports are not edited
+ or -
F.  Examples
All three are Commercial plan, coverage month June 2026.
Opening
Hours
Adj.
Available
Covered in 
prior 12?
Status
Charge
Over 
max.
Closing
1
770.00
160.00
0.00
930.00
Yes
Covered
130.00
20.00
780.00
2
45.00
60.00
20.00
125.00
Yes
Not covered
0.00
0.00
125.00
3
0.00
188.00
0.00
188.00
No
Not covered
0.00
0.00
188.00
G.  Correcting a run
10
A posted run is never edited or deleted. It is reversed, which returns its reports and adjustments to 
unposted and keeps its ledger lines under the old run number for the auditors, and the month is then 
posted again. Runs are reversed newest first and posted again oldest first.
11
A month that is posted again uses that month's own cutoff, so a report that missed the cutoff the first 
time still misses it.
Hour Bank Posting Rules, Rev. 6, 3/18/2026
```

## helpdesk\_tickets\_hour\_bank.csv

[Open the file](inputs/helpdesk_tickets_hour_bank.csv) · CSV table, 2 KB

| Ticket | Opened | Opened by | Member ID | Member | Coverage month | Status | Description |
|---|---|---|---|---|---|---|---|
| 1187 | 2026-05-27 10:14 | Yolanda Rodriguez | 102001 | Shively, Josh | June 2026 | Open | Shows not covered for June with 0.00 hours. Hangman Creek Constructors reported him for April, 172 hours, and paid on 5/20, which is the due date. Pharmacy turned him away once the June file loaded. |
| 1191 | 2026-06-02 08:47 | Hector Larson | 101780 | Stanton, Josh | June 2026 | Open | Bank was at the 780 maximum on his May statement. He worked 166 hours in April and the June statement says 650. He wants to know who took 130 hours. Have had five or six more calls like this one, all people with full banks. |
| 1192 | 2026-06-02 11:20 | Hector Larson | 108244 | Garrity, Megan | June 2026 | Open | Not covered for June. She says she worked all of April for Logan Masonry and has the pay stubs. |
| 1196 | 2026-06-09 15:32 | Yolanda Rodriguez | 102711 | Hatch, Luis | June 2026 | Open | Montana sent 120.50 reciprocity hours for April. I entered it once, adjustment 3439. His June line shows 241.00. |
| 1203 | 2026-06-24 09:05 | Yolanda Rodriguez | 109017 | Maddox, Steve | July 2026 | Open | New in April with Otis Orchards Tile. Two months reported, 127 and 170 hours. I can't find any hour bank for him at all, not even a zero line. Brandon Hadley (109008, Broadway Sheet Metal) is the same. |
| 1204 | 2026-06-24 13:41 | Hector Larson | 104584 | Kovac, Jacob | July 2026 | Open | Shows covered for July but there are no May hours from anybody. He was not covered for June. Looks like he got the wrong month. |
| 1208 | 2026-06-29 10:58 | Hector Larson | 104054 | Sears, Oscar | July 2026 | Open | July line has 298 work hours. He had 80 from Logan Masonry and 69 from Medical Lake Paving for May, so 149. Adjustments look off too. |
| 1211 | 2026-07-06 14:22 | Yolanda Rodriguez | 108534 | Leavitt, Paul | July 2026 | Open | Has 257.50 hours in the bank and is not covered. A month only costs 130. He is asking why. |

## hourbank\_2026-07-08.sql

[Open the file](inputs/hourbank_2026-07-08.sql) · SQL code, 547 KB

```
--
-- PostgreSQL database dump
--


-- Dumped from database version 16.15
-- Dumped by pg_dump version 16.15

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
-- Name: hb; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA hb;


--
-- Name: post_hour_bank(date, text); Type: FUNCTION; Schema: hb; Owner: -
--

CREATE FUNCTION hb.post_hour_bank(p_work_month date, p_user text) RETURNS integer
    LANGUAGE plpgsql
    AS $$
-- post_hour_bank  v2.0  05/05/2026
-- Monthly hour bank posting. Port of Access MonthEndPost.
-- Takes unposted accepted reports and adjustments for p_work_month or earlier,
-- writes one ledger row per member, returns the new run_id.
DECLARE
  v_cov_month  date := (p_work_month + interval '2 months')::date;
  v_prev_month date := (p_work_month - interval '1 month')::date;
  v_cutoff     date := (p_work_month + interval '1 month')::date + 19;  -- the 20th
  v_run        integer;
BEGIN
  IF extract(day FROM p_work_month) <> 1 THEN
    RAISE EXCEPTION 'work month must be the first of a month, got %', p_work_month;
  END IF;
  IF EXISTS (SELECT 1 FROM hb.posting_run WHERE work_month >= p_work_month AND status = 'P') THEN
    RAISE EXCEPTION 'work month % or a later one is already posted', p_work_month;
  END IF;
  IF NOT EXISTS (SELECT 1 FROM hb.posting_run WHERE work_month = v_prev_month AND status = 'P') THEN
    RAISE EXCEPTION 'work month % has not been posted yet', v_prev_month;
  END IF;

  INSERT INTO hb.posting_run (work_month, coverage_month, run_by)
  VALUES (p_work_month, v_cov_month, p_user)
  RETURNING run_id INTO v_run;

  -- claim this run's reports and adjustments
  UPDATE hb.remittance
     SET posted_run_id = v_run
   WHERE posted_run_id IS NULL
     AND status = 'A'
     AND work_month <= p_work_month
     AND accepted_at <= v_cutoff;

  UPDATE hb.hour_adjustment
     SET posted_run_id = v_run
   WHERE posted_run_id IS NULL
     AND work_month <= p_work_month
     AND entered_at <= v_cutoff;

  INSERT INTO hb.hour_bank_ledger
        (run_id, member_id, opening_hrs, work_hrs, adj_hrs,
         charge_hrs, over_max_hrs, closing_hrs, cover_status)
  WITH prior AS (
    SELECT member_id, closing_hrs
      FROM hb.v_ledger
     WHERE work_month = v_prev_month
  ),
  hrs AS (
    SELECT m.member_id,
           m.plan_code,
           p.closing_hrs              AS opening_hrs,
           COALESCE(SUM(rl.hours), 0) AS work_hrs,
           COALESCE(SUM(a.hours), 0)  AS adj_hrs
      FROM hb.member m
      JOIN prior p ON p.member_id = m.member_id
      LEFT JOIN (hb.remittance_line rl
                 JOIN hb.remittance r ON r.remit_id = rl.remit_id
                                     AND r.posted_run_id = v_run)
             ON rl.member_id = m.member_id
      LEFT JOIN hb.hour_adjustment a
             ON a.member_id = m.member_id
            AND a.posted_run_id = v_run
     WHERE m.closed_month IS NULL OR m.closed_month > v_cov_month
     GROUP BY m.member_id, m.plan_code, p.closing_hrs
  ),
  rated AS (
    SELECT h.*,
           pr.monthly_charge, pr.max_bank, pr.initial_hours,
           LEAST(h.opening_hrs + h.work_hrs + h.adj_hrs, pr.max_bank) AS avail_hrs,
           EXISTS (SELECT 1 FROM hb.v_ledger c
                    WHERE c.member_id = h.member_id
                      AND c.cover_status = 'C'
                      AND c.coverage_month >= v_cov_month - interval '12 months'
                      AND c.coverage_month <  v_cov_month) AS recent_cover
      FROM hrs h
      JOIN LATERAL (SELECT *
                      FROM hb.plan_rate x
                     WHERE x.plan_code = h.plan_code
                       AND x.effective_month <= p_work_month
                     ORDER BY x.effective_month DESC
                     LIMIT 1) pr ON true
  ),
  decided AS (
    SELECT rated.*,
           CASE WHEN avail_hrs >= CASE WHEN recent_cover THEN monthly_charge
                                       ELSE initial_hours END
                THEN 'C' ELSE 'N' END AS cover_status
      FROM rated
  )
  SELECT v_run, member_id, opening_hrs, work_hrs, adj_hrs,
         CASE WHEN cover_status = 'C' THEN monthly_charge ELSE 0 END,
         opening_hrs + work_hrs + adj_hrs - avail_hrs,
         avail_hrs - CASE WHEN cover_status = 'C' THEN monthly_charge ELSE 0 END,
         cover_status
    FROM decided;

  RETURN v_run;
END;
$$;


--
-- Name: reverse_run(integer, text, text); Type: FUNCTION; Schema: hb; Owner: -
--

CREATE FUNCTION hb.reverse_run(p_run_id integer, p_user text, p_reason text) RETURNS void
    LANGUAGE plpgsql
    AS $$
-- Reverses a posted run. Newest run first. Ledger rows stay under the old
-- run_id for audit; reports and adjustments go back to unposted.
DECLARE
  v_run hb.posting_run%ROWTYPE;
BEGIN
  SELECT * INTO v_run FROM hb.posting_run WHERE run_id = p_run_id FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'run % does not exist', p_run_id;
  END IF;
  IF v_run.status <> 'P' THEN
    RAISE EXCEPTION 'run % is already reversed', p_run_id;
  END IF;
  IF EXISTS (SELECT 1 FROM hb.posting_run
              WHERE status = 'P' AND work_month > v_run.work_month) THEN
    RAISE EXCEPTION 'run % has a later posted run; reverse that one first', p_run_id;
  END IF;

  UPDATE hb.remittance      SET posted_run_id = NULL WHERE posted_run_id = p_run_id;
  UPDATE hb.hour_adjustment SET posted_run_id = NULL WHERE posted_run_id = p_run_id;
  UPDATE hb.posting_run
     SET status = 'R', reversed_at = now(), reversed_by = p_user, reverse_reason = p_reason
   WHERE run_id = p_run_id;
END;
$$;


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: employer; Type: TABLE; Schema: hb; Owner: -
--

CREATE TABLE hb.employer (
    employer_id integer NOT NULL,
    employer_name text NOT NULL,
    city text,
    signatory_date date,
    status character(1) DEFAULT 'A'::bpchar NOT NULL,
    CONSTRAINT employer_status_check CHECK ((status = ANY (ARRAY['A'::bpchar, 'I'::bpchar])))
);


--
-- Name: hour_adjustment; Type: TABLE; Schema: hb; Owner: -
--

CREATE TABLE hb.hour_adjustment (
    adj_id integer NOT NULL,
    member_id integer NOT NULL,
    work_month date NOT NULL,
    adj_type character(3) NOT NULL,
    hours numeric(6,2) NOT NULL,
    entered_at timestamp(0) without time zone NOT NULL,
    entered_by text NOT NULL,
    note text,
    posted_run_id integer,
    CONSTRAINT hour_adjustment_adj_type_check CHECK ((adj_type = ANY (ARRAY['DIS'::bpchar, 'RCI'::bpchar, 'RCO'::bpchar, 'COR'::bpchar]))),
    CONSTRAINT hour_adjustment_work_month_check CHECK ((EXTRACT(day FROM work_month) = (1)::numeric))
);


--
-- Name: TABLE hour_adjustment; Type: COMMENT; Schema: hb; Owner: -
--

COMMENT ON TABLE hb.hour_adjustment IS 'Hours that do not come from an employer report. DIS disability credit, RCI reciprocity in, RCO reciprocity out (negative), COR correction to a posted report.';


--
-- Name: hour_bank_ledger; Type: TABLE; Schema: hb; Owner: -
--

CREATE TABLE hb.hour_bank_ledger (
    run_id integer NOT NULL,
    member_id integer NOT NULL,
    opening_hrs numeric(7,2) NOT NULL,
    work_hrs numeric(7,2) NOT NULL,
    adj_hrs numeric(7,2) NOT NULL,
    charge_hrs numeric(7,2) NOT NULL,
    over_max_hrs numeric(7,2) NOT NULL,
    closing_hrs numeric(7,2) NOT NULL,
    cover_status character(1) NOT NULL,
    CONSTRAINT hour_bank_ledger_cover_status_check CHECK ((cover_status = ANY (ARRAY['C'::bpchar, 'N'::bpchar]))),
    CONSTRAINT ledger_foots CHECK ((closing_hrs = ((((opening_hrs + work_hrs) + adj_hrs) - charge_hrs) - over_max_hrs)))
);


--
-- Name: TABLE hour_bank_ledger; Type: COMMENT; Schema: hb; Owner: -
--

COMMENT ON TABLE hb.hour_bank_ledger IS 'Member hour bank, one row per member per run. cover_status C = covered, N = not covered. Rows of reversed runs are kept.';


--
-- Name: member; Type: TABLE; Schema: hb; Owner: -
--

CREATE TABLE hb.member (
    member_id integer NOT NULL,
    last_name text NOT NULL,
    first_name text NOT NULL,
    birth_date date,
    local_no integer,
    plan_code character(1) NOT NULL,
    added_on date NOT NULL,
    closed_month date
);


--
-- Name: TABLE member; Type: COMMENT; Schema: hb; Owner: -
--

COMMENT ON TABLE hb.member IS 'One row per participant. closed_month = first coverage month with no account (death, withdrawal, merged id).';


--
-- Name: plan; Type: TABLE; Schema: hb; Owner: -
--

CREATE TABLE hb.plan (
    plan_code character(1) NOT NULL,
    plan_name text NOT NULL
);


--
-- Name: plan_rate; Type: TABLE; Schema: hb; Owner: -
--

CREATE TABLE hb.plan_rate (
    plan_code character(1) NOT NULL,
    effective_month date NOT NULL,
    monthly_charge numeric(6,2) NOT NULL,
    max_bank numeric(6,2) NOT NULL,
    initial_hours numeric(6,2) NOT NULL,
    CONSTRAINT plan_rate_effective_month_check CHECK ((EXTRACT(day FROM effective_month) = (1)::numeric))
);


--
-- Name: TABLE plan_rate; Type: COMMENT; Schema: hb; Owner: -
--

COMMENT ON TABLE hb.plan_rate IS 'Hours charged for a month of coverage, bank maximum and initial requirement by plan. Read by effective_month.';


--
-- Name: posting_run; Type: TABLE; Schema: hb; Owner: -
--

CREATE TABLE hb.posting_run (
    run_id integer NOT NULL,
    work_month date NOT NULL,
    coverage_month date NOT NULL,
    status character(1) DEFAULT 'P'::bpchar NOT NULL,
    run_at timestamp(0) without time zone DEFAULT now() NOT NULL,
    run_by text NOT NULL,
    reversed_at timestamp(0) without time zone,
    reversed_by text,
    reverse_reason text,
    CONSTRAINT posting_run_coverage_month_check CHECK ((EXTRACT(day FROM coverage_month) = (1)::numeric)),
    CONSTRAINT posting_run_status_check CHECK ((status = ANY (ARRAY['P'::bpchar, 'R'::bpchar]))),
    CONSTRAINT posting_run_work_month_check CHECK ((EXTRACT(day FROM work_month) = (1)::numeric))
);


--
-- Name: TABLE posting_run; Type: COMMENT; Schema: hb; Owner: -
--

COMMENT ON TABLE hb.posting_run IS 'One row per monthly posting. status P = posted (live), R = reversed. Work month M buys coverage month M+2.';


--
-- Name: posting_run_run_id_seq; Type: SEQUENCE; Schema: hb; Owner: -
--

ALTER TABLE hb.posting_run ALTER COLUMN run_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME hb.posting_run_run_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: remittance; Type: TABLE; Schema: hb; Owner: -
--

CREATE TABLE hb.remittance (
    remit_id integer NOT NULL,
    employer_id integer NOT NULL,
    work_month date NOT NULL,
    received_on date NOT NULL,
    status character(1) NOT NULL,
    accepted_at timestamp(0) without time zone,
    posted_run_id integer,
    CONSTRAINT remittance_check CHECK (((status = 'A'::bpchar) = (accepted_at IS NOT NULL))),
    CONSTRAINT remittance_status_check CHECK ((status = ANY (ARRAY['A'::bpchar, 'H'::bpchar, 'X'::bpchar]))),
    CONSTRAINT remittance_work_month_check CHECK ((EXTRACT(day FROM work_month) = (1)::numeric))
);


--
-- Name: TABLE remittance; Type: COMMENT; Schema: hb; Owner: -
--

COMMENT ON TABLE hb.remittance IS 'Employer monthly hours report (header). status A = accepted, H = held (out of balance or unpaid), X = replaced by a later report.';


--
-- Name: COLUMN remittance.accepted_at; Type: COMMENT; Schema: hb; Owner: -
--

COMMENT ON COLUMN hb.remittance.accepted_at IS 'When the report cleared: in balance and paid. Null while held or if replaced.';


--
-- Name: COLUMN remittance.posted_run_id; Type: COMMENT; Schema: hb; Owner: -
--

COMMENT ON COLUMN hb.remittance.posted_run_id IS 'Run that took the report''s hours into the bank. Null = not posted yet.';


--
-- Name: remittance_line; Type: TABLE; Schema: hb; Owner: -
--

CREATE TABLE hb.remittance_line (
    remit_id integer NOT NULL,
    line_no integer NOT NULL,
    member_id integer NOT NULL,
    hours numeric(6,2) NOT NULL
);


--
-- Name: v_ledger; Type: VIEW; Schema: hb; Owner: -
--

CREATE VIEW hb.v_ledger AS
 SELECT r.work_month,
    r.coverage_month,
    l.run_id,
    l.member_id,
    l.opening_hrs,
    l.work_hrs,
    l.adj_hrs,
    l.charge_hrs,
    l.over_max_hrs,
    l.closing_hrs,
    l.cover_status
   FROM (hb.hour_bank_ledger l
     JOIN hb.posting_run r ON ((r.run_id = l.run_id)))
  WHERE (r.status = 'P'::bpchar);


--
-- Name: VIEW v_ledger; Type: COMMENT; Schema: hb; Owner: -
--

COMMENT ON VIEW hb.v_ledger IS 'Ledger rows of live (posted) runs only, with the months.';


--
-- Data for Name: employer; Type: TABLE DATA; Schema: hb; Owner: -
--

COPY hb.employer (employer_id, employer_name, city, signatory_date, status) FROM stdin;
1104	Altamont Mechanical Inc	Spokane	2020-08-01	A
1112	Bigelow Gulch Excavating	Spokane	2015-07-01	A
1120	Broadway Sheet Metal LLC	Spokane	1999-11-01	A
1125	Cheney-Spangle Builders	Cheney	1995-09-01	A
1133	Deer Park Framing Co	Deer Park	2015-02-01	A
1141	Division Street Electric	Spokane	2002-02-01	A
1146	Dishman Hills Plumbing	Spokane Valley	2004-10-01	A
1154	Five Mile Concrete Inc	Spokane	2006-11-01	A
1162	Fort Wright Roofing LLC	Spokane	2022-05-01	A
1167	Garland Glazing	Spokane	2014-10-01	A
1175	Hangman Creek Constructors	Spokane	2020-11-01	A
1183	Hillyard Iron & Rail	Spokane	2009-03-01	A
1188	Indian Trail Homes Inc	Spokane	2001-02-01	A
1196	Latah Valley Drywall	Spokane	1990-04-01	A
1204	Liberty Lake HVAC	Liberty Lake	1993-11-01	A
1209	Little Spokane Carpentry	Spokane	1989-04-01	A
1217	Logan Masonry LLC	Spokane	2012-01-01	A
1225	Medical Lake Paving	Medical Lake	2021-07-01	A
1230	Minnehaha Interiors	Spokane	1989-09-01	A
1238	Moran Prairie Builders	Spokane	2003-10-01	A
1246	Nine Mile Pipe & Boiler	Nine Mile Falls	2017-08-01	A
1251	Opportunity Electric Co	Spokane Valley	2023-12-01	A
1259	Otis Orchards Tile	Otis Orchards	2017-12-01	A
1267	Peone Painting & Decorating	Spokane	1992-03-01	A
1272	Rockford Steel Erectors	Rockford	2010-08-01	A
1280	Saltese Flats Homes	Spokane Valley	2009-08-01	A
1288	Seven Mile Maintenance	Spokane	2016-08-01	A
1293	Trent Avenue Millwright	Spokane Valley	2003-02-01	A
1301	Veradale Insulation Inc	Spokane Valley	2020-03-01	A
1309	Wandermere Remodeling	Spokane	2019-01-01	A
1314	West Plains Facility Svc	Spokane	2017-12-01	A
1099	Sprague Union Fixture Co	Spokane	1994-06-01	I
\.


--
-- Data for Name: hour_adjustment; Type: TABLE DATA; Schema: hb; Owner: -
--

COPY hb.hour_adjustment (adj_id, member_id, work_month, adj_type, hours, entered_at, entered_by, note, posted_run_id) FROM stdin;
3307	104523	2025-01-01	COR	16.00	2025-02-03 15:10:55	yrodriguez	corrected report	213
3308	102082	2025-01-01	COR	10.00	2025-02-11 12:26:38	yrodriguez	hrs omitted	213
3309	102577	2025-01-01	RCO	-108.00	2025-02-14 09:03:14	hlarson	to home trust, Portland	213
3310	103017	2025-01-01	RCI	64.00	2025-02-14 12:28:39	hlarson	Puget Sound trust	213
3311	107009	2025-01-01	RCI	96.00	2025-02-14 14:40:39	hlarson	Tri-Cities trust	213
3312	106507	2025-01-01	COR	16.00	2025-02-14 16:37:15	yrodriguez	wrong id on report	213
3313	101259	2025-01-01	COR	24.00	2025-02-21 14:02:51	hlarson	corrected report	214
3314	101784	2025-02-01	DIS	60.00	2025-03-05 14:01:29	yrodriguez	STD claim	214
3315	107138	2025-02-01	DIS	80.00	2025-03-07 12:26:41	hlarson	L&I time loss	214
3316	103396	2025-02-01	DIS	40.00	2025-03-07 13:23:29	hlarson	weekly disability	214
3317	102441	2025-01-01	COR	10.00	2025-03-13 15:34:32	hlarson	corrected report	214
3318	104670	2025-02-01	RCO	-106.00	2025-03-14 10:43:17	yrodriguez	to home trust, Portland	214
3319	102837	2025-02-01	RCI	72.00	2025-03-18 12:47:29	yrodriguez	Puget Sound trust	214
3320	103218	2025-02-01	DIS	40.00	2025-03-21 12:57:32	hlarson	STD claim	215
3321	102577	2025-03-01	RCO	-129.00	2025-04-04 08:49:55	yrodriguez	to home trust, Portland	215
3322	103881	2025-03-01	DIS	80.00	2025-04-04 11:07:11	hlarson	weekly disability	215
3323	104230	2025-03-01	DIS	60.00	2025-04-09 09:56:56	yrodriguez	STD claim	215
3324	101780	2025-02-01	COR	-8.00	2025-04-11 09:29:31	hlarson	corrected report	215
3325	101432	2025-03-01	RCI	112.00	2025-04-11 11:16:51	yrodriguez	Montana trust	215
3326	100748	2025-03-01	RCO	-126.00	2025-04-18 13:11:46	yrodriguez	to home trust, Portland	215
3327	100572	2025-03-01	RCI	112.00	2025-04-18 13:50:10	hlarson	Tri-Cities trust	215
3328	103984	2025-01-01	COR	8.00	2025-04-21 11:50:47	yrodriguez	hrs omitted	216
3329	104157	2025-04-01	RCI	64.00	2025-05-09 12:55:24	yrodriguez	Tri-Cities trust	216
3330	100643	2025-03-01	COR	24.00	2025-05-12 11:29:27	yrodriguez	corrected report	216
3331	104034	2025-04-01	RCI	48.00	2025-05-13 12:32:13	hlarson	Montana trust	216
3332	106105	2025-04-01	DIS	40.00	2025-05-13 14:31:17	hlarson	STD claim	216
3333	105544	2025-04-01	RCO	-154.00	2025-05-13 14:49:27	yrodriguez	to home trust, Portland	216
3334	100444	2025-04-01	DIS	80.00	2025-05-16 09:55:44	yrodriguez	weekly disability	216
3335	104670	2025-04-01	RCO	-148.00	2025-05-16 10:36:39	hlarson	to home trust, Portland	216
3336	105280	2025-04-01	DIS	40.00	2025-05-16 11:40:28	hlarson	STD claim	216
3337	104034	2025-03-01	COR	24.00	2025-06-04 15:48:02	hlarson	wrong id on report	217
3338	107799	2025-04-01	COR	-8.00	2025-06-06 11:02:53	yrodriguez	payroll audit	217
3339	107761	2025-05-01	DIS	60.00	2025-06-06 14:46:18	yrodriguez	STD claim	217
3340	105243	2025-04-01	COR	24.00	2025-06-11 08:47:43	hlarson	wrong id on report	217
3341	106516	2025-03-01	COR	8.00	2025-06-13 10:24:23	hlarson	hrs omitted	217
3342	100992	2025-05-01	RCI	96.00	2025-06-16 15:16:17	hlarson	Puget Sound trust	217
3343	101603	2025-06-01	DIS	20.00	2025-07-04 09:35:23	yrodriguez	L&I time loss	218
3344	100844	2025-05-01	COR	-8.00	2025-07-04 13:51:37	hlarson	corrected report	218
3345	106629	2025-06-01	DIS	60.00	2025-07-07 15:42:00	hlarson	L&I time loss	218
3346	106750	2025-06-01	DIS	40.00	2025-07-11 15:42:46	hlarson	STD claim	218
3347	100604	2025-05-01	COR	-4.00	2025-07-16 16:56:39	yrodriguez	payroll audit	218
3348	106428	2025-06-01	DIS	40.00	2025-07-23 12:29:38	hlarson	L&I time loss	219
3349	107972	2025-05-01	COR	-4.00	2025-08-04 09:09:55	hlarson	payroll audit	219
3350	101032	2025-07-01	RCI	120.50	2025-08-07 15:34:12	hlarson	Puget Sound trust	219
3351	104054	2025-07-01	RCI	38.00	2025-08-15 09:16:51	yrodriguez	Tri-Cities trust	219
3352	104789	2025-06-01	COR	24.00	2025-08-18 11:56:51	yrodriguez	hrs omitted	219
3353	100763	2025-06-01	COR	-4.00	2025-08-18 14:09:28	hlarson	payroll audit	219
3354	103353	2025-07-01	RCI	96.00	2025-08-19 10:45:54	yrodriguez	Boise trust	219
3355	104757	2025-08-01	RCI	112.00	2025-09-03 11:50:03	yrodriguez	Boise trust	220
3356	102577	2025-08-01	RCO	-142.00	2025-09-03 16:49:32	yrodriguez	to home trust, Portland	220
3357	106726	2025-07-01	COR	24.00	2025-09-05 12:42:31	hlarson	payroll audit	220
3358	102216	2025-06-01	COR	-8.00	2025-09-10 08:48:35	yrodriguez	payroll audit	220
3359	101446	2025-08-01	DIS	60.00	2025-09-10 09:28:48	hlarson	STD claim	220
3360	105544	2025-08-01	RCO	-134.00	2025-09-11 09:47:18	yrodriguez	to home trust, Portland	220
3361	100698	2025-08-01	DIS	40.00	2025-09-11 11:41:35	hlarson	STD claim	220
3362	101548	2025-07-01	COR	10.00	2025-09-15 12:43:14	hlarson	payroll audit	220
3363	107419	2025-09-01	RCI	96.00	2025-10-06 10:03:35	hlarson	Boise trust	221
3364	102577	2025-09-01	RCO	-162.00	2025-10-06 16:23:21	hlarson	to home trust, Portland	221
3365	103605	2025-08-01	COR	12.00	2025-10-09 11:22:13	yrodriguez	payroll audit	221
3366	102234	2025-09-01	RCI	96.00	2025-10-15 16:45:15	hlarson	Puget Sound trust	221
3367	103973	2025-08-01	COR	-8.00	2025-10-16 13:05:19	yrodriguez	payroll audit	221
3368	100668	2025-08-01	COR	10.00	2025-10-16 14:23:39	hlarson	wrong id on report	221
3369	105029	2025-09-01	RCI	96.00	2025-10-17 11:38:53	yrodriguez	Tri-Cities trust	221
3370	104670	2025-09-01	RCO	-116.00	2025-10-17 12:00:09	hlarson	to home trust, Portland	221
3371	103670	2025-09-01	COR	-4.00	2025-11-03 08:06:45	yrodriguez	payroll audit	222
3372	105064	2025-10-01	DIS	40.00	2025-11-07 08:03:56	hlarson	weekly disability	222
3373	105544	2025-10-01	RCO	-158.00	2025-11-07 09:33:13	hlarson	to home trust, Portland	222
3374	100478	2025-10-01	RCI	64.00	2025-11-11 12:41:08	yrodriguez	Tri-Cities trust	222
3375	102536	2025-08-01	COR	8.00	2025-11-13 14:06:52	yrodriguez	corrected report	222
3376	105147	2025-10-01	DIS	40.00	2025-11-17 15:50:41	yrodriguez	STD claim	222
3377	103272	2025-09-01	COR	16.00	2025-11-21 14:37:14	yrodriguez	hrs omitted	223
3378	104289	2025-11-01	DIS	40.00	2025-12-03 16:04:35	yrodriguez	L&I time loss	223
3379	106362	2025-09-01	COR	-8.00	2025-12-12 13:28:40	yrodriguez	corrected report	223
3380	103180	2025-11-01	DIS	40.00	2025-12-12 14:36:57	yrodriguez	weekly disability	223
3381	103670	2025-10-01	COR	-4.00	2025-12-16 13:37:45	hlarson	corrected report	223
3382	105352	2025-11-01	RCI	112.00	2025-12-17 09:42:04	hlarson	Montana trust	223
3383	106323	2025-11-01	RCI	38.00	2025-12-17 14:33:14	hlarson	Puget Sound trust	223
3384	100748	2025-11-01	RCO	-118.00	2025-12-19 14:29:12	hlarson	to home trust, Portland	223
3385	106683	2025-12-01	DIS	40.00	2026-01-02 08:13:25	yrodriguez	L&I time loss	224
3386	102054	2025-12-01	DIS	40.00	2026-01-02 09:59:56	hlarson	L&I time loss	224
3387	100546	2025-10-01	COR	16.00	2026-01-02 11:29:09	yrodriguez	payroll audit	224
3388	103503	2025-11-01	COR	12.00	2026-01-09 13:28:42	hlarson	hrs omitted	224
3389	104320	2025-10-01	COR	-8.00	2026-01-09 16:47:18	hlarson	corrected report	224
3390	101387	2025-12-01	DIS	40.00	2026-01-13 10:52:32	hlarson	STD claim	224
3391	101712	2025-11-01	COR	-4.00	2026-01-14 09:17:48	yrodriguez	corrected report	224
3392	100549	2025-12-01	DIS	20.00	2026-01-16 10:35:05	hlarson	weekly disability	224
3393	103454	2025-11-01	COR	10.00	2026-01-16 14:46:24	hlarson	hrs omitted	224
3394	107419	2025-12-01	COR	16.00	2026-02-03 12:33:23	yrodriguez	payroll audit	225
3395	101653	2025-12-01	COR	10.00	2026-02-04 12:12:10	yrodriguez	hrs omitted	225
3396	102577	2026-01-01	RCO	-106.00	2026-02-06 12:55:27	yrodriguez	to home trust, Portland	225
3397	104383	2026-01-01	RCI	64.00	2026-02-06 14:52:39	yrodriguez	Tri-Cities trust	225
3398	106294	2026-01-01	RCI	96.00	2026-02-09 09:53:25	yrodriguez	Puget Sound trust	225
3399	104499	2026-01-01	DIS	40.00	2026-02-11 09:33:38	yrodriguez	weekly disability	225
3400	106886	2026-01-01	DIS	40.00	2026-02-11 11:10:39	yrodriguez	weekly disability	225
3401	105544	2026-01-01	RCO	-105.00	2026-02-11 14:21:43	hlarson	to home trust, Portland	225
3402	103470	2025-11-01	COR	-4.00	2026-02-13 13:22:10	yrodriguez	corrected report	225
3403	103235	2026-01-01	RCI	48.00	2026-02-18 13:41:39	yrodriguez	Boise trust	225
3404	104558	2026-01-01	DIS	80.00	2026-02-20 14:02:06	hlarson	STD claim	225
3405	102711	2026-02-01	DIS	40.00	2026-03-05 14:55:09	yrodriguez	weekly disability	226
3406	108188	2026-02-01	DIS	60.00	2026-03-06 13:21:08	yrodriguez	weekly disability	226
3407	106990	2026-02-01	DIS	40.00	2026-03-10 12:09:54	yrodriguez	STD claim	226
3408	101618	2025-12-01	COR	8.00	2026-03-11 13:14:16	yrodriguez	wrong id on report	226
3409	105566	2026-02-01	DIS	60.00	2026-03-12 13:20:54	yrodriguez	STD claim	226
3410	101100	2026-01-01	COR	24.00	2026-03-13 13:25:22	hlarson	payroll audit	226
3411	106362	2025-12-01	COR	10.00	2026-03-20 13:19:32	yrodriguez	corrected report	226
3412	101548	2026-02-01	DIS	40.00	2026-03-23 14:14:05	yrodriguez	L&I time loss	227
3413	106378	2026-01-01	COR	12.00	2026-03-23 15:59:33	yrodriguez	hrs omitted	227
3414	102312	2026-02-01	COR	12.00	2026-04-03 11:32:24	yrodriguez	wrong id on report	227
3415	106431	2026-01-01	COR	-4.00	2026-04-06 11:33:17	hlarson	payroll audit	227
3416	100763	2026-03-01	RCI	72.00	2026-04-08 10:09:47	yrodriguez	Boise trust	227
3417	103780	2026-03-01	DIS	60.00	2026-04-09 13:10:51	yrodriguez	STD claim	227
3418	104499	2026-03-01	DIS	40.00	2026-04-10 15:30:41	hlarson	weekly disability	227
3419	104019	2026-03-01	DIS	20.00	2026-04-15 16:54:00	yrodriguez	L&I time loss	227
3420	104383	2026-03-01	DIS	40.00	2026-04-20 10:06:15	hlarson	STD claim	227
3471	107037	2026-06-01	RCI	96.00	2026-07-02 16:30:38	yrodriguez	Puget Sound trust	\N
3472	103180	2026-06-01	DIS	80.00	2026-07-03 11:28:57	hlarson	L&I time loss	\N
3473	104683	2026-06-01	RCI	96.00	2026-07-03 11:51:54	hlarson	Montana trust	\N
3474	104230	2026-04-01	COR	-8.00	2026-07-06 13:19:44	hlarson	corrected report	\N
3421	106123	2026-03-01	DIS	60.00	2026-04-21 09:47:56	yrodriguez	weekly disability	228
3422	101387	2026-01-01	COR	10.00	2026-04-21 10:57:25	hlarson	payroll audit	228
3423	105566	2026-04-01	DIS	40.00	2026-05-01 10:06:20	hlarson	STD claim	228
3424	104034	2026-04-01	DIS	60.00	2026-05-04 13:27:45	hlarson	L&I time loss	228
3425	108924	2026-04-01	DIS	40.00	2026-05-07 16:21:59	yrodriguez	STD claim	228
3446	101374	2026-04-01	DIS	40.00	2026-05-20 10:44:15	yrodriguez	L&I time loss	229
3447	100668	2026-04-01	COR	-4.00	2026-06-03 09:48:44	yrodriguez	corrected report	229
3448	104901	2026-05-01	RCI	96.00	2026-06-03 11:18:34	hlarson	Puget Sound trust	229
3449	104410	2026-05-01	DIS	60.00	2026-06-03 13:20:55	hlarson	weekly disability	229
3450	101173	2026-05-01	RCI	96.00	2026-06-04 14:19:46	hlarson	Boise trust	229
3451	101603	2026-05-01	DIS	40.00	2026-06-04 15:57:11	yrodriguez	STD claim	229
3452	105859	2026-04-01	COR	10.00	2026-06-04 16:24:50	yrodriguez	payroll audit	229
3453	107709	2026-05-01	RCI	72.00	2026-06-05 08:30:57	hlarson	Tri-Cities trust	229
3454	107009	2026-04-01	COR	10.00	2026-06-05 09:02:10	hlarson	payroll audit	229
3455	103973	2026-05-01	DIS	40.00	2026-06-05 14:07:11	hlarson	STD claim	229
3456	107267	2026-05-01	DIS	40.00	2026-06-08 11:32:30	yrodriguez	STD claim	229
3457	102876	2026-04-01	COR	-8.00	2026-06-09 09:09:36	hlarson	corrected report	229
3458	104054	2026-03-01	COR	24.00	2026-06-09 11:49:10	hlarson	wrong id on report	229
3459	104054	2026-05-01	DIS	80.00	2026-06-09 15:25:37	hlarson	STD claim	229
3460	102577	2026-05-01	RCO	-146.50	2026-06-11 11:36:38	yrodriguez	to home trust, Portland	229
3461	106166	2026-05-01	DIS	20.00	2026-06-11 12:33:23	hlarson	weekly disability	229
3462	104410	2026-03-01	COR	10.00	2026-06-11 13:56:38	hlarson	wrong id on report	229
3463	107314	2026-04-01	COR	16.00	2026-06-12 09:42:28	yrodriguez	payroll audit	229
3464	100897	2026-05-01	DIS	20.00	2026-06-12 11:37:39	hlarson	STD claim	229
3465	107838	2026-05-01	DIS	60.00	2026-06-12 14:54:18	yrodriguez	STD claim	229
3466	103881	2026-03-01	COR	-4.00	2026-06-15 15:32:42	yrodriguez	corrected report	229
3467	103984	2026-04-01	COR	12.00	2026-06-17 15:01:58	hlarson	payroll audit	229
3468	106028	2026-03-01	COR	8.00	2026-06-19 11:34:30	hlarson	wrong id on report	229
3469	105125	2026-03-01	COR	10.00	2026-06-19 14:29:21	yrodriguez	hrs omitted	229
3470	107009	2026-05-01	DIS	40.00	2026-06-19 14:35:38	hlarson	L&I time loss	229
3426	102026	2026-04-01	DIS	60.00	2026-05-08 09:08:34	hlarson	STD claim	228
3427	104034	2026-02-01	COR	10.00	2026-05-08 10:10:38	hlarson	hrs omitted	228
3428	106608	2026-04-01	DIS	60.00	2026-05-08 10:24:58	yrodriguez	STD claim	228
3429	103670	2026-04-01	RCI	72.00	2026-05-08 15:38:39	hlarson	Puget Sound trust	228
3430	108635	2026-04-01	RCI	120.50	2026-05-08 15:47:37	hlarson	Puget Sound trust	228
3431	105544	2026-04-01	RCO	-134.00	2026-05-11 16:47:43	yrodriguez	to home trust, Portland	228
3432	107881	2026-04-01	RCI	112.00	2026-05-12 16:26:50	yrodriguez	Puget Sound trust	228
3433	108209	2026-04-01	RCI	72.00	2026-05-13 10:55:27	yrodriguez	Puget Sound trust	228
3434	106028	2026-03-01	COR	-8.00	2026-05-13 13:27:13	hlarson	corrected report	228
3435	105125	2026-04-01	DIS	80.00	2026-05-13 14:16:19	yrodriguez	weekly disability	228
3436	106608	2026-04-01	RCI	72.00	2026-05-14 09:09:05	yrodriguez	Tri-Cities trust	228
3437	104499	2026-02-01	COR	10.00	2026-05-14 10:28:56	yrodriguez	wrong id on report	228
3438	107824	2026-02-01	COR	24.00	2026-05-14 10:50:38	hlarson	wrong id on report	228
3439	102711	2026-04-01	RCI	120.50	2026-05-14 11:05:29	yrodriguez	Montana trust	228
3440	105280	2026-04-01	RCI	96.00	2026-05-15 08:17:36	yrodriguez	Puget Sound trust	228
3441	107824	2026-04-01	DIS	40.00	2026-05-15 09:00:48	hlarson	L&I time loss	228
3442	107740	2026-04-01	DIS	60.00	2026-05-15 14:32:22	hlarson	STD claim	228
3443	103454	2026-02-01	COR	10.00	2026-05-18 11:51:03	hlarson	wrong id on report	228
3444	106629	2026-02-01	COR	-8.00	2026-05-18 15:12:38	hlarson	payroll audit	228
3445	105533	2026-04-01	RCI	96.00	2026-05-19 12:21:27	hlarson	Tri-Cities trust	228
\.


--
-- Data for Name: hour_bank_ledger; Type: TABLE DATA; Schema: hb; Owner: -
--

COPY hb.hour_bank_ledger (run_id, member_id, opening_hrs, work_hrs, adj_hrs, charge_hrs, over_max_hrs, closing_hrs, cover_status) FROM stdin;
212	100444	58.50	0.00	0.00	0.00	0.00	58.50	C
212	100466	424.00	0.00	0.00	0.00	0.00	424.00	C
212	100475	520.00	0.00	0.00	0.00	0.00	520.00	C
212	100478	647.50	0.00	0.00	0.00	0.00	647.50	C
212	100514	300.50	0.00	0.00	0.00	0.00	300.50	C
212	100546	299.50	0.00	0.00	0.00	0.00	299.50	C
212	100549	420.50	0.00	0.00	0.00	0.00	420.50	C
212	100572	371.00	0.00	0.00	0.00	0.00	371.00	C
212	100576	416.00	0.00	0.00	0.00	0.00	416.00	C
212	100604	319.50	0.00	0.00	0.00	0.00	319.50	C
212	100643	264.00	0.00	0.00	0.00	0.00	264.00	C
212	100668	146.50	0.00	0.00	0.00	0.00	146.50	C
212	100691	276.50	0.00	0.00	0.00	0.00	276.50	C
212	100698	262.00	0.00	0.00	0.00	0.00	262.00	C
212	100709	295.50	0.00	0.00	0.00	0.00	295.50	C
212	100748	750.00	0.00	0.00	0.00	0.00	750.00	C
212	100763	553.00	0.00	0.00	0.00	0.00	553.00	C
212	100786	272.50	0.00	0.00	0.00	0.00	272.50	C
212	100805	203.00	0.00	0.00	0.00	0.00	203.00	C
212	100844	204.00	0.00	0.00	0.00	0.00	204.00	C
212	100862	28.00	0.00	0.00	0.00	0.00	28.00	C
212	100897	215.00	0.00	0.00	0.00	0.00	215.00	C
212	100934	503.00	0.00	0.00	0.00	0.00	503.00	C
212	100953	177.50	0.00	0.00	0.00	0.00	177.50	C
212	100992	311.00	0.00	0.00	0.00	0.00	311.00	C
212	101015	163.50	0.00	0.00	0.00	0.00	163.50	C
212	101032	233.50	0.00	0.00	0.00	0.00	233.50	C
212	101073	348.00	0.00	0.00	0.00	0.00	348.00	C
212	101100	505.50	0.00	0.00	0.00	0.00	505.50	C
212	101131	208.00	0.00	0.00	0.00	0.00	208.00	C
212	101151	235.50	0.00	0.00	0.00	0.00	235.50	C
212	101173	602.00	0.00	0.00	0.00	0.00	602.00	C
212	101182	279.00	0.00	0.00	0.00	0.00	279.00	C
212	101218	433.00	0.00	0.00	0.00	0.00	433.00	C
212	101259	351.50	0.00	0.00	0.00	0.00	351.50	C
212	101285	660.00	0.00	0.00	0.00	0.00	660.00	C
212	101314	243.50	0.00	0.00	0.00	0.00	243.50	C
212	101346	479.50	0.00	0.00	0.00	0.00	479.50	C
212	101374	259.00	0.00	0.00	0.00	0.00	259.00	C
212	101387	210.50	0.00	0.00	0.00	0.00	210.50	C
212	101391	14.50	0.00	0.00	0.00	0.00	14.50	N
212	101423	299.00	0.00	0.00	0.00	0.00	299.00	C
212	101432	232.00	0.00	0.00	0.00	0.00	232.00	C
212	101446	544.00	0.00	0.00	0.00	0.00	544.00	C
212	101486	568.50	0.00	0.00	0.00	0.00	568.50	C
212	101490	750.00	0.00	0.00	0.00	0.00	750.00	C
212	101510	592.50	0.00	0.00	0.00	0.00	592.50	C
212	101528	260.50	0.00	0.00	0.00	0.00	260.50	C
212	101548	660.00	0.00	0.00	0.00	0.00	660.00	C
212	101557	319.00	0.00	0.00	0.00	0.00	319.00	C
212	101579	218.50	0.00	0.00	0.00	0.00	218.50	C
212	101603	192.00	0.00	0.00	0.00	0.00	192.00	C
212	101618	469.50	0.00	0.00	0.00	0.00	469.50	C
212	101653	562.00	0.00	0.00	0.00	0.00	562.00	C
212	101659	327.00	0.00	0.00	0.00	0.00	327.00	C
212	101663	240.00	0.00	0.00	0.00	0.00	240.00	C
212	101670	643.00	0.00	0.00	0.00	0.00	643.00	C
212	101685	179.50	0.00	0.00	0.00	0.00	179.50	C
212	101712	550.50	0.00	0.00	0.00	0.00	550.50	C
212	101749	450.50	0.00	0.00	0.00	0.00	450.50	C
212	101780	742.50	0.00	0.00	0.00	0.00	742.50	C
212	101784	108.00	0.00	0.00	0.00	0.00	108.00	N
212	101796	216.50	0.00	0.00	0.00	0.00	216.50	C
212	101830	51.50	0.00	0.00	0.00	0.00	51.50	N
212	101838	405.50	0.00	0.00	0.00	0.00	405.50	C
212	101871	41.00	0.00	0.00	0.00	0.00	41.00	C
212	101883	121.00	0.00	0.00	0.00	0.00	121.00	C
212	101886	99.00	0.00	0.00	0.00	0.00	99.00	C
212	101897	429.50	0.00	0.00	0.00	0.00	429.50	C
212	101938	612.00	0.00	0.00	0.00	0.00	612.00	C
212	101971	268.00	0.00	0.00	0.00	0.00	268.00	C
212	102001	255.50	0.00	0.00	0.00	0.00	255.50	C
212	102026	151.00	0.00	0.00	0.00	0.00	151.00	C
212	102054	333.00	0.00	0.00	0.00	0.00	333.00	C
212	102082	113.00	0.00	0.00	0.00	0.00	113.00	C
212	102098	187.00	0.00	0.00	0.00	0.00	187.00	C
212	102133	193.00	0.00	0.00	0.00	0.00	193.00	C
212	102160	750.00	0.00	0.00	0.00	0.00	750.00	C
212	102192	750.00	0.00	0.00	0.00	0.00	750.00	C
212	102203	216.00	0.00	0.00	0.00	0.00	216.00	C
212	102216	332.00	0.00	0.00	0.00	0.00	332.00	C
212	102234	604.00	0.00	0.00	0.00	0.00	604.00	C
212	102261	430.50	0.00	0.00	0.00	0.00	430.50	C
212	102291	124.00	0.00	0.00	0.00	0.00	124.00	C
212	102312	160.00	0.00	0.00	0.00	0.00	160.00	C
212	102325	431.50	0.00	0.00	0.00	0.00	431.50	C
212	102362	488.00	0.00	0.00	0.00	0.00	488.00	C
212	102382	584.00	0.00	0.00	0.00	0.00	584.00	C
212	102402	242.00	0.00	0.00	0.00	0.00	242.00	C
212	102434	533.00	0.00	0.00	0.00	0.00	533.00	C
212	102441	195.00	0.00	0.00	0.00	0.00	195.00	C
212	102469	115.50	0.00	0.00	0.00	0.00	115.50	N
212	102500	219.50	0.00	0.00	0.00	0.00	219.50	C
212	102516	463.00	0.00	0.00	0.00	0.00	463.00	C
212	102536	272.50	0.00	0.00	0.00	0.00	272.50	C
212	102541	199.50	0.00	0.00	0.00	0.00	199.50	C
212	102577	558.00	0.00	0.00	0.00	0.00	558.00	C
212	102612	145.50	0.00	0.00	0.00	0.00	145.50	N
212	102642	24.50	0.00	0.00	0.00	0.00	24.50	C
212	102682	206.50	0.00	0.00	0.00	0.00	206.50	C
212	102706	116.50	0.00	0.00	0.00	0.00	116.50	N
212	102711	215.00	0.00	0.00	0.00	0.00	215.00	C
212	102749	529.00	0.00	0.00	0.00	0.00	529.00	C
212	102770	660.00	0.00	0.00	0.00	0.00	660.00	C
212	102800	750.00	0.00	0.00	0.00	0.00	750.00	C
212	102803	519.00	0.00	0.00	0.00	0.00	519.00	C
212	102837	406.50	0.00	0.00	0.00	0.00	406.50	C
212	102876	334.50	0.00	0.00	0.00	0.00	334.50	C
212	102909	307.50	0.00	0.00	0.00	0.00	307.50	C
212	102950	157.00	0.00	0.00	0.00	0.00	157.00	C
212	102953	221.00	0.00	0.00	0.00	0.00	221.00	C
212	102964	239.50	0.00	0.00	0.00	0.00	239.50	C
212	102991	457.00	0.00	0.00	0.00	0.00	457.00	C
212	103017	372.00	0.00	0.00	0.00	0.00	372.00	C
212	103038	162.50	0.00	0.00	0.00	0.00	162.50	C
212	103047	743.50	0.00	0.00	0.00	0.00	743.50	C
212	103084	111.00	0.00	0.00	0.00	0.00	111.00	C
212	103115	247.00	0.00	0.00	0.00	0.00	247.00	C
212	103122	655.00	0.00	0.00	0.00	0.00	655.00	C
212	103139	94.50	0.00	0.00	0.00	0.00	94.50	C
212	103147	411.50	0.00	0.00	0.00	0.00	411.50	C
212	103172	456.50	0.00	0.00	0.00	0.00	456.50	C
212	103180	211.50	0.00	0.00	0.00	0.00	211.50	C
212	103194	491.00	0.00	0.00	0.00	0.00	491.00	C
212	103218	615.00	0.00	0.00	0.00	0.00	615.00	C
212	103235	190.00	0.00	0.00	0.00	0.00	190.00	C
212	103272	86.00	0.00	0.00	0.00	0.00	86.00	C
212	103298	32.50	0.00	0.00	0.00	0.00	32.50	C
212	103314	617.50	0.00	0.00	0.00	0.00	617.50	C
212	103353	670.50	0.00	0.00	0.00	0.00	670.50	C
212	103382	185.50	0.00	0.00	0.00	0.00	185.50	C
212	103396	541.00	0.00	0.00	0.00	0.00	541.00	C
212	103404	355.50	0.00	0.00	0.00	0.00	355.50	C
212	103417	274.50	0.00	0.00	0.00	0.00	274.50	C
212	103443	418.50	0.00	0.00	0.00	0.00	418.50	C
212	103454	274.00	0.00	0.00	0.00	0.00	274.00	C
212	103470	373.50	0.00	0.00	0.00	0.00	373.50	C
212	103478	358.50	0.00	0.00	0.00	0.00	358.50	C
212	103503	537.50	0.00	0.00	0.00	0.00	537.50	C
212	103530	499.50	0.00	0.00	0.00	0.00	499.50	C
212	103555	230.50	0.00	0.00	0.00	0.00	230.50	C
212	103582	705.00	0.00	0.00	0.00	0.00	705.00	C
212	103605	399.50	0.00	0.00	0.00	0.00	399.50	C
212	103620	341.00	0.00	0.00	0.00	0.00	341.00	C
212	103643	360.00	0.00	0.00	0.00	0.00	360.00	C
212	103670	34.50	0.00	0.00	0.00	0.00	34.50	C
212	103707	121.50	0.00	0.00	0.00	0.00	121.50	C
212	103748	514.00	0.00	0.00	0.00	0.00	514.00	C
212	103773	394.00	0.00	0.00	0.00	0.00	394.00	C
212	103780	103.50	0.00	0.00	0.00	0.00	103.50	N
212	103810	90.50	0.00	0.00	0.00	0.00	90.50	C
212	103815	123.50	0.00	0.00	0.00	0.00	123.50	C
212	103841	750.00	0.00	0.00	0.00	0.00	750.00	C
212	103871	354.00	0.00	0.00	0.00	0.00	354.00	C
212	103881	750.00	0.00	0.00	0.00	0.00	750.00	C
212	103920	407.00	0.00	0.00	0.00	0.00	407.00	C
212	103940	168.50	0.00	0.00	0.00	0.00	168.50	C
212	103973	360.00	0.00	0.00	0.00	0.00	360.00	C
212	103984	102.50	0.00	0.00	0.00	0.00	102.50	N
212	104019	261.00	0.00	0.00	0.00	0.00	261.00	C
212	104034	66.00	0.00	0.00	0.00	0.00	66.00	C
212	104054	463.00	0.00	0.00	0.00	0.00	463.00	C
212	104070	323.50	0.00	0.00	0.00	0.00	323.50	C
212	104086	400.50	0.00	0.00	0.00	0.00	400.50	C
212	104091	239.00	0.00	0.00	0.00	0.00	239.00	C
212	104130	580.00	0.00	0.00	0.00	0.00	580.00	C
212	104157	191.00	0.00	0.00	0.00	0.00	191.00	C
212	104195	750.00	0.00	0.00	0.00	0.00	750.00	N
212	104230	170.50	0.00	0.00	0.00	0.00	170.50	C
212	104252	716.50	0.00	0.00	0.00	0.00	716.50	C
212	104274	271.50	0.00	0.00	0.00	0.00	271.50	C
212	104289	100.50	0.00	0.00	0.00	0.00	100.50	C
212	104320	393.50	0.00	0.00	0.00	0.00	393.50	C
212	104336	254.50	0.00	0.00	0.00	0.00	254.50	C
212	104346	199.00	0.00	0.00	0.00	0.00	199.00	C
212	104383	534.50	0.00	0.00	0.00	0.00	534.50	C
212	104410	434.00	0.00	0.00	0.00	0.00	434.00	C
212	104438	414.00	0.00	0.00	0.00	0.00	414.00	C
212	104453	639.50	0.00	0.00	0.00	0.00	639.50	C
212	104474	353.00	0.00	0.00	0.00	0.00	353.00	C
212	104485	707.50	0.00	0.00	0.00	0.00	707.50	C
212	104499	23.00	0.00	0.00	0.00	0.00	23.00	C
212	104523	416.00	0.00	0.00	0.00	0.00	416.00	C
212	104558	320.50	0.00	0.00	0.00	0.00	320.50	C
212	104567	116.50	0.00	0.00	0.00	0.00	116.50	C
212	104584	52.00	0.00	0.00	0.00	0.00	52.00	N
212	104614	343.50	0.00	0.00	0.00	0.00	343.50	C
212	104643	529.00	0.00	0.00	0.00	0.00	529.00	C
212	104670	429.00	0.00	0.00	0.00	0.00	429.00	C
212	104683	750.00	0.00	0.00	0.00	0.00	750.00	C
212	104708	354.50	0.00	0.00	0.00	0.00	354.50	C
212	104714	461.50	0.00	0.00	0.00	0.00	461.50	C
212	104731	539.50	0.00	0.00	0.00	0.00	539.50	C
212	104749	95.50	0.00	0.00	0.00	0.00	95.50	N
212	104757	392.00	0.00	0.00	0.00	0.00	392.00	C
212	104789	142.00	0.00	0.00	0.00	0.00	142.00	C
212	104829	625.00	0.00	0.00	0.00	0.00	625.00	C
212	104832	275.50	0.00	0.00	0.00	0.00	275.50	C
212	104871	506.50	0.00	0.00	0.00	0.00	506.50	C
212	104882	240.50	0.00	0.00	0.00	0.00	240.50	C
212	104901	442.50	0.00	0.00	0.00	0.00	442.50	C
212	104920	123.50	0.00	0.00	0.00	0.00	123.50	N
212	104955	267.00	0.00	0.00	0.00	0.00	267.00	C
212	104975	242.00	0.00	0.00	0.00	0.00	242.00	C
212	104984	133.00	0.00	0.00	0.00	0.00	133.00	N
212	104995	247.50	0.00	0.00	0.00	0.00	247.50	C
212	105029	501.50	0.00	0.00	0.00	0.00	501.50	C
212	105045	58.00	0.00	0.00	0.00	0.00	58.00	N
212	105064	511.50	0.00	0.00	0.00	0.00	511.50	C
212	105088	147.00	0.00	0.00	0.00	0.00	147.00	C
212	105097	750.00	0.00	0.00	0.00	0.00	750.00	C
212	105125	496.00	0.00	0.00	0.00	0.00	496.00	C
212	105147	543.00	0.00	0.00	0.00	0.00	543.00	C
212	105166	15.00	0.00	0.00	0.00	0.00	15.00	C
212	105175	171.50	0.00	0.00	0.00	0.00	171.50	C
212	105188	90.50	0.00	0.00	0.00	0.00	90.50	C
212	105209	101.00	0.00	0.00	0.00	0.00	101.00	N
212	105243	93.00	0.00	0.00	0.00	0.00	93.00	C
212	105265	573.50	0.00	0.00	0.00	0.00	573.50	C
212	105280	8.50	0.00	0.00	0.00	0.00	8.50	C
212	105286	149.00	0.00	0.00	0.00	0.00	149.00	C
212	105304	103.50	0.00	0.00	0.00	0.00	103.50	C
212	105327	238.00	0.00	0.00	0.00	0.00	238.00	C
212	105352	474.50	0.00	0.00	0.00	0.00	474.50	C
212	105372	562.00	0.00	0.00	0.00	0.00	562.00	C
212	105393	480.00	0.00	0.00	0.00	0.00	480.00	C
212	105420	292.50	0.00	0.00	0.00	0.00	292.50	C
212	105438	304.00	0.00	0.00	0.00	0.00	304.00	C
212	105458	324.50	0.00	0.00	0.00	0.00	324.50	C
212	105476	180.50	0.00	0.00	0.00	0.00	180.50	C
212	105509	194.50	0.00	0.00	0.00	0.00	194.50	C
212	105533	157.00	0.00	0.00	0.00	0.00	157.00	C
212	105544	750.00	0.00	0.00	0.00	0.00	750.00	C
212	105566	481.50	0.00	0.00	0.00	0.00	481.50	C
212	105604	333.50	0.00	0.00	0.00	0.00	333.50	C
212	105615	228.50	0.00	0.00	0.00	0.00	228.50	C
212	105644	743.00	0.00	0.00	0.00	0.00	743.00	C
212	105660	359.00	0.00	0.00	0.00	0.00	359.00	C
212	105685	120.50	0.00	0.00	0.00	0.00	120.50	C
212	105707	323.00	0.00	0.00	0.00	0.00	323.00	C

… (the rest is in the original file)
```
