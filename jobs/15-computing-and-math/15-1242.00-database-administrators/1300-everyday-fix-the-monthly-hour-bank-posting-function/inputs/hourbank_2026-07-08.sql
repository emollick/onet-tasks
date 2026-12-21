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
212	105747	195.50	0.00	0.00	0.00	0.00	195.50	C
212	105776	254.00	0.00	0.00	0.00	0.00	254.00	C
212	105814	124.00	0.00	0.00	0.00	0.00	124.00	C
212	105834	99.00	0.00	0.00	0.00	0.00	99.00	C
212	105859	704.50	0.00	0.00	0.00	0.00	704.50	C
212	105886	206.50	0.00	0.00	0.00	0.00	206.50	C
212	105923	60.00	0.00	0.00	0.00	0.00	60.00	C
212	105939	161.50	0.00	0.00	0.00	0.00	161.50	C
212	105949	571.50	0.00	0.00	0.00	0.00	571.50	C
212	105989	449.00	0.00	0.00	0.00	0.00	449.00	C
212	106028	660.00	0.00	0.00	0.00	0.00	660.00	C
212	106046	520.50	0.00	0.00	0.00	0.00	520.50	C
212	106083	611.00	0.00	0.00	0.00	0.00	611.00	C
212	106105	39.50	0.00	0.00	0.00	0.00	39.50	C
212	106123	627.00	0.00	0.00	0.00	0.00	627.00	C
212	106145	69.50	0.00	0.00	0.00	0.00	69.50	C
212	106166	651.00	0.00	0.00	0.00	0.00	651.00	C
212	106192	250.50	0.00	0.00	0.00	0.00	250.50	C
212	106223	253.50	0.00	0.00	0.00	0.00	253.50	C
212	106244	653.00	0.00	0.00	0.00	0.00	653.00	C
212	106262	195.00	0.00	0.00	0.00	0.00	195.00	C
212	106283	321.50	0.00	0.00	0.00	0.00	321.50	C
212	106289	387.00	0.00	0.00	0.00	0.00	387.00	C
212	106294	572.00	0.00	0.00	0.00	0.00	572.00	C
212	106298	546.50	0.00	0.00	0.00	0.00	546.50	C
212	106313	480.00	0.00	0.00	0.00	0.00	480.00	C
212	106323	644.50	0.00	0.00	0.00	0.00	644.50	C
212	106362	607.50	0.00	0.00	0.00	0.00	607.50	C
212	106378	196.00	0.00	0.00	0.00	0.00	196.00	C
212	106411	168.50	0.00	0.00	0.00	0.00	168.50	C
212	106428	750.00	0.00	0.00	0.00	0.00	750.00	C
212	106431	283.00	0.00	0.00	0.00	0.00	283.00	C
212	106456	721.50	0.00	0.00	0.00	0.00	721.50	C
212	106488	344.50	0.00	0.00	0.00	0.00	344.50	C
212	106507	412.00	0.00	0.00	0.00	0.00	412.00	C
212	106516	67.50	0.00	0.00	0.00	0.00	67.50	N
212	106538	660.00	0.00	0.00	0.00	0.00	660.00	C
212	106552	467.50	0.00	0.00	0.00	0.00	467.50	C
212	106578	363.50	0.00	0.00	0.00	0.00	363.50	C
212	106587	39.50	0.00	0.00	0.00	0.00	39.50	N
212	106591	3.00	0.00	0.00	0.00	0.00	3.00	N
212	106608	750.00	0.00	0.00	0.00	0.00	750.00	C
212	106629	113.00	0.00	0.00	0.00	0.00	113.00	C
212	106659	84.50	0.00	0.00	0.00	0.00	84.50	C
212	106667	6.50	0.00	0.00	0.00	0.00	6.50	C
212	106672	304.50	0.00	0.00	0.00	0.00	304.50	C
212	106683	540.50	0.00	0.00	0.00	0.00	540.50	C
212	106715	191.00	0.00	0.00	0.00	0.00	191.00	C
212	106726	453.50	0.00	0.00	0.00	0.00	453.50	C
212	106738	155.50	0.00	0.00	0.00	0.00	155.50	C
212	106750	285.00	0.00	0.00	0.00	0.00	285.00	C
212	106775	174.00	0.00	0.00	0.00	0.00	174.00	C
212	106806	660.00	0.00	0.00	0.00	0.00	660.00	C
212	106834	660.00	0.00	0.00	0.00	0.00	660.00	C
212	106875	316.00	0.00	0.00	0.00	0.00	316.00	C
212	106886	265.00	0.00	0.00	0.00	0.00	265.00	C
212	106919	650.50	0.00	0.00	0.00	0.00	650.50	C
212	106953	614.00	0.00	0.00	0.00	0.00	614.00	C
212	106962	308.50	0.00	0.00	0.00	0.00	308.50	C
212	106990	140.00	0.00	0.00	0.00	0.00	140.00	N
212	107009	108.00	0.00	0.00	0.00	0.00	108.00	C
212	107037	355.00	0.00	0.00	0.00	0.00	355.00	C
212	107041	341.00	0.00	0.00	0.00	0.00	341.00	C
212	107050	151.00	0.00	0.00	0.00	0.00	151.00	C
212	107076	273.00	0.00	0.00	0.00	0.00	273.00	C
212	107086	592.00	0.00	0.00	0.00	0.00	592.00	C
212	107107	253.50	0.00	0.00	0.00	0.00	253.50	C
212	107135	195.00	0.00	0.00	0.00	0.00	195.00	N
212	107138	115.50	0.00	0.00	0.00	0.00	115.50	C
212	107153	99.50	0.00	0.00	0.00	0.00	99.50	C
212	107170	488.50	0.00	0.00	0.00	0.00	488.50	C
212	107174	529.00	0.00	0.00	0.00	0.00	529.00	C
212	107206	272.50	0.00	0.00	0.00	0.00	272.50	C
212	107228	230.00	0.00	0.00	0.00	0.00	230.00	C
212	107267	127.50	0.00	0.00	0.00	0.00	127.50	N
212	107295	121.50	0.00	0.00	0.00	0.00	121.50	C
212	107314	314.00	0.00	0.00	0.00	0.00	314.00	C
212	107325	286.50	0.00	0.00	0.00	0.00	286.50	C
212	107363	558.00	0.00	0.00	0.00	0.00	558.00	C
212	107391	724.00	0.00	0.00	0.00	0.00	724.00	C
212	107419	352.00	0.00	0.00	0.00	0.00	352.00	C
212	107444	517.50	0.00	0.00	0.00	0.00	517.50	C
212	107463	724.50	0.00	0.00	0.00	0.00	724.50	C
212	107499	236.00	0.00	0.00	0.00	0.00	236.00	C
212	107536	31.00	0.00	0.00	0.00	0.00	31.00	C
212	107554	301.00	0.00	0.00	0.00	0.00	301.00	C
212	107589	18.00	0.00	0.00	0.00	0.00	18.00	N
212	107623	613.50	0.00	0.00	0.00	0.00	613.50	C
212	107661	286.00	0.00	0.00	0.00	0.00	286.00	C
212	107680	205.50	0.00	0.00	0.00	0.00	205.50	C
212	107709	434.00	0.00	0.00	0.00	0.00	434.00	C
212	107740	412.00	0.00	0.00	0.00	0.00	412.00	C
213	100444	58.50	0.00	0.00	0.00	0.00	58.50	N
213	100466	424.00	110.00	0.00	125.00	0.00	409.00	C
213	100475	520.00	146.00	0.00	110.00	0.00	556.00	C
213	100478	647.50	144.00	0.00	110.00	21.50	660.00	C
213	100514	300.50	86.00	0.00	110.00	0.00	276.50	C
213	100546	299.50	0.00	0.00	125.00	0.00	174.50	C
213	100549	420.50	113.50	0.00	110.00	0.00	424.00	C
213	100572	371.00	118.00	0.00	125.00	0.00	364.00	C
213	100576	416.00	118.00	0.00	125.00	0.00	409.00	C
213	100604	319.50	132.50	0.00	110.00	0.00	342.00	C
213	100643	264.00	142.00	0.00	125.00	0.00	281.00	C
213	100668	146.50	0.00	0.00	125.00	0.00	21.50	C
213	100691	276.50	124.00	0.00	110.00	0.00	290.50	C
213	100698	262.00	108.00	0.00	125.00	0.00	245.00	C
213	100709	295.50	90.00	0.00	125.00	0.00	260.50	C
213	100748	750.00	104.00	0.00	125.00	0.00	729.00	C
213	100763	553.00	116.00	0.00	125.00	0.00	544.00	C
213	100786	272.50	76.00	0.00	125.00	0.00	223.50	C
213	100805	203.00	103.50	0.00	125.00	0.00	181.50	C
213	100844	204.00	114.00	0.00	125.00	0.00	193.00	C
213	100862	28.00	114.00	0.00	125.00	0.00	17.00	C
213	100897	215.00	112.00	0.00	110.00	0.00	217.00	C
213	100934	503.00	116.00	0.00	125.00	0.00	494.00	C
213	100953	177.50	84.00	0.00	110.00	0.00	151.50	C
213	100992	311.00	106.00	0.00	125.00	0.00	292.00	C
213	101015	163.50	118.00	0.00	110.00	0.00	171.50	C
213	101032	233.50	120.00	0.00	125.00	0.00	228.50	C
213	101073	348.00	119.50	0.00	125.00	0.00	342.50	C
213	101100	505.50	110.00	0.00	110.00	0.00	505.50	C
213	101131	208.00	122.50	0.00	110.00	0.00	220.50	C
213	101151	235.50	124.00	0.00	125.00	0.00	234.50	C
213	101173	602.00	104.00	0.00	125.00	0.00	581.00	C
213	101182	279.00	0.00	0.00	120.00	0.00	159.00	C
213	101218	433.00	106.00	0.00	125.00	0.00	414.00	C
213	101259	351.50	116.00	0.00	125.00	0.00	342.50	C
213	101285	660.00	94.00	0.00	110.00	0.00	644.00	C
213	101314	243.50	129.50	0.00	125.00	0.00	248.00	C
213	101346	479.50	146.00	0.00	125.00	0.00	500.50	C
213	101374	259.00	99.50	0.00	125.00	0.00	233.50	C
213	101387	210.50	0.00	0.00	125.00	0.00	85.50	C
213	101391	14.50	0.00	0.00	0.00	0.00	14.50	N
213	101423	299.00	120.50	0.00	110.00	0.00	309.50	C
213	101432	232.00	115.00	0.00	110.00	0.00	237.00	C
213	101446	544.00	98.00	0.00	125.00	0.00	517.00	C
213	101486	568.50	114.00	0.00	125.00	0.00	557.50	C
213	101490	750.00	102.00	0.00	125.00	0.00	727.00	C
213	101510	592.50	162.00	0.00	110.00	0.00	644.50	C
213	101528	260.50	88.00	0.00	125.00	0.00	223.50	C
213	101548	660.00	84.00	0.00	110.00	0.00	634.00	C
213	101557	319.00	118.00	0.00	120.00	0.00	317.00	C
213	101579	218.50	122.00	0.00	125.00	0.00	215.50	C
213	101603	192.00	112.00	0.00	110.00	0.00	194.00	C
213	101618	469.50	172.00	0.00	125.00	0.00	516.50	C
213	101653	562.00	127.00	0.00	125.00	0.00	564.00	C
213	101659	327.00	84.00	0.00	110.00	0.00	301.00	C
213	101663	240.00	78.00	0.00	110.00	0.00	208.00	C
213	101670	643.00	162.00	0.00	125.00	0.00	680.00	C
213	101685	179.50	60.50	0.00	125.00	0.00	115.00	C
213	101712	550.50	166.00	0.00	110.00	0.00	606.50	C
213	101749	450.50	96.00	0.00	125.00	0.00	421.50	C
213	101780	742.50	178.00	0.00	125.00	45.50	750.00	C
213	101784	108.00	0.00	0.00	0.00	0.00	108.00	N
213	101796	216.50	124.00	0.00	125.00	0.00	215.50	C
213	101830	51.50	0.00	0.00	0.00	0.00	51.50	N
213	101838	405.50	134.00	0.00	110.00	0.00	429.50	C
213	101871	41.00	89.50	0.00	110.00	0.00	20.50	C
213	101883	121.00	0.00	0.00	0.00	0.00	121.00	N
213	101886	99.00	148.00	0.00	110.00	0.00	137.00	C
213	101897	429.50	128.00	0.00	125.00	0.00	432.50	C
213	101938	612.00	105.00	0.00	125.00	0.00	592.00	C
213	101971	268.00	104.00	0.00	125.00	0.00	247.00	C
213	102001	255.50	156.00	0.00	125.00	0.00	286.50	C
213	102026	151.00	115.00	0.00	110.00	0.00	156.00	C
213	102054	333.00	138.00	0.00	125.00	0.00	346.00	C
213	102082	113.00	130.00	10.00	125.00	0.00	128.00	C
213	102098	187.00	0.00	0.00	120.00	0.00	67.00	C
213	102133	193.00	117.50	0.00	110.00	0.00	200.50	C
213	102160	750.00	120.00	0.00	125.00	0.00	745.00	C
213	102192	750.00	149.50	0.00	125.00	24.50	750.00	C
213	102203	216.00	90.00	0.00	110.00	0.00	196.00	C
213	102216	332.00	100.00	0.00	125.00	0.00	307.00	C
213	102234	604.00	166.00	0.00	125.00	0.00	645.00	C
213	102261	430.50	132.00	0.00	125.00	0.00	437.50	C
213	102291	124.00	94.00	0.00	110.00	0.00	108.00	C
213	102312	160.00	109.50	0.00	125.00	0.00	144.50	C
213	102325	431.50	114.00	0.00	125.00	0.00	420.50	C
213	102362	488.00	110.50	0.00	125.00	0.00	473.50	C
213	102382	584.00	108.00	0.00	125.00	0.00	567.00	C
213	102402	242.00	92.00	0.00	125.00	0.00	209.00	C
213	102434	533.00	116.00	0.00	125.00	0.00	524.00	C
213	102441	195.00	0.00	0.00	110.00	0.00	85.00	C
213	102469	115.50	101.00	0.00	0.00	0.00	216.50	N
213	102500	219.50	122.00	0.00	125.00	0.00	216.50	C
213	102516	463.00	114.00	0.00	110.00	0.00	467.00	C
213	102536	272.50	115.50	0.00	125.00	0.00	263.00	C
213	102541	199.50	100.00	0.00	125.00	0.00	174.50	C
213	102577	558.00	108.00	-108.00	125.00	0.00	433.00	C
213	102612	145.50	74.00	0.00	0.00	0.00	219.50	N
213	102642	24.50	115.50	0.00	125.00	0.00	15.00	C
213	102682	206.50	88.00	0.00	125.00	0.00	169.50	C
213	102706	116.50	0.00	0.00	0.00	0.00	116.50	N
213	102711	215.00	77.00	0.00	125.00	0.00	167.00	C
213	102749	529.00	116.00	0.00	125.00	0.00	520.00	C
213	102770	660.00	112.00	0.00	110.00	2.00	660.00	C
213	102800	750.00	66.00	0.00	125.00	0.00	691.00	C
213	102803	519.00	150.00	0.00	125.00	0.00	544.00	C
213	102837	406.50	100.50	0.00	110.00	0.00	397.00	C
213	102876	334.50	124.00	0.00	125.00	0.00	333.50	C
213	102909	307.50	137.50	0.00	125.00	0.00	320.00	C
213	102950	157.00	176.00	0.00	110.00	0.00	223.00	C
213	102953	221.00	117.50	0.00	125.00	0.00	213.50	C
213	102964	239.50	121.00	0.00	110.00	0.00	250.50	C
213	102991	457.00	174.50	0.00	110.00	0.00	521.50	C
213	103017	372.00	114.00	64.00	125.00	0.00	425.00	C
213	103038	162.50	88.00	0.00	110.00	0.00	140.50	C
213	103047	743.50	168.00	0.00	125.00	36.50	750.00	C
213	103084	111.00	80.00	0.00	125.00	0.00	66.00	C
213	103115	247.00	112.00	0.00	125.00	0.00	234.00	C
213	103122	655.00	108.00	0.00	125.00	0.00	638.00	C
213	103139	94.50	110.00	0.00	125.00	0.00	79.50	C
213	103147	411.50	112.00	0.00	110.00	0.00	413.50	C
213	103172	456.50	102.00	0.00	125.00	0.00	433.50	C
213	103180	211.50	98.00	0.00	110.00	0.00	199.50	C
213	103194	491.00	96.00	0.00	125.00	0.00	462.00	C
213	103218	615.00	102.00	0.00	125.00	0.00	592.00	C
213	103235	190.00	0.00	0.00	125.00	0.00	65.00	C
213	103272	86.00	134.00	0.00	110.00	0.00	110.00	C
213	103298	32.50	0.00	0.00	0.00	0.00	32.50	N
213	103314	617.50	142.00	0.00	125.00	0.00	634.50	C
213	103353	670.50	117.00	0.00	125.00	0.00	662.50	C
213	103382	185.50	106.00	0.00	110.00	0.00	181.50	C
213	103396	541.00	110.00	0.00	125.00	0.00	526.00	C
213	103404	355.50	112.00	0.00	110.00	0.00	357.50	C
213	103417	274.50	102.00	0.00	125.00	0.00	251.50	C
213	103443	418.50	94.00	0.00	125.00	0.00	387.50	C
213	103454	274.00	102.00	0.00	120.00	0.00	256.00	C
213	103470	373.50	112.00	0.00	125.00	0.00	360.50	C
213	103478	358.50	102.00	0.00	125.00	0.00	335.50	C
213	103503	537.50	122.00	0.00	110.00	0.00	549.50	C
213	103530	499.50	166.00	0.00	125.00	0.00	540.50	C
213	103555	230.50	64.00	0.00	110.00	0.00	184.50	C
213	103582	705.00	148.00	0.00	125.00	0.00	728.00	C
213	103605	399.50	152.50	0.00	120.00	0.00	432.00	C
213	103620	341.00	120.00	0.00	110.00	0.00	351.00	C
213	103643	360.00	83.50	0.00	125.00	0.00	318.50	C
213	103670	34.50	104.00	0.00	125.00	0.00	13.50	C
213	103707	121.50	109.00	0.00	110.00	0.00	120.50	C
213	103748	514.00	126.00	0.00	125.00	0.00	515.00	C
213	103773	394.00	102.00	0.00	120.00	0.00	376.00	C
213	103780	103.50	0.00	0.00	0.00	0.00	103.50	N
213	103810	90.50	92.00	0.00	125.00	0.00	57.50	C
213	103815	123.50	100.00	0.00	110.00	0.00	113.50	C
213	103841	750.00	96.00	0.00	125.00	0.00	721.00	C
213	103871	354.00	79.50	0.00	125.00	0.00	308.50	C
213	103881	750.00	0.00	0.00	125.00	0.00	625.00	C
213	103920	407.00	140.00	0.00	110.00	0.00	437.00	C
213	103940	168.50	110.00	0.00	110.00	0.00	168.50	C
213	103973	360.00	110.00	0.00	110.00	0.00	360.00	C
213	103984	102.50	38.00	0.00	0.00	0.00	140.50	N
213	104019	261.00	0.00	0.00	125.00	0.00	136.00	C
213	104034	66.00	115.50	0.00	110.00	0.00	71.50	C
213	104054	463.00	100.00	0.00	125.00	0.00	438.00	C
213	104070	323.50	94.00	0.00	110.00	0.00	307.50	C
213	104086	400.50	114.50	0.00	125.00	0.00	390.00	C
213	104091	239.00	0.00	0.00	110.00	0.00	129.00	C
213	104130	580.00	150.00	0.00	125.00	0.00	605.00	C
213	104157	191.00	116.00	0.00	125.00	0.00	182.00	C
213	104195	750.00	44.00	0.00	125.00	0.00	669.00	C
213	104230	170.50	151.00	0.00	125.00	0.00	196.50	C
213	104252	716.50	164.00	0.00	125.00	5.50	750.00	C
213	104274	271.50	126.00	0.00	110.00	0.00	287.50	C
213	104289	100.50	50.00	0.00	125.00	0.00	25.50	C
213	104320	393.50	100.50	0.00	125.00	0.00	369.00	C
213	104336	254.50	104.00	0.00	110.00	0.00	248.50	C
213	104346	199.00	0.00	0.00	125.00	0.00	74.00	C
213	104383	534.50	124.50	0.00	110.00	0.00	549.00	C
213	104410	434.00	154.00	0.00	120.00	0.00	468.00	C
213	104438	414.00	108.00	0.00	125.00	0.00	397.00	C
213	104453	639.50	108.00	0.00	125.00	0.00	622.50	C
213	104474	353.00	46.00	0.00	125.00	0.00	274.00	C
213	104485	707.50	164.00	0.00	125.00	0.00	746.50	C
213	104499	23.00	0.00	0.00	0.00	0.00	23.00	N
213	104523	416.00	134.00	16.00	110.00	0.00	456.00	C
213	104558	320.50	104.00	0.00	125.00	0.00	299.50	C
213	104567	116.50	108.00	0.00	125.00	0.00	99.50	C
213	104584	52.00	40.00	0.00	0.00	0.00	92.00	N
213	104614	343.50	128.00	0.00	125.00	0.00	346.50	C
213	104643	529.00	140.00	0.00	110.00	0.00	559.00	C
213	104670	429.00	108.00	0.00	125.00	0.00	412.00	C
213	104683	750.00	122.00	0.00	125.00	0.00	747.00	C
213	104708	354.50	112.00	0.00	125.00	0.00	341.50	C
213	104714	461.50	111.00	0.00	125.00	0.00	447.50	C
213	104731	539.50	170.00	0.00	125.00	0.00	584.50	C
213	104749	95.50	0.00	0.00	0.00	0.00	95.50	N
213	104757	392.00	98.00	0.00	125.00	0.00	365.00	C
213	104789	142.00	115.00	0.00	125.00	0.00	132.00	C
213	104829	625.00	170.00	0.00	125.00	0.00	670.00	C
213	104832	275.50	58.00	0.00	125.00	0.00	208.50	C
213	104871	506.50	118.00	0.00	125.00	0.00	499.50	C
213	104882	240.50	106.00	0.00	110.00	0.00	236.50	C
213	104901	442.50	116.00	0.00	110.00	0.00	448.50	C
213	104920	123.50	0.00	0.00	0.00	0.00	123.50	N
213	104955	267.00	116.00	0.00	110.00	0.00	273.00	C
213	104975	242.00	92.00	0.00	125.00	0.00	209.00	C
213	104984	133.00	92.00	0.00	0.00	0.00	225.00	N
213	104995	247.50	102.00	0.00	110.00	0.00	239.50	C
213	105029	501.50	118.00	0.00	110.00	0.00	509.50	C
213	105045	58.00	61.50	0.00	0.00	0.00	119.50	N
213	105064	511.50	88.00	0.00	125.00	0.00	474.50	C
213	105088	147.00	124.00	0.00	120.00	0.00	151.00	C
213	105097	750.00	108.00	0.00	125.00	0.00	733.00	C
213	105125	496.00	125.00	0.00	125.00	0.00	496.00	C
213	105147	543.00	158.00	0.00	125.00	0.00	576.00	C
213	105166	15.00	111.50	0.00	125.00	0.00	1.50	C
213	105175	171.50	114.00	0.00	110.00	0.00	175.50	C
213	105188	90.50	0.00	0.00	0.00	0.00	90.50	N
213	105209	101.00	0.00	0.00	0.00	0.00	101.00	N
213	105243	93.00	0.00	0.00	0.00	0.00	93.00	N
213	105265	573.50	160.00	0.00	110.00	0.00	623.50	C
213	105280	8.50	78.00	0.00	0.00	0.00	86.50	N
213	105286	149.00	102.00	0.00	110.00	0.00	141.00	C
213	105304	103.50	111.50	0.00	125.00	0.00	90.00	C
213	105327	238.00	65.00	0.00	125.00	0.00	178.00	C
213	105352	474.50	98.00	0.00	125.00	0.00	447.50	C
213	105372	562.00	132.00	0.00	125.00	0.00	569.00	C
213	105393	480.00	0.00	0.00	120.00	0.00	360.00	C
213	105420	292.50	100.50	0.00	110.00	0.00	283.00	C
213	105438	304.00	116.00	0.00	110.00	0.00	310.00	C
213	105458	324.50	131.50	0.00	110.00	0.00	346.00	C
213	105476	180.50	0.00	0.00	120.00	0.00	60.50	C
213	105509	194.50	81.50	0.00	110.00	0.00	166.00	C
213	105533	157.00	100.00	0.00	125.00	0.00	132.00	C
213	105544	750.00	130.00	0.00	125.00	5.00	750.00	C
213	105566	481.50	148.00	0.00	125.00	0.00	504.50	C
213	105604	333.50	0.00	0.00	110.00	0.00	223.50	C
213	105615	228.50	127.00	0.00	110.00	0.00	245.50	C
213	105644	743.00	162.00	0.00	125.00	30.00	750.00	C
213	105660	359.00	90.00	0.00	125.00	0.00	324.00	C
213	105685	120.50	110.00	0.00	110.00	0.00	120.50	C
213	105707	323.00	115.50	0.00	125.00	0.00	313.50	C
213	105747	195.50	106.00	0.00	110.00	0.00	191.50	C
213	105776	254.00	114.00	0.00	110.00	0.00	258.00	C
213	105814	124.00	70.00	0.00	125.00	0.00	69.00	C
213	105834	99.00	92.00	0.00	120.00	0.00	71.00	C
213	105859	704.50	146.00	0.00	125.00	0.00	725.50	C
213	105886	206.50	0.00	0.00	125.00	0.00	81.50	C
213	105923	60.00	100.00	0.00	110.00	0.00	50.00	C
213	105939	161.50	78.50	0.00	125.00	0.00	115.00	C
213	105949	571.50	124.50	0.00	110.00	0.00	586.00	C
213	105989	449.00	100.00	0.00	125.00	0.00	424.00	C
213	106028	660.00	0.00	0.00	110.00	0.00	550.00	C
213	106046	520.50	150.00	0.00	125.00	0.00	545.50	C
213	106083	611.00	118.00	0.00	125.00	0.00	604.00	C
213	106105	39.50	84.00	0.00	110.00	0.00	13.50	C
213	106123	627.00	102.00	0.00	125.00	0.00	604.00	C
213	106145	69.50	76.00	0.00	125.00	0.00	20.50	C
213	106166	651.00	155.50	0.00	125.00	0.00	681.50	C
213	106192	250.50	110.00	0.00	110.00	0.00	250.50	C
213	106223	253.50	120.00	0.00	110.00	0.00	263.50	C
213	106244	653.00	172.00	0.00	125.00	0.00	700.00	C
213	106262	195.00	106.00	0.00	110.00	0.00	191.00	C
213	106283	321.50	112.50	0.00	120.00	0.00	314.00	C
213	106289	387.00	130.00	0.00	125.00	0.00	392.00	C
213	106294	572.00	92.00	0.00	125.00	0.00	539.00	C
213	106298	546.50	154.50	0.00	110.00	0.00	591.00	C
213	106313	480.00	106.00	0.00	120.00	0.00	466.00	C
213	106323	644.50	128.00	0.00	125.00	0.00	647.50	C
213	106362	607.50	148.00	0.00	125.00	0.00	630.50	C
213	106378	196.00	108.00	0.00	110.00	0.00	194.00	C
213	106411	168.50	116.00	0.00	125.00	0.00	159.50	C
213	106428	750.00	108.00	0.00	125.00	0.00	733.00	C
213	106431	283.00	156.50	0.00	110.00	0.00	329.50	C
213	106456	721.50	152.00	0.00	125.00	0.00	748.50	C
213	106488	344.50	158.00	0.00	120.00	0.00	382.50	C
213	106507	412.00	116.00	16.00	125.00	0.00	419.00	C
213	106516	67.50	0.00	0.00	0.00	0.00	67.50	N
213	106538	660.00	120.00	0.00	110.00	10.00	660.00	C
213	106552	467.50	109.00	0.00	125.00	0.00	451.50	C
213	106578	363.50	108.00	0.00	125.00	0.00	346.50	C
213	106587	39.50	0.00	0.00	0.00	0.00	39.50	N
213	106591	3.00	28.00	0.00	0.00	0.00	31.00	N
213	106608	750.00	132.50	0.00	125.00	7.50	750.00	C
213	106629	113.00	70.00	0.00	125.00	0.00	58.00	C
213	106659	84.50	106.00	0.00	110.00	0.00	80.50	C
213	106667	6.50	130.00	0.00	125.00	0.00	11.50	C
213	106672	304.50	111.00	0.00	125.00	0.00	290.50	C
213	106683	540.50	88.00	0.00	125.00	0.00	503.50	C
213	106715	191.00	88.00	0.00	125.00	0.00	154.00	C
213	106726	453.50	106.00	0.00	110.00	0.00	449.50	C
213	106738	155.50	88.00	0.00	110.00	0.00	133.50	C
213	106750	285.00	134.00	0.00	120.00	0.00	299.00	C
213	106775	174.00	102.00	0.00	125.00	0.00	151.00	C
213	106806	660.00	159.50	0.00	110.00	49.50	660.00	C
213	106834	660.00	100.00	0.00	110.00	0.00	650.00	C
213	106875	316.00	92.00	0.00	110.00	0.00	298.00	C
213	106886	265.00	127.50	0.00	125.00	0.00	267.50	C
213	106919	650.50	168.00	0.00	125.00	0.00	693.50	C
213	106953	614.00	160.00	0.00	125.00	0.00	649.00	C
213	106962	308.50	98.00	0.00	110.00	0.00	296.50	C
213	106990	140.00	84.00	0.00	0.00	0.00	224.00	N
213	107009	108.00	110.00	96.00	120.00	0.00	194.00	C
213	107037	355.00	102.00	0.00	125.00	0.00	332.00	C
213	107041	341.00	114.00	0.00	125.00	0.00	330.00	C
213	107050	151.00	0.00	0.00	110.00	0.00	41.00	C
213	107076	273.00	118.00	0.00	110.00	0.00	281.00	C
213	107086	592.00	160.00	0.00	125.00	0.00	627.00	C
213	107107	253.50	122.00	0.00	125.00	0.00	250.50	C
213	107135	195.00	114.00	0.00	110.00	0.00	199.00	C
213	107138	115.50	131.00	0.00	120.00	0.00	126.50	C
213	107153	99.50	128.50	0.00	110.00	0.00	118.00	C
213	107170	488.50	106.00	0.00	110.00	0.00	484.50	C
213	107174	529.00	124.00	0.00	125.00	0.00	528.00	C
213	107206	272.50	128.00	0.00	125.00	0.00	275.50	C
213	107228	230.00	92.00	0.00	110.00	0.00	212.00	C
213	107267	127.50	0.00	0.00	0.00	0.00	127.50	N
213	107295	121.50	88.00	0.00	125.00	0.00	84.50	C
213	107314	314.00	104.00	0.00	125.00	0.00	293.00	C
213	107325	286.50	102.50	0.00	125.00	0.00	264.00	C
213	107363	558.00	98.00	0.00	110.00	0.00	546.00	C
213	107391	724.00	158.00	0.00	125.00	7.00	750.00	C
213	107419	352.00	114.00	0.00	125.00	0.00	341.00	C
213	107444	517.50	153.50	0.00	125.00	0.00	546.00	C
213	107463	724.50	160.50	0.00	125.00	10.00	750.00	C
213	107499	236.00	120.00	0.00	110.00	0.00	246.00	C
213	107536	31.00	57.50	0.00	0.00	0.00	88.50	N
213	107554	301.00	110.00	0.00	125.00	0.00	286.00	C
213	107589	18.00	0.00	0.00	0.00	0.00	18.00	N
213	107623	613.50	162.00	0.00	125.00	0.00	650.50	C
213	107661	286.00	130.00	0.00	110.00	0.00	306.00	C
213	107680	205.50	134.00	0.00	125.00	0.00	214.50	C
213	107709	434.00	164.00	0.00	110.00	0.00	488.00	C
213	107740	412.00	131.00	0.00	110.00	0.00	433.00	C
213	107757	0.00	70.00	0.00	0.00	0.00	70.00	N
213	107761	0.00	61.00	0.00	0.00	0.00	61.00	N
214	100444	58.50	132.00	0.00	110.00	0.00	80.50	C
214	100466	409.00	109.50	0.00	125.00	0.00	393.50	C
214	100475	556.00	159.00	0.00	110.00	0.00	605.00	C
214	100478	660.00	166.00	0.00	110.00	56.00	660.00	C
214	100514	276.50	90.00	0.00	110.00	0.00	256.50	C
214	100546	174.50	131.00	0.00	125.00	0.00	180.50	C
214	100549	424.00	126.00	0.00	110.00	0.00	440.00	C
214	100572	364.00	116.00	0.00	125.00	0.00	355.00	C
214	100576	409.00	118.50	0.00	125.00	0.00	402.50	C
214	100604	342.00	72.00	0.00	110.00	0.00	304.00	C
214	100643	281.00	141.00	0.00	125.00	0.00	297.00	C
214	100668	21.50	122.00	0.00	125.00	0.00	18.50	C
214	100691	290.50	102.00	0.00	110.00	0.00	282.50	C
214	100698	245.00	100.00	0.00	125.00	0.00	220.00	C
214	100709	260.50	133.50	0.00	125.00	0.00	269.00	C
214	100748	729.00	118.00	0.00	125.00	0.00	722.00	C
214	100763	544.00	114.00	0.00	125.00	0.00	533.00	C
214	100786	223.50	94.00	0.00	125.00	0.00	192.50	C
214	100805	181.50	110.00	0.00	125.00	0.00	166.50	C
214	100844	193.00	0.00	0.00	125.00	0.00	68.00	C
214	100862	17.00	114.00	0.00	125.00	0.00	6.00	C
214	100897	217.00	102.00	0.00	110.00	0.00	209.00	C
214	100934	494.00	138.00	0.00	125.00	0.00	507.00	C
214	100953	151.50	66.00	0.00	110.00	0.00	107.50	C
214	100992	292.00	106.00	0.00	125.00	0.00	273.00	C
214	101015	171.50	104.00	0.00	110.00	0.00	165.50	C
214	101032	228.50	126.00	0.00	125.00	0.00	229.50	C
214	101073	342.50	104.00	0.00	125.00	0.00	321.50	C
214	101100	505.50	112.50	0.00	110.00	0.00	508.00	C
214	101131	220.50	106.00	0.00	110.00	0.00	216.50	C
214	101151	234.50	122.00	0.00	125.00	0.00	231.50	C
214	101173	581.00	127.50	0.00	125.00	0.00	583.50	C
214	101182	159.00	218.50	0.00	120.00	0.00	257.50	C
214	101218	414.00	118.50	0.00	125.00	0.00	407.50	C
214	101259	342.50	122.00	24.00	125.00	0.00	363.50	C
214	101285	644.00	99.00	0.00	110.00	0.00	633.00	C
214	101314	248.00	102.00	0.00	125.00	0.00	225.00	C
214	101346	500.50	165.00	0.00	125.00	0.00	540.50	C
214	101374	233.50	35.00	0.00	125.00	0.00	143.50	C
214	101387	85.50	118.00	0.00	125.00	0.00	78.50	C
214	101391	14.50	28.00	0.00	0.00	0.00	42.50	N
214	101423	309.50	120.50	0.00	110.00	0.00	320.00	C
214	101432	237.00	110.00	0.00	110.00	0.00	237.00	C
214	101446	517.00	118.00	0.00	125.00	0.00	510.00	C
214	101486	557.50	98.00	0.00	125.00	0.00	530.50	C
214	101490	727.00	0.00	0.00	125.00	0.00	602.00	C
214	101510	644.50	158.00	0.00	110.00	32.50	660.00	C
214	101528	223.50	100.00	0.00	125.00	0.00	198.50	C
214	101548	634.00	0.00	0.00	110.00	0.00	524.00	C
214	101557	317.00	105.50	0.00	120.00	0.00	302.50	C
214	101579	215.50	123.00	0.00	125.00	0.00	213.50	C
214	101603	194.00	107.00	0.00	110.00	0.00	191.00	C
214	101618	516.50	155.50	0.00	125.00	0.00	547.00	C
214	101653	564.00	0.00	0.00	125.00	0.00	439.00	C
214	101659	301.00	66.00	0.00	110.00	0.00	257.00	C
214	101663	208.00	82.00	0.00	110.00	0.00	180.00	C
214	101670	680.00	0.00	0.00	125.00	0.00	555.00	C
214	101685	115.00	43.00	0.00	125.00	0.00	33.00	C
214	101712	606.50	168.00	0.00	110.00	4.50	660.00	C
214	101749	421.50	100.00	0.00	125.00	0.00	396.50	C
214	101780	750.00	174.00	0.00	125.00	49.00	750.00	C
214	101784	108.00	132.00	60.00	120.00	0.00	180.00	C
214	101796	215.50	0.00	0.00	125.00	0.00	90.50	C
214	101830	51.50	82.00	0.00	0.00	0.00	133.50	N
214	101838	429.50	106.00	0.00	110.00	0.00	425.50	C
214	101871	20.50	108.00	0.00	110.00	0.00	18.50	C
214	101883	121.00	0.00	0.00	0.00	0.00	121.00	N
214	101886	137.00	58.50	0.00	110.00	0.00	85.50	C
214	101897	432.50	140.00	0.00	125.00	0.00	447.50	C
214	101938	592.00	126.00	0.00	125.00	0.00	593.00	C
214	101971	247.00	111.00	0.00	125.00	0.00	233.00	C
214	102001	286.50	114.00	0.00	125.00	0.00	275.50	C
214	102026	156.00	126.00	0.00	110.00	0.00	172.00	C
214	102054	346.00	136.00	0.00	125.00	0.00	357.00	C
214	102082	128.00	110.00	0.00	125.00	0.00	113.00	C
214	102098	67.00	214.50	0.00	120.00	0.00	161.50	C
214	102133	200.50	118.00	0.00	110.00	0.00	208.50	C
214	102160	745.00	111.50	0.00	125.00	0.00	731.50	C
214	102192	750.00	158.00	0.00	125.00	33.00	750.00	C
214	102203	196.00	96.00	0.00	110.00	0.00	182.00	C
214	102216	307.00	122.00	0.00	125.00	0.00	304.00	C
214	102234	645.00	0.00	0.00	125.00	0.00	520.00	C
214	102261	437.50	0.00	0.00	125.00	0.00	312.50	C
214	102291	108.00	106.00	0.00	110.00	0.00	104.00	C
214	102312	144.50	118.00	0.00	125.00	0.00	137.50	C
214	102325	420.50	0.00	0.00	125.00	0.00	295.50	C
214	102362	473.50	120.00	0.00	125.00	0.00	468.50	C
214	102382	567.00	108.00	0.00	125.00	0.00	550.00	C
214	102402	209.00	96.00	0.00	125.00	0.00	180.00	C
214	102434	524.00	0.00	0.00	125.00	0.00	399.00	C
214	102441	85.00	72.00	10.00	110.00	0.00	57.00	C
214	102469	216.50	0.00	0.00	0.00	0.00	216.50	N
214	102500	216.50	122.00	0.00	125.00	0.00	213.50	C
214	102516	467.00	143.00	0.00	110.00	0.00	500.00	C
214	102536	263.00	102.00	0.00	125.00	0.00	240.00	C
214	102541	174.50	122.00	0.00	125.00	0.00	171.50	C
214	102577	433.00	131.00	0.00	125.00	0.00	439.00	C
214	102612	219.50	0.00	0.00	0.00	0.00	219.50	N
214	102642	15.00	82.00	0.00	0.00	0.00	97.00	N
214	102682	169.50	126.00	0.00	125.00	0.00	170.50	C
214	102706	116.50	0.00	0.00	0.00	0.00	116.50	N
214	102711	167.00	104.00	0.00	125.00	0.00	146.00	C
214	102749	520.00	138.00	0.00	125.00	0.00	533.00	C
214	102770	660.00	117.00	0.00	110.00	7.00	660.00	C
214	102800	691.00	0.00	0.00	125.00	0.00	566.00	C
214	102803	544.00	0.00	0.00	125.00	0.00	419.00	C
214	102837	397.00	108.00	72.00	110.00	0.00	467.00	C
214	102876	333.50	0.00	0.00	125.00	0.00	208.50	C
214	102909	320.00	130.00	0.00	125.00	0.00	325.00	C
214	102950	223.00	88.00	0.00	110.00	0.00	201.00	C
214	102953	213.50	0.00	0.00	125.00	0.00	88.50	C
214	102964	250.50	116.00	0.00	110.00	0.00	256.50	C
214	102991	521.50	152.00	0.00	110.00	0.00	563.50	C
214	103017	425.00	0.00	0.00	125.00	0.00	300.00	C
214	103038	140.50	92.00	0.00	110.00	0.00	122.50	C
214	103047	750.00	170.00	0.00	125.00	45.00	750.00	C
214	103084	66.00	134.00	0.00	125.00	0.00	75.00	C
214	103115	234.00	140.00	0.00	125.00	0.00	249.00	C
214	103122	638.00	114.00	0.00	125.00	0.00	627.00	C
214	103139	79.50	85.50	0.00	125.00	0.00	40.00	C
214	103147	413.50	118.00	0.00	110.00	0.00	421.50	C
214	103172	433.50	124.00	0.00	125.00	0.00	432.50	C
214	103180	199.50	119.50	0.00	110.00	0.00	209.00	C
214	103194	462.00	118.00	0.00	125.00	0.00	455.00	C
214	103218	592.00	0.00	0.00	125.00	0.00	467.00	C
214	103235	65.00	126.00	0.00	125.00	0.00	66.00	C
214	103272	110.00	94.00	0.00	110.00	0.00	94.00	C
214	103298	32.50	69.00	0.00	0.00	0.00	101.50	N
214	103314	634.50	162.00	0.00	125.00	0.00	671.50	C
214	103353	662.50	131.00	0.00	125.00	0.00	668.50	C
214	103382	181.50	122.50	0.00	110.00	0.00	194.00	C
214	103396	526.00	118.00	40.00	125.00	0.00	559.00	C
214	103404	357.50	110.00	0.00	110.00	0.00	357.50	C
214	103417	251.50	130.00	0.00	125.00	0.00	256.50	C
214	103443	387.50	118.00	0.00	125.00	0.00	380.50	C
214	103454	256.00	121.00	0.00	120.00	0.00	257.00	C
214	103470	360.50	118.00	0.00	125.00	0.00	353.50	C
214	103478	335.50	116.00	0.00	125.00	0.00	326.50	C
214	103503	549.50	126.00	0.00	110.00	0.00	565.50	C
214	103530	540.50	170.00	0.00	125.00	0.00	585.50	C
214	103555	184.50	96.50	0.00	110.00	0.00	171.00	C
214	103582	728.00	164.00	0.00	125.00	17.00	750.00	C
214	103605	432.00	172.00	0.00	120.00	4.00	480.00	C
214	103620	351.00	133.00	0.00	110.00	0.00	374.00	C
214	103643	318.50	73.00	0.00	125.00	0.00	266.50	C
214	103670	13.50	0.00	0.00	0.00	0.00	13.50	N
214	103707	120.50	106.00	0.00	110.00	0.00	116.50	C
214	103748	515.00	116.00	0.00	125.00	0.00	506.00	C
214	103773	376.00	110.00	0.00	120.00	0.00	366.00	C
214	103780	103.50	0.00	0.00	0.00	0.00	103.50	N
214	103810	57.50	92.00	0.00	125.00	0.00	24.50	C
214	103815	113.50	72.00	0.00	110.00	0.00	75.50	C
214	103841	721.00	124.00	0.00	125.00	0.00	720.00	C
214	103871	308.50	103.50	0.00	125.00	0.00	287.00	C
214	103881	625.00	48.00	0.00	125.00	0.00	548.00	C
214	103920	437.00	100.00	0.00	110.00	0.00	427.00	C
214	103940	168.50	140.00	0.00	110.00	0.00	198.50	C
214	103973	360.00	112.50	0.00	110.00	0.00	362.50	C
214	103984	140.50	74.00	0.00	0.00	0.00	214.50	N
214	104019	136.00	168.50	0.00	125.00	0.00	179.50	C
214	104034	71.50	153.00	0.00	110.00	0.00	114.50	C
214	104054	438.00	121.50	0.00	125.00	0.00	434.50	C
214	104070	307.50	122.00	0.00	110.00	0.00	319.50	C
214	104086	390.00	138.00	0.00	125.00	0.00	403.00	C
214	104091	129.00	126.00	0.00	110.00	0.00	145.00	C
214	104130	605.00	158.50	0.00	125.00	0.00	638.50	C
214	104157	182.00	123.00	0.00	125.00	0.00	180.00	C
214	104195	669.00	0.00	0.00	125.00	0.00	544.00	C
214	104230	196.50	134.00	0.00	125.00	0.00	205.50	C
214	104252	750.00	166.00	0.00	125.00	41.00	750.00	C
214	104274	287.50	128.50	0.00	110.00	0.00	306.00	C
214	104289	25.50	0.00	0.00	0.00	0.00	25.50	N
214	104320	369.00	134.00	0.00	125.00	0.00	378.00	C
214	104336	248.50	148.50	0.00	110.00	0.00	287.00	C
214	104346	74.00	0.00	0.00	0.00	0.00	74.00	N
214	104383	549.00	113.50	0.00	110.00	0.00	552.50	C
214	104410	468.00	156.00	0.00	120.00	24.00	480.00	C
214	104438	397.00	128.00	0.00	125.00	0.00	400.00	C
214	104453	622.50	120.00	0.00	125.00	0.00	617.50	C
214	104474	274.00	0.00	0.00	125.00	0.00	149.00	C
214	104485	746.50	178.00	0.00	125.00	49.50	750.00	C
214	104499	23.00	209.50	0.00	125.00	0.00	107.50	C
214	104523	456.00	110.50	0.00	110.00	0.00	456.50	C
214	104558	299.50	114.00	0.00	125.00	0.00	288.50	C
214	104567	99.50	83.50	0.00	125.00	0.00	58.00	C
214	104584	92.00	45.50	0.00	0.00	0.00	137.50	N
214	104614	346.50	98.00	0.00	125.00	0.00	319.50	C
214	104643	559.00	154.00	0.00	110.00	0.00	603.00	C
214	104670	412.00	106.00	-106.00	125.00	0.00	287.00	C
214	104683	747.00	118.00	0.00	125.00	0.00	740.00	C
214	104708	341.50	96.00	0.00	125.00	0.00	312.50	C
214	104714	447.50	136.50	0.00	125.00	0.00	459.00	C
214	104731	584.50	156.00	0.00	125.00	0.00	615.50	C
214	104749	95.50	0.00	0.00	0.00	0.00	95.50	N
214	104757	365.00	0.00	0.00	125.00	0.00	240.00	C
214	104789	132.00	86.00	0.00	125.00	0.00	93.00	C
214	104829	670.00	0.00	0.00	125.00	0.00	545.00	C
214	104832	208.50	0.00	0.00	125.00	0.00	83.50	C
214	104871	499.50	136.00	0.00	125.00	0.00	510.50	C
214	104882	236.50	90.00	0.00	110.00	0.00	216.50	C
214	104901	448.50	128.00	0.00	110.00	0.00	466.50	C
214	104920	123.50	116.00	0.00	0.00	0.00	239.50	N
214	104955	273.00	112.00	0.00	110.00	0.00	275.00	C
214	104975	209.00	110.00	0.00	125.00	0.00	194.00	C
214	104984	225.00	0.00	0.00	0.00	0.00	225.00	N
214	104995	239.50	96.50	0.00	110.00	0.00	226.00	C
214	105029	509.50	138.00	0.00	110.00	0.00	537.50	C
214	105045	119.50	0.00	0.00	0.00	0.00	119.50	N
214	105064	474.50	0.00	0.00	125.00	0.00	349.50	C
214	105088	151.00	0.00	0.00	120.00	0.00	31.00	C
214	105097	733.00	124.00	0.00	125.00	0.00	732.00	C
214	105125	496.00	102.00	0.00	125.00	0.00	473.00	C
214	105147	576.00	160.00	0.00	125.00	0.00	611.00	C
214	105166	1.50	116.50	0.00	0.00	0.00	118.00	N
214	105175	175.50	84.00	0.00	110.00	0.00	149.50	C
214	105188	90.50	0.00	0.00	0.00	0.00	90.50	N
214	105209	101.00	0.00	0.00	0.00	0.00	101.00	N
214	105243	93.00	118.00	0.00	110.00	0.00	101.00	C
214	105265	623.50	182.00	0.00	110.00	35.50	660.00	C
214	105280	86.50	86.00	0.00	125.00	0.00	47.50	C
214	105286	141.00	88.00	0.00	110.00	0.00	119.00	C
214	105304	90.00	0.00	0.00	0.00	0.00	90.00	N
214	105327	178.00	103.50	0.00	125.00	0.00	156.50	C
214	105352	447.50	116.00	0.00	125.00	0.00	438.50	C
214	105372	569.00	126.00	0.00	125.00	0.00	570.00	C
214	105393	360.00	214.00	0.00	120.00	0.00	454.00	C
214	105420	283.00	104.00	0.00	110.00	0.00	277.00	C
214	105438	310.00	106.00	0.00	110.00	0.00	306.00	C
214	105458	346.00	0.00	0.00	110.00	0.00	236.00	C
214	105476	60.50	230.00	0.00	120.00	0.00	170.50	C
214	105509	166.00	100.00	0.00	110.00	0.00	156.00	C
214	105533	132.00	0.00	0.00	125.00	0.00	7.00	C
214	105544	750.00	98.00	0.00	125.00	0.00	723.00	C
214	105566	504.50	0.00	0.00	125.00	0.00	379.50	C
214	105604	223.50	103.00	0.00	110.00	0.00	216.50	C
214	105615	245.50	100.00	0.00	110.00	0.00	235.50	C
214	105644	750.00	150.00	0.00	125.00	25.00	750.00	C
214	105660	324.00	102.00	0.00	125.00	0.00	301.00	C
214	105685	120.50	0.00	0.00	110.00	0.00	10.50	C
214	105707	313.50	96.00	0.00	125.00	0.00	284.50	C
214	105747	191.50	0.00	0.00	110.00	0.00	81.50	C
214	105776	258.00	149.00	0.00	110.00	0.00	297.00	C
214	105814	69.00	0.00	0.00	0.00	0.00	69.00	N
214	105834	71.00	124.00	0.00	120.00	0.00	75.00	C
214	105859	725.50	160.00	0.00	125.00	10.50	750.00	C
214	105886	81.50	0.00	0.00	0.00	0.00	81.50	N
214	105923	50.00	130.00	0.00	110.00	0.00	70.00	C
214	105939	115.00	124.00	0.00	125.00	0.00	114.00	C
214	105949	586.00	111.50	0.00	110.00	0.00	587.50	C
214	105989	424.00	118.00	0.00	125.00	0.00	417.00	C
214	106028	550.00	122.00	0.00	110.00	0.00	562.00	C
214	106046	545.50	148.50	0.00	125.00	0.00	569.00	C
214	106083	604.00	124.00	0.00	125.00	0.00	603.00	C
214	106105	13.50	90.50	0.00	0.00	0.00	104.00	N
214	106123	604.00	132.00	0.00	125.00	0.00	611.00	C
214	106145	20.50	136.00	0.00	125.00	0.00	31.50	C
214	106166	681.50	160.00	0.00	125.00	0.00	716.50	C
214	106192	250.50	128.00	0.00	110.00	0.00	268.50	C
214	106223	263.50	124.00	0.00	110.00	0.00	277.50	C
214	106244	700.00	158.00	0.00	125.00	0.00	733.00	C
214	106262	191.00	106.00	0.00	110.00	0.00	187.00	C
214	106283	314.00	128.00	0.00	120.00	0.00	322.00	C
214	106289	392.00	138.00	0.00	125.00	0.00	405.00	C
214	106294	539.00	141.00	0.00	125.00	0.00	555.00	C
214	106298	591.00	172.00	0.00	110.00	0.00	653.00	C
214	106313	466.00	96.00	0.00	120.00	0.00	442.00	C
214	106323	647.50	110.00	0.00	125.00	0.00	632.50	C
214	106362	630.50	152.00	0.00	125.00	0.00	657.50	C
214	106378	194.00	107.50	0.00	110.00	0.00	191.50	C
214	106411	159.50	120.00	0.00	125.00	0.00	154.50	C
214	106428	733.00	0.00	0.00	125.00	0.00	608.00	C
214	106431	329.50	110.00	0.00	110.00	0.00	329.50	C
214	106456	748.50	148.00	0.00	125.00	21.50	750.00	C
214	106488	382.50	152.00	0.00	120.00	0.00	414.50	C
214	106507	419.00	90.00	0.00	125.00	0.00	384.00	C
214	106516	67.50	0.00	0.00	0.00	0.00	67.50	N
214	106538	660.00	100.00	0.00	110.00	0.00	650.00	C
214	106552	451.50	111.00	0.00	125.00	0.00	437.50	C
214	106578	346.50	123.50	0.00	125.00	0.00	345.00	C
214	106587	39.50	82.00	0.00	0.00	0.00	121.50	N
214	106591	31.00	0.00	0.00	0.00	0.00	31.00	N
214	106608	750.00	110.00	0.00	125.00	0.00	735.00	C
214	106629	58.00	126.00	0.00	125.00	0.00	59.00	C
214	106659	80.50	92.00	0.00	110.00	0.00	62.50	C
214	106667	11.50	86.00	0.00	0.00	0.00	97.50	N
214	106672	290.50	128.00	0.00	125.00	0.00	293.50	C
214	106683	503.50	94.00	0.00	125.00	0.00	472.50	C
214	106715	154.00	106.00	0.00	125.00	0.00	135.00	C
214	106726	449.50	132.00	0.00	110.00	0.00	471.50	C
214	106738	133.50	91.00	0.00	110.00	0.00	114.50	C
214	106750	299.00	128.00	0.00	120.00	0.00	307.00	C
214	106775	151.00	116.00	0.00	125.00	0.00	142.00	C
214	106806	660.00	166.00	0.00	110.00	56.00	660.00	C
214	106834	650.00	102.00	0.00	110.00	0.00	642.00	C
214	106875	298.00	120.00	0.00	110.00	0.00	308.00	C
214	106886	267.50	114.00	0.00	125.00	0.00	256.50	C
214	106919	693.50	158.00	0.00	125.00	0.00	726.50	C
214	106953	649.00	156.00	0.00	125.00	0.00	680.00	C
214	106962	296.50	82.00	0.00	110.00	0.00	268.50	C
214	106990	224.00	0.00	0.00	0.00	0.00	224.00	N
214	107009	194.00	108.00	0.00	120.00	0.00	182.00	C
214	107037	332.00	112.50	0.00	125.00	0.00	319.50	C
214	107041	330.00	121.50	0.00	125.00	0.00	326.50	C
214	107050	41.00	0.00	0.00	0.00	0.00	41.00	N
214	107076	281.00	116.00	0.00	110.00	0.00	287.00	C
214	107086	627.00	124.50	0.00	125.00	0.00	626.50	C
214	107107	250.50	112.50	0.00	125.00	0.00	238.00	C
214	107135	199.00	65.50	0.00	110.00	0.00	154.50	C
214	107138	126.50	118.00	80.00	120.00	0.00	204.50	C
214	107153	118.00	0.00	0.00	110.00	0.00	8.00	C
214	107170	484.50	146.50	0.00	110.00	0.00	521.00	C
214	107174	528.00	96.00	0.00	125.00	0.00	499.00	C
214	107206	275.50	120.00	0.00	125.00	0.00	270.50	C
214	107228	212.00	116.00	0.00	110.00	0.00	218.00	C
214	107267	127.50	118.00	0.00	120.00	0.00	125.50	C
214	107295	84.50	90.00	0.00	125.00	0.00	49.50	C
214	107314	293.00	146.00	0.00	125.00	0.00	314.00	C
214	107325	264.00	97.50	0.00	125.00	0.00	236.50	C
214	107363	546.00	116.00	0.00	110.00	0.00	552.00	C
214	107391	750.00	174.00	0.00	125.00	49.00	750.00	C
214	107419	341.00	0.00	0.00	125.00	0.00	216.00	C
214	107444	546.00	0.00	0.00	125.00	0.00	421.00	C
214	107463	750.00	156.50	0.00	125.00	31.50	750.00	C
214	107499	246.00	104.00	0.00	110.00	0.00	240.00	C
214	107536	88.50	90.00	0.00	125.00	0.00	53.50	C
214	107554	286.00	128.00	0.00	125.00	0.00	289.00	C
214	107589	18.00	0.00	0.00	0.00	0.00	18.00	N
214	107623	650.50	148.00	0.00	125.00	0.00	673.50	C
214	107661	306.00	112.00	0.00	110.00	0.00	308.00	C
214	107680	214.50	104.00	0.00	125.00	0.00	193.50	C
214	107709	488.00	166.00	0.00	110.00	0.00	544.00	C
214	107740	433.00	132.00	0.00	110.00	0.00	455.00	C
214	107757	70.00	126.00	0.00	0.00	0.00	196.00	N
214	107761	61.00	128.00	0.00	0.00	0.00	189.00	N
214	107799	0.00	58.50	0.00	0.00	0.00	58.50	N
214	107824	0.00	80.50	0.00	0.00	0.00	80.50	N
214	107838	0.00	100.00	0.00	0.00	0.00	100.00	N
215	100444	80.50	0.00	0.00	0.00	0.00	80.50	N
215	100466	393.50	131.00	0.00	125.00	0.00	399.50	C
215	100475	605.00	174.00	0.00	110.00	9.00	660.00	C
215	100478	660.00	181.00	0.00	110.00	71.00	660.00	C
215	100514	256.50	146.00	0.00	110.00	0.00	292.50	C
215	100546	180.50	135.50	0.00	125.00	0.00	191.00	C
215	100549	440.00	114.00	0.00	110.00	0.00	444.00	C
215	100572	355.00	127.00	112.00	125.00	0.00	469.00	C
215	100576	402.50	116.00	0.00	125.00	0.00	393.50	C
215	100604	304.00	180.00	0.00	110.00	0.00	374.00	C
215	100643	297.00	132.00	0.00	125.00	0.00	304.00	C
215	100668	18.50	143.00	0.00	125.00	0.00	36.50	C
215	100691	282.50	121.00	0.00	110.00	0.00	293.50	C
215	100698	220.00	112.00	0.00	125.00	0.00	207.00	C
215	100709	269.00	101.50	0.00	125.00	0.00	245.50	C
215	100748	722.00	126.00	-126.00	125.00	0.00	597.00	C
215	100763	533.00	138.00	0.00	125.00	0.00	546.00	C
215	100786	192.50	168.00	0.00	125.00	0.00	235.50	C
215	100805	166.50	64.00	0.00	125.00	0.00	105.50	C
215	100844	68.00	232.50	0.00	125.00	0.00	175.50	C
215	100862	6.00	110.00	0.00	0.00	0.00	116.00	N
215	100897	209.00	107.00	0.00	110.00	0.00	206.00	C
215	100934	507.00	112.00	0.00	125.00	0.00	494.00	C
215	100953	107.50	112.50	0.00	110.00	0.00	110.00	C
215	100992	273.00	0.00	0.00	125.00	0.00	148.00	C
215	101015	165.50	152.00	0.00	110.00	0.00	207.50	C
215	101032	229.50	152.00	0.00	125.00	0.00	256.50	C
215	101073	321.50	134.00	0.00	125.00	0.00	330.50	C
215	101100	508.00	137.50	0.00	110.00	0.00	535.50	C
215	101131	216.50	150.00	0.00	110.00	0.00	256.50	C
215	101151	231.50	142.00	0.00	125.00	0.00	248.50	C
215	101173	583.50	134.00	0.00	125.00	0.00	592.50	C
215	101182	257.50	144.50	0.00	120.00	0.00	282.00	C
215	101218	407.50	134.50	0.00	125.00	0.00	417.00	C
215	101259	363.50	93.50	0.00	125.00	0.00	332.00	C
215	101285	633.00	148.00	0.00	110.00	11.00	660.00	C
215	101314	225.00	143.50	0.00	125.00	0.00	243.50	C
215	101346	540.50	176.00	0.00	125.00	0.00	591.50	C
215	101374	143.50	221.00	0.00	125.00	0.00	239.50	C
215	101387	78.50	146.50	0.00	125.00	0.00	100.00	C
215	101391	42.50	0.00	0.00	0.00	0.00	42.50	N
215	101423	320.00	130.00	0.00	110.00	0.00	340.00	C
215	101432	237.00	94.00	112.00	110.00	0.00	333.00	C
215	101446	510.00	142.00	0.00	125.00	0.00	527.00	C
215	101486	530.50	126.00	0.00	125.00	0.00	531.50	C
215	101490	602.00	246.00	0.00	125.00	0.00	723.00	C
215	101510	660.00	168.00	0.00	110.00	58.00	660.00	C
215	101528	198.50	110.00	0.00	125.00	0.00	183.50	C
215	101548	524.00	0.00	0.00	110.00	0.00	414.00	C
215	101557	302.50	121.50	0.00	120.00	0.00	304.00	C
215	101579	213.50	137.50	0.00	125.00	0.00	226.00	C
215	101603	191.00	124.00	0.00	110.00	0.00	205.00	C
215	101618	547.00	180.00	0.00	125.00	0.00	602.00	C
215	101653	439.00	228.00	0.00	125.00	0.00	542.00	C
215	101659	257.00	153.50	0.00	110.00	0.00	300.50	C
215	101663	180.00	118.50	0.00	110.00	0.00	188.50	C
215	101670	555.00	331.50	0.00	125.00	11.50	750.00	C
215	101685	33.00	46.50	0.00	0.00	0.00	79.50	N
215	101712	660.00	178.00	0.00	110.00	68.00	660.00	C
215	101749	396.50	0.00	0.00	125.00	0.00	271.50	C
215	101780	750.00	186.50	-8.00	125.00	53.50	750.00	C
215	101784	180.00	0.00	0.00	120.00	0.00	60.00	C
215	101796	90.50	246.00	0.00	125.00	0.00	211.50	C
215	101830	133.50	0.00	0.00	0.00	0.00	133.50	N
215	101838	425.50	146.00	0.00	110.00	0.00	461.50	C
215	101871	18.50	130.00	0.00	110.00	0.00	38.50	C
215	101883	121.00	56.00	0.00	125.00	0.00	52.00	C
215	101886	85.50	156.00	0.00	110.00	0.00	131.50	C
215	101897	447.50	144.00	0.00	125.00	0.00	466.50	C
215	101938	593.00	146.50	0.00	125.00	0.00	614.50	C
215	101971	233.00	144.00	0.00	125.00	0.00	252.00	C
215	102001	275.50	84.00	0.00	125.00	0.00	234.50	C
215	102026	172.00	110.00	0.00	110.00	0.00	172.00	C
215	102054	357.00	102.00	0.00	125.00	0.00	334.00	C
215	102082	113.00	123.50	0.00	125.00	0.00	111.50	C
215	102098	161.50	138.00	0.00	120.00	0.00	179.50	C
215	102133	208.50	138.00	0.00	110.00	0.00	236.50	C
215	102160	731.50	130.00	0.00	125.00	0.00	736.50	C
215	102192	750.00	178.50	0.00	125.00	53.50	750.00	C
215	102203	182.00	92.00	0.00	110.00	0.00	164.00	C
215	102216	304.00	45.00	0.00	125.00	0.00	224.00	C
215	102234	520.00	327.00	0.00	125.00	0.00	722.00	C
215	102261	312.50	256.50	0.00	125.00	0.00	444.00	C
215	102291	104.00	78.00	0.00	110.00	0.00	72.00	C
215	102312	137.50	138.00	0.00	125.00	0.00	150.50	C
215	102325	295.50	254.00	0.00	125.00	0.00	424.50	C
215	102362	468.50	124.00	0.00	125.00	0.00	467.50	C
215	102382	550.00	132.00	0.00	125.00	0.00	557.00	C
215	102402	180.00	122.00	0.00	125.00	0.00	177.00	C
215	102434	399.00	242.00	0.00	125.00	0.00	516.00	C
215	102441	57.00	124.00	0.00	110.00	0.00	71.00	C
215	102469	216.50	0.00	0.00	0.00	0.00	216.50	N
215	102500	213.50	126.00	0.00	125.00	0.00	214.50	C
215	102516	500.00	122.00	0.00	110.00	0.00	512.00	C
215	102536	240.00	124.00	0.00	125.00	0.00	239.00	C
215	102541	171.50	122.00	0.00	125.00	0.00	168.50	C
215	102577	439.00	129.00	-129.00	125.00	0.00	314.00	C
215	102612	219.50	138.00	0.00	125.00	0.00	232.50	C
215	102642	97.00	120.00	0.00	125.00	0.00	92.00	C
215	102682	170.50	150.00	0.00	125.00	0.00	195.50	C
215	102706	116.50	30.00	0.00	0.00	0.00	146.50	N
215	102711	146.00	137.00	0.00	125.00	0.00	158.00	C
215	102749	533.00	152.00	0.00	125.00	0.00	560.00	C
215	102770	660.00	132.00	0.00	110.00	22.00	660.00	C
215	102800	566.00	32.00	0.00	125.00	0.00	473.00	C
215	102803	419.00	346.00	0.00	125.00	0.00	640.00	C
215	102837	467.00	138.00	0.00	110.00	0.00	495.00	C
215	102876	208.50	240.50	0.00	125.00	0.00	324.00	C
215	102909	325.00	117.50	0.00	125.00	0.00	317.50	C
215	102950	201.00	98.00	0.00	110.00	0.00	189.00	C
215	102953	88.50	166.50	0.00	125.00	0.00	130.00	C
215	102964	256.50	132.00	0.00	110.00	0.00	278.50	C
215	102991	563.50	177.50	0.00	110.00	0.00	631.00	C
215	103017	300.00	114.00	0.00	125.00	0.00	289.00	C
215	103038	122.50	0.00	0.00	110.00	0.00	12.50	C
215	103047	750.00	186.00	0.00	125.00	61.00	750.00	C
215	103084	75.00	103.00	0.00	125.00	0.00	53.00	C
215	103115	249.00	146.00	0.00	125.00	0.00	270.00	C
215	103122	627.00	130.00	0.00	125.00	0.00	632.00	C
215	103139	40.00	106.00	0.00	125.00	0.00	21.00	C
215	103147	421.50	126.00	0.00	110.00	0.00	437.50	C
215	103172	432.50	57.00	0.00	125.00	0.00	364.50	C
215	103180	209.00	166.00	0.00	110.00	0.00	265.00	C
215	103194	455.00	126.00	0.00	125.00	0.00	456.00	C
215	103218	467.00	258.00	40.00	125.00	0.00	640.00	C
215	103235	66.00	98.00	0.00	125.00	0.00	39.00	C
215	103272	94.00	70.00	0.00	110.00	0.00	54.00	C
215	103298	101.50	247.00	0.00	125.00	0.00	223.50	C
215	103314	671.50	188.50	0.00	125.00	0.00	735.00	C
215	103353	668.50	140.00	0.00	125.00	0.00	683.50	C
215	103382	194.00	152.00	0.00	110.00	0.00	236.00	C
215	103396	559.00	132.00	0.00	125.00	0.00	566.00	C
215	103404	357.50	140.00	0.00	110.00	0.00	387.50	C
215	103417	256.50	126.00	0.00	125.00	0.00	257.50	C
215	103443	380.50	131.00	0.00	125.00	0.00	386.50	C
215	103454	257.00	154.00	0.00	120.00	0.00	291.00	C
215	103470	353.50	114.00	0.00	125.00	0.00	342.50	C
215	103478	326.50	134.00	0.00	125.00	0.00	335.50	C
215	103503	565.50	152.00	0.00	110.00	0.00	607.50	C
215	103530	585.50	173.50	0.00	125.00	0.00	634.00	C
215	103555	171.00	164.00	0.00	110.00	0.00	225.00	C
215	103582	750.00	168.00	0.00	125.00	43.00	750.00	C
215	103605	480.00	162.00	0.00	120.00	42.00	480.00	C
215	103620	374.00	156.00	0.00	110.00	0.00	420.00	C
215	103643	266.50	100.00	0.00	125.00	0.00	241.50	C
215	103670	13.50	0.00	0.00	0.00	0.00	13.50	N
215	103707	116.50	128.50	0.00	110.00	0.00	135.00	C
215	103748	506.00	0.00	0.00	125.00	0.00	381.00	C
215	103773	366.00	128.00	0.00	120.00	0.00	374.00	C
215	103780	103.50	0.00	0.00	0.00	0.00	103.50	N
215	103810	24.50	99.00	0.00	0.00	0.00	123.50	N
215	103815	75.50	140.00	0.00	110.00	0.00	105.50	C
215	103841	720.00	134.00	0.00	125.00	0.00	729.00	C
215	103871	287.00	128.00	0.00	125.00	0.00	290.00	C
215	103881	548.00	78.50	80.00	125.00	0.00	581.50	C
215	103920	427.00	88.00	0.00	110.00	0.00	405.00	C
215	103940	198.50	144.00	0.00	110.00	0.00	232.50	C
215	103973	362.50	132.00	0.00	110.00	0.00	384.50	C
215	103984	214.50	0.00	0.00	0.00	0.00	214.50	N
215	104019	179.50	0.00	0.00	125.00	0.00	54.50	C
215	104034	114.50	70.00	0.00	110.00	0.00	74.50	C
215	104054	434.50	140.00	0.00	125.00	0.00	449.50	C
215	104070	319.50	152.00	0.00	110.00	0.00	361.50	C
215	104086	403.00	128.00	0.00	125.00	0.00	406.00	C
215	104091	145.00	122.00	0.00	110.00	0.00	157.00	C
215	104130	638.50	0.00	0.00	125.00	0.00	513.50	C
215	104157	180.00	132.50	0.00	125.00	0.00	187.50	C
215	104195	544.00	204.50	0.00	125.00	0.00	623.50	C
215	104230	205.50	90.00	60.00	125.00	0.00	230.50	C
215	104252	750.00	166.00	0.00	125.00	41.00	750.00	C
215	104274	306.00	117.50	0.00	110.00	0.00	313.50	C
215	104289	25.50	0.00	0.00	0.00	0.00	25.50	N
215	104320	378.00	125.00	0.00	125.00	0.00	378.00	C
215	104336	287.00	148.50	0.00	110.00	0.00	325.50	C
215	104346	74.00	0.00	0.00	0.00	0.00	74.00	N
215	104383	552.50	136.00	0.00	110.00	0.00	578.50	C
215	104410	480.00	183.50	0.00	120.00	63.50	480.00	C
215	104438	400.00	159.50	0.00	125.00	0.00	434.50	C
215	104453	617.50	133.50	0.00	125.00	0.00	626.00	C
215	104474	149.00	226.50	0.00	125.00	0.00	250.50	C
215	104485	750.00	178.00	0.00	125.00	53.00	750.00	C
215	104499	107.50	114.00	0.00	125.00	0.00	96.50	C
215	104523	456.50	134.00	0.00	110.00	0.00	480.50	C
215	104558	288.50	144.00	0.00	125.00	0.00	307.50	C
215	104567	58.00	120.00	0.00	125.00	0.00	53.00	C
215	104584	137.50	118.00	0.00	0.00	0.00	255.50	N
215	104614	319.50	140.50	0.00	125.00	0.00	335.00	C
215	104643	603.00	172.00	0.00	110.00	5.00	660.00	C
215	104670	287.00	126.00	0.00	125.00	0.00	288.00	C
215	104683	740.00	115.00	0.00	125.00	0.00	730.00	C
215	104708	312.50	122.00	0.00	125.00	0.00	309.50	C
215	104714	459.00	124.00	0.00	125.00	0.00	458.00	C
215	104731	615.50	154.00	0.00	125.00	0.00	644.50	C
215	104749	95.50	0.00	0.00	0.00	0.00	95.50	N
215	104757	240.00	246.00	0.00	125.00	0.00	361.00	C
215	104789	93.00	90.00	0.00	125.00	0.00	58.00	C
215	104829	545.00	351.50	0.00	125.00	21.50	750.00	C
215	104832	83.50	150.00	0.00	125.00	0.00	108.50	C
215	104871	510.50	121.50	0.00	125.00	0.00	507.00	C
215	104882	216.50	110.00	0.00	110.00	0.00	216.50	C
215	104901	466.50	135.00	0.00	110.00	0.00	491.50	C
215	104920	239.50	0.00	0.00	0.00	0.00	239.50	N
215	104955	275.00	148.00	0.00	110.00	0.00	313.00	C
215	104975	194.00	132.00	0.00	125.00	0.00	201.00	C
215	104984	225.00	118.50	0.00	120.00	0.00	223.50	C
215	104995	226.00	112.50	0.00	110.00	0.00	228.50	C
215	105029	537.50	121.50	0.00	110.00	0.00	549.00	C
215	105045	119.50	0.00	0.00	0.00	0.00	119.50	N
215	105064	349.50	246.50	0.00	125.00	0.00	471.00	C
215	105088	31.00	110.00	0.00	120.00	0.00	21.00	C
215	105097	732.00	108.00	0.00	125.00	0.00	715.00	C
215	105125	473.00	150.50	0.00	125.00	0.00	498.50	C
215	105147	611.00	192.00	0.00	125.00	0.00	678.00	C
215	105166	118.00	110.50	0.00	125.00	0.00	103.50	C
215	105175	149.50	84.50	0.00	110.00	0.00	124.00	C
215	105188	90.50	96.00	0.00	120.00	0.00	66.50	C
215	105209	101.00	62.00	0.00	0.00	0.00	163.00	N
215	105243	101.00	120.00	0.00	110.00	0.00	111.00	C
215	105265	660.00	166.00	0.00	110.00	56.00	660.00	C
215	105280	47.50	160.00	0.00	125.00	0.00	82.50	C
215	105286	119.00	148.00	0.00	110.00	0.00	157.00	C
215	105304	90.00	188.00	0.00	125.00	0.00	153.00	C
215	105327	156.50	92.00	0.00	125.00	0.00	123.50	C
215	105352	438.50	115.50	0.00	125.00	0.00	429.00	C
215	105372	570.00	114.00	0.00	125.00	0.00	559.00	C
215	105393	454.00	122.00	0.00	120.00	0.00	456.00	C
215	105420	277.00	108.00	0.00	110.00	0.00	275.00	C
215	105438	306.00	133.50	0.00	110.00	0.00	329.50	C
215	105458	236.00	146.00	0.00	110.00	0.00	272.00	C
215	105476	170.50	166.50	0.00	120.00	0.00	217.00	C
215	105509	156.00	135.50	0.00	110.00	0.00	181.50	C
215	105533	7.00	240.00	0.00	125.00	0.00	122.00	C
215	105544	723.00	144.00	0.00	125.00	0.00	742.00	C
215	105566	379.50	373.00	0.00	125.00	0.00	627.50	C
215	105604	216.50	92.00	0.00	110.00	0.00	198.50	C
215	105615	235.50	0.00	0.00	110.00	0.00	125.50	C
215	105644	750.00	170.50	0.00	125.00	45.50	750.00	C
215	105660	301.00	118.00	0.00	125.00	0.00	294.00	C
215	105685	10.50	114.00	0.00	110.00	0.00	14.50	C
215	105707	284.50	122.00	0.00	125.00	0.00	281.50	C
215	105747	81.50	0.00	0.00	0.00	0.00	81.50	N
215	105776	297.00	114.00	0.00	110.00	0.00	301.00	C
215	105814	69.00	210.50	0.00	125.00	0.00	154.50	C
215	105834	75.00	141.50	0.00	120.00	0.00	96.50	C
215	105859	750.00	165.00	0.00	125.00	40.00	750.00	C
215	105886	81.50	130.00	0.00	125.00	0.00	86.50	C
215	105923	70.00	0.00	0.00	0.00	0.00	70.00	N
215	105939	114.00	102.00	0.00	125.00	0.00	91.00	C
215	105949	587.50	116.00	0.00	110.00	0.00	593.50	C
215	105989	417.00	122.00	0.00	125.00	0.00	414.00	C
215	106028	562.00	107.50	0.00	110.00	0.00	559.50	C
215	106046	569.00	183.00	0.00	125.00	0.00	627.00	C
215	106083	603.00	120.00	0.00	125.00	0.00	598.00	C
215	106105	104.00	144.00	0.00	110.00	0.00	138.00	C
215	106123	611.00	130.00	0.00	125.00	0.00	616.00	C
215	106145	31.50	178.00	0.00	125.00	0.00	84.50	C
215	106166	716.50	188.00	0.00	125.00	29.50	750.00	C
215	106192	268.50	123.00	0.00	110.00	0.00	281.50	C
215	106223	277.50	98.00	0.00	110.00	0.00	265.50	C
215	106244	733.00	168.00	0.00	125.00	26.00	750.00	C
215	106262	187.00	130.00	0.00	110.00	0.00	207.00	C
215	106283	322.00	132.50	0.00	120.00	0.00	334.50	C
215	106289	405.00	142.00	0.00	125.00	0.00	422.00	C
215	106294	555.00	0.00	0.00	125.00	0.00	430.00	C
215	106298	653.00	191.50	0.00	110.00	74.50	660.00	C
215	106313	442.00	101.00	0.00	120.00	0.00	423.00	C
215	106323	632.50	116.00	0.00	125.00	0.00	623.50	C
215	106362	657.50	170.00	0.00	125.00	0.00	702.50	C
215	106378	191.50	126.00	0.00	110.00	0.00	207.50	C
215	106411	154.50	142.00	0.00	125.00	0.00	171.50	C
215	106428	608.00	226.00	0.00	125.00	0.00	709.00	C
215	106431	329.50	132.00	0.00	110.00	0.00	351.50	C
215	106456	750.00	0.00	0.00	125.00	0.00	625.00	C
215	106488	414.50	182.50	0.00	120.00	0.00	477.00	C
215	106507	384.00	138.00	0.00	125.00	0.00	397.00	C
215	106516	67.50	208.00	0.00	0.00	0.00	275.50	N
215	106538	650.00	106.00	0.00	110.00	0.00	646.00	C
215	106552	437.50	138.00	0.00	125.00	0.00	450.50	C
215	106578	345.00	116.00	0.00	125.00	0.00	336.00	C
215	106587	121.50	50.50	0.00	0.00	0.00	172.00	N
215	106591	31.00	0.00	0.00	0.00	0.00	31.00	N
215	106608	735.00	104.00	0.00	125.00	0.00	714.00	C
215	106629	59.00	95.50	0.00	125.00	0.00	29.50	C
215	106659	62.50	146.00	0.00	110.00	0.00	98.50	C
215	106667	97.50	129.00	0.00	125.00	0.00	101.50	C
215	106672	293.50	104.00	0.00	125.00	0.00	272.50	C
215	106683	472.50	137.00	0.00	125.00	0.00	484.50	C
215	106715	135.00	144.00	0.00	125.00	0.00	154.00	C
215	106726	471.50	133.00	0.00	110.00	0.00	494.50	C
215	106738	114.50	56.00	0.00	110.00	0.00	60.50	C
215	106750	307.00	112.50	0.00	120.00	0.00	299.50	C
215	106775	142.00	114.00	0.00	125.00	0.00	131.00	C
215	106806	660.00	184.00	0.00	110.00	74.00	660.00	C
215	106834	642.00	118.00	0.00	110.00	0.00	650.00	C
215	106875	308.00	142.00	0.00	110.00	0.00	340.00	C
215	106886	256.50	134.50	0.00	125.00	0.00	266.00	C
215	106919	726.50	170.00	0.00	125.00	21.50	750.00	C
215	106953	680.00	198.00	0.00	125.00	3.00	750.00	C
215	106962	268.50	148.00	0.00	110.00	0.00	306.50	C
215	106990	224.00	108.00	0.00	125.00	0.00	207.00	C
215	107009	182.00	127.50	0.00	120.00	0.00	189.50	C
215	107037	319.50	152.00	0.00	125.00	0.00	346.50	C
215	107041	326.50	122.00	0.00	125.00	0.00	323.50	C
215	107050	41.00	0.00	0.00	0.00	0.00	41.00	N
215	107076	287.00	106.00	0.00	110.00	0.00	283.00	C
215	107086	626.50	164.00	0.00	125.00	0.00	665.50	C
215	107107	238.00	133.00	0.00	125.00	0.00	246.00	C
215	107135	154.50	74.00	0.00	110.00	0.00	118.50	C
215	107138	204.50	108.00	0.00	120.00	0.00	192.50	C
215	107153	8.00	40.50	0.00	0.00	0.00	48.50	N
215	107170	521.00	148.00	0.00	110.00	0.00	559.00	C
215	107174	499.00	129.50	0.00	125.00	0.00	503.50	C
215	107206	270.50	124.50	0.00	125.00	0.00	270.00	C
215	107228	218.00	113.50	0.00	110.00	0.00	221.50	C
215	107267	125.50	94.00	0.00	120.00	0.00	99.50	C
215	107295	49.50	86.00	0.00	125.00	0.00	10.50	C
215	107314	314.00	128.00	0.00	125.00	0.00	317.00	C
215	107325	236.50	134.00	0.00	125.00	0.00	245.50	C
215	107363	552.00	134.00	0.00	110.00	0.00	576.00	C
215	107391	750.00	180.00	0.00	125.00	55.00	750.00	C
215	107419	216.00	260.50	0.00	125.00	0.00	351.50	C
215	107444	421.00	351.50	0.00	125.00	0.00	647.50	C
215	107463	750.00	182.00	0.00	125.00	57.00	750.00	C
215	107499	240.00	158.00	0.00	110.00	0.00	288.00	C
215	107536	53.50	0.00	0.00	0.00	0.00	53.50	N
215	107554	289.00	136.00	0.00	125.00	0.00	300.00	C
215	107589	18.00	0.00	0.00	0.00	0.00	18.00	N
215	107623	673.50	0.00	0.00	125.00	0.00	548.50	C
215	107661	308.00	137.00	0.00	110.00	0.00	335.00	C
215	107680	193.50	118.00	0.00	125.00	0.00	186.50	C
215	107709	544.00	168.00	0.00	110.00	0.00	602.00	C
215	107740	455.00	134.00	0.00	110.00	0.00	479.00	C
215	107757	196.00	94.00	0.00	0.00	0.00	290.00	N
215	107761	189.00	52.50	0.00	0.00	0.00	241.50	N
215	107799	58.50	148.00	0.00	0.00	0.00	206.50	N
215	107824	80.50	116.00	0.00	0.00	0.00	196.50	N
215	107838	100.00	120.00	0.00	0.00	0.00	220.00	N
215	107856	0.00	64.00	0.00	0.00	0.00	64.00	N
215	107869	0.00	104.00	0.00	0.00	0.00	104.00	N
216	100444	80.50	0.00	80.00	110.00	0.00	50.50	C
216	100466	399.50	154.50	0.00	125.00	0.00	429.00	C
216	100475	660.00	204.00	0.00	110.00	94.00	660.00	C
216	100478	660.00	192.00	0.00	110.00	82.00	660.00	C
216	100514	292.50	0.00	0.00	110.00	0.00	182.50	C
216	100546	191.00	86.00	0.00	125.00	0.00	152.00	C
216	100549	444.00	124.00	0.00	110.00	0.00	458.00	C
216	100572	469.00	128.00	0.00	125.00	0.00	472.00	C
216	100576	393.50	132.00	0.00	125.00	0.00	400.50	C
216	100604	374.00	142.50	0.00	110.00	0.00	406.50	C
216	100643	304.00	132.00	24.00	125.00	0.00	335.00	C
216	100668	36.50	112.00	0.00	125.00	0.00	23.50	C
216	100691	293.50	128.00	0.00	110.00	0.00	311.50	C
216	100698	207.00	148.50	0.00	125.00	0.00	230.50	C
216	100709	245.50	166.00	0.00	125.00	0.00	286.50	C
216	100748	597.00	136.00	0.00	125.00	0.00	608.00	C
216	100763	546.00	151.00	0.00	125.00	0.00	572.00	C
216	100786	235.50	176.00	0.00	125.00	0.00	286.50	C
216	100805	105.50	126.00	0.00	125.00	0.00	106.50	C
216	100844	175.50	134.00	0.00	125.00	0.00	184.50	C
216	100862	116.00	0.00	0.00	0.00	0.00	116.00	N
216	100897	206.00	127.00	0.00	110.00	0.00	223.00	C
216	100934	494.00	134.00	0.00	125.00	0.00	503.00	C
216	100953	110.00	146.50	0.00	110.00	0.00	146.50	C
216	100992	148.00	130.00	0.00	125.00	0.00	153.00	C
216	101015	207.50	0.00	0.00	110.00	0.00	97.50	C
216	101032	256.50	142.00	0.00	125.00	0.00	273.50	C
216	101073	330.50	134.00	0.00	125.00	0.00	339.50	C
216	101100	535.50	56.00	0.00	110.00	0.00	481.50	C
216	101131	256.50	160.50	0.00	110.00	0.00	307.00	C
216	101151	248.50	127.00	0.00	125.00	0.00	250.50	C
216	101173	592.50	149.50	0.00	125.00	0.00	617.00	C
216	101182	282.00	113.00	0.00	120.00	0.00	275.00	C
216	101218	417.00	94.00	0.00	125.00	0.00	386.00	C
216	101259	332.00	128.00	0.00	125.00	0.00	335.00	C
216	101285	660.00	0.00	0.00	110.00	0.00	550.00	C
216	101314	243.50	160.00	0.00	125.00	0.00	278.50	C
216	101346	591.50	189.00	0.00	125.00	0.00	655.50	C
216	101374	239.50	153.50	0.00	125.00	0.00	268.00	C
216	101387	100.00	128.00	0.00	125.00	0.00	103.00	C
216	101391	42.50	0.00	0.00	0.00	0.00	42.50	N
216	101423	340.00	0.00	0.00	110.00	0.00	230.00	C
216	101432	333.00	154.00	0.00	110.00	0.00	377.00	C
216	101446	527.00	153.50	0.00	125.00	0.00	555.50	C
216	101486	531.50	129.00	0.00	125.00	0.00	535.50	C
216	101490	723.00	154.00	0.00	125.00	2.00	750.00	C
216	101510	660.00	184.00	0.00	110.00	74.00	660.00	C
216	101528	183.50	156.00	0.00	125.00	0.00	214.50	C
216	101548	414.00	172.00	0.00	110.00	0.00	476.00	C
216	101557	304.00	142.00	0.00	120.00	0.00	326.00	C
216	101579	226.00	146.00	0.00	125.00	0.00	247.00	C
216	101603	205.00	0.00	0.00	110.00	0.00	95.00	C
216	101618	602.00	183.00	0.00	125.00	0.00	660.00	C
216	101653	542.00	149.50	0.00	125.00	0.00	566.50	C
216	101659	300.50	0.00	0.00	110.00	0.00	190.50	C
216	101663	188.50	0.00	0.00	110.00	0.00	78.50	C
216	101670	750.00	186.00	0.00	125.00	61.00	750.00	C
216	101685	79.50	98.00	0.00	125.00	0.00	52.50	C
216	101712	660.00	0.00	0.00	110.00	0.00	550.00	C
216	101749	271.50	238.00	0.00	125.00	0.00	384.50	C
216	101780	750.00	154.00	0.00	125.00	29.00	750.00	C
216	101784	60.00	70.00	0.00	120.00	0.00	10.00	C
216	101796	211.50	126.00	0.00	125.00	0.00	212.50	C
216	101830	133.50	0.00	0.00	0.00	0.00	133.50	N
216	101838	461.50	144.00	0.00	110.00	0.00	495.50	C
216	101871	38.50	132.00	0.00	110.00	0.00	60.50	C
216	101883	52.00	0.00	0.00	0.00	0.00	52.00	N
216	101886	131.50	110.50	0.00	110.00	0.00	132.00	C
216	101897	466.50	136.00	0.00	125.00	0.00	477.50	C
216	101938	614.50	149.00	0.00	125.00	0.00	638.50	C
216	101971	252.00	124.00	0.00	125.00	0.00	251.00	C
216	102001	234.50	150.00	0.00	125.00	0.00	259.50	C
216	102026	172.00	40.00	0.00	110.00	0.00	102.00	C
216	102054	334.00	132.00	0.00	125.00	0.00	341.00	C
216	102082	111.50	164.00	0.00	125.00	0.00	150.50	C
216	102098	179.50	148.00	0.00	120.00	0.00	207.50	C
216	102133	236.50	142.00	0.00	110.00	0.00	268.50	C
216	102160	736.50	132.00	0.00	125.00	0.00	743.50	C
216	102192	750.00	184.00	0.00	125.00	59.00	750.00	C
216	102203	164.00	0.00	0.00	110.00	0.00	54.00	C
216	102216	224.00	267.00	0.00	125.00	0.00	366.00	C
216	102234	722.00	192.00	0.00	125.00	39.00	750.00	C
216	102261	444.00	163.00	0.00	125.00	0.00	482.00	C
216	102291	72.00	150.00	0.00	110.00	0.00	112.00	C
216	102312	150.50	182.00	0.00	125.00	0.00	207.50	C
216	102325	424.50	149.50	0.00	125.00	0.00	449.00	C
216	102362	467.50	154.00	0.00	125.00	0.00	496.50	C
216	102382	557.00	138.00	0.00	125.00	0.00	570.00	C
216	102402	177.00	120.00	0.00	125.00	0.00	172.00	C
216	102434	516.00	150.00	0.00	125.00	0.00	541.00	C
216	102441	71.00	0.00	0.00	0.00	0.00	71.00	N
216	102469	216.50	0.00	0.00	0.00	0.00	216.50	N
216	102500	214.50	114.00	0.00	125.00	0.00	203.50	C
216	102516	512.00	147.50	0.00	110.00	0.00	549.50	C
216	102536	239.00	128.00	0.00	125.00	0.00	242.00	C
216	102541	168.50	122.00	0.00	125.00	0.00	165.50	C
216	102577	314.00	152.50	0.00	125.00	0.00	341.50	C
216	102612	232.50	82.00	0.00	125.00	0.00	189.50	C
216	102642	92.00	190.00	0.00	125.00	0.00	157.00	C
216	102682	195.50	144.00	0.00	125.00	0.00	214.50	C
216	102706	146.50	60.00	0.00	0.00	0.00	206.50	N
216	102711	158.00	139.50	0.00	125.00	0.00	172.50	C
216	102749	560.00	155.00	0.00	125.00	0.00	590.00	C
216	102770	660.00	138.00	0.00	110.00	28.00	660.00	C
216	102800	473.00	0.00	0.00	125.00	0.00	348.00	C
216	102803	640.00	180.00	0.00	125.00	0.00	695.00	C
216	102837	495.00	0.00	0.00	110.00	0.00	385.00	C
216	102876	324.00	140.00	0.00	125.00	0.00	339.00	C
216	102909	317.50	112.00	0.00	125.00	0.00	304.50	C
216	102950	189.00	178.00	0.00	110.00	0.00	257.00	C
216	102953	130.00	180.00	0.00	125.00	0.00	185.00	C
216	102964	278.50	160.00	0.00	110.00	0.00	328.50	C
216	102991	631.00	188.00	0.00	110.00	49.00	660.00	C
216	103017	289.00	124.50	0.00	125.00	0.00	288.50	C
216	103038	12.50	134.00	0.00	110.00	0.00	36.50	C
216	103047	750.00	188.00	0.00	125.00	63.00	750.00	C
216	103084	53.00	110.00	0.00	125.00	0.00	38.00	C
216	103115	270.00	136.00	0.00	125.00	0.00	281.00	C
216	103122	632.00	156.00	0.00	125.00	0.00	663.00	C
216	103139	21.00	156.00	0.00	125.00	0.00	52.00	C
216	103147	437.50	130.00	0.00	110.00	0.00	457.50	C
216	103172	364.50	247.00	0.00	125.00	0.00	486.50	C
216	103180	265.00	127.00	0.00	110.00	0.00	282.00	C
216	103194	456.00	126.00	0.00	125.00	0.00	457.00	C
216	103218	640.00	165.50	0.00	125.00	0.00	680.50	C
216	103235	39.00	134.00	0.00	125.00	0.00	48.00	C
216	103272	54.00	114.00	0.00	110.00	0.00	58.00	C
216	103298	223.50	116.50	0.00	125.00	0.00	215.00	C
216	103314	735.00	193.50	0.00	125.00	53.50	750.00	C
216	103353	683.50	137.00	0.00	125.00	0.00	695.50	C
216	103382	236.00	122.00	0.00	110.00	0.00	248.00	C
216	103396	566.00	132.00	0.00	125.00	0.00	573.00	C
216	103404	387.50	143.00	0.00	110.00	0.00	420.50	C
216	103417	257.50	132.00	0.00	125.00	0.00	264.50	C
216	103443	386.50	154.00	0.00	125.00	0.00	415.50	C
216	103454	291.00	127.00	0.00	120.00	0.00	298.00	C
216	103470	342.50	138.00	0.00	125.00	0.00	355.50	C
216	103478	335.50	156.00	0.00	125.00	0.00	366.50	C
216	103503	607.50	122.00	0.00	110.00	0.00	619.50	C
216	103530	634.00	173.50	0.00	125.00	0.00	682.50	C
216	103555	225.00	144.00	0.00	110.00	0.00	259.00	C
216	103582	750.00	181.50	0.00	125.00	56.50	750.00	C
216	103605	480.00	198.00	0.00	120.00	78.00	480.00	C
216	103620	420.00	168.00	0.00	110.00	0.00	478.00	C
216	103643	241.50	192.00	0.00	125.00	0.00	308.50	C
216	103670	13.50	96.00	0.00	0.00	0.00	109.50	N
216	103707	135.00	136.00	0.00	110.00	0.00	161.00	C
216	103748	381.00	289.50	0.00	125.00	0.00	545.50	C
216	103773	374.00	144.00	0.00	120.00	0.00	398.00	C
216	103780	103.50	73.50	0.00	0.00	0.00	177.00	N
216	103810	123.50	164.00	0.00	125.00	0.00	162.50	C
216	103815	105.50	110.00	0.00	110.00	0.00	105.50	C
216	103841	729.00	134.00	0.00	125.00	0.00	738.00	C
216	103871	290.00	0.00	0.00	125.00	0.00	165.00	C
216	103881	581.50	114.50	0.00	125.00	0.00	571.00	C
216	103920	405.00	125.50	0.00	110.00	0.00	420.50	C
216	103940	232.50	0.00	0.00	110.00	0.00	122.50	C
216	103973	384.50	146.00	0.00	110.00	0.00	420.50	C
216	103984	214.50	0.00	8.00	0.00	0.00	222.50	N
216	104019	54.50	112.50	0.00	125.00	0.00	42.00	C
216	104034	74.50	0.00	48.00	110.00	0.00	12.50	C
216	104054	449.50	128.50	0.00	125.00	0.00	453.00	C
216	104070	361.50	146.00	0.00	110.00	0.00	397.50	C
216	104086	406.00	142.00	0.00	125.00	0.00	423.00	C
216	104091	157.00	156.00	0.00	110.00	0.00	203.00	C
216	104130	513.50	355.00	0.00	125.00	0.00	743.50	C
216	104157	187.50	77.00	64.00	125.00	0.00	203.50	C
216	104195	623.50	80.00	0.00	125.00	0.00	578.50	C
216	104230	230.50	108.00	0.00	125.00	0.00	213.50	C
216	104252	750.00	184.50	0.00	125.00	59.50	750.00	C
216	104274	313.50	116.00	0.00	110.00	0.00	319.50	C
216	104289	25.50	32.00	0.00	0.00	0.00	57.50	N
216	104320	378.00	134.00	0.00	125.00	0.00	387.00	C
216	104336	325.50	0.00	0.00	110.00	0.00	215.50	C
216	104346	74.00	0.00	0.00	0.00	0.00	74.00	N
216	104383	578.50	144.00	0.00	110.00	0.00	612.50	C
216	104410	480.00	186.00	0.00	120.00	66.00	480.00	C
216	104438	434.50	149.00	0.00	125.00	0.00	458.50	C
216	104453	626.00	124.50	0.00	125.00	0.00	625.50	C
216	104474	250.50	167.50	0.00	125.00	0.00	293.00	C
216	104485	750.00	176.00	0.00	125.00	51.00	750.00	C
216	104499	96.50	0.00	0.00	0.00	0.00	96.50	N
216	104523	480.50	146.50	0.00	110.00	0.00	517.00	C
216	104558	307.50	133.50	0.00	125.00	0.00	316.00	C
216	104567	53.00	0.00	0.00	0.00	0.00	53.00	N
216	104584	255.50	0.00	0.00	0.00	0.00	255.50	N
216	104614	335.00	142.00	0.00	125.00	0.00	352.00	C
216	104643	660.00	0.00	0.00	110.00	0.00	550.00	C
216	104670	288.00	148.00	-148.00	125.00	0.00	163.00	C
216	104683	730.00	135.00	0.00	125.00	0.00	740.00	C
216	104708	309.50	139.00	0.00	125.00	0.00	323.50	C
216	104714	458.00	148.00	0.00	125.00	0.00	481.00	C
216	104731	644.50	188.00	0.00	125.00	0.00	707.50	C
216	104749	95.50	0.00	0.00	0.00	0.00	95.50	N
216	104757	361.00	151.50	0.00	125.00	0.00	387.50	C
216	104789	58.00	139.00	0.00	125.00	0.00	72.00	C
216	104829	750.00	182.50	0.00	125.00	57.50	750.00	C
216	104832	108.50	136.00	0.00	125.00	0.00	119.50	C
216	104871	507.00	120.00	0.00	125.00	0.00	502.00	C
216	104882	216.50	0.00	0.00	110.00	0.00	106.50	C
216	104901	491.50	143.50	0.00	110.00	0.00	525.00	C
216	104920	239.50	106.00	0.00	110.00	0.00	235.50	C
216	104955	313.00	130.00	0.00	110.00	0.00	333.00	C
216	104975	201.00	138.00	0.00	125.00	0.00	214.00	C
216	104984	223.50	0.00	0.00	120.00	0.00	103.50	C
216	104995	228.50	148.00	0.00	110.00	0.00	266.50	C
216	105029	549.00	134.00	0.00	110.00	0.00	573.00	C
216	105045	119.50	0.00	0.00	0.00	0.00	119.50	N
216	105064	471.00	125.00	0.00	125.00	0.00	471.00	C
216	105088	21.00	154.00	0.00	120.00	0.00	55.00	C
216	105097	715.00	164.00	0.00	125.00	4.00	750.00	C
216	105125	498.50	160.00	0.00	125.00	0.00	533.50	C
216	105147	678.00	178.00	0.00	125.00	0.00	731.00	C
216	105166	103.50	146.00	0.00	125.00	0.00	124.50	C
216	105175	124.00	0.00	0.00	110.00	0.00	14.00	C
216	105188	66.50	0.00	0.00	0.00	0.00	66.50	N
216	105209	163.00	90.50	0.00	110.00	0.00	143.50	C
216	105243	111.00	162.00	0.00	110.00	0.00	163.00	C
216	105265	660.00	186.00	0.00	110.00	76.00	660.00	C
216	105280	82.50	158.00	40.00	125.00	0.00	155.50	C
216	105286	157.00	105.50	0.00	110.00	0.00	152.50	C
216	105304	153.00	136.50	0.00	125.00	0.00	164.50	C
216	105327	123.50	132.00	0.00	125.00	0.00	130.50	C
216	105352	429.00	138.00	0.00	125.00	0.00	442.00	C
216	105372	559.00	145.00	0.00	125.00	0.00	579.00	C
216	105393	456.00	138.00	0.00	120.00	0.00	474.00	C
216	105420	275.00	0.00	0.00	110.00	0.00	165.00	C
216	105438	329.50	152.00	0.00	110.00	0.00	371.50	C
216	105458	272.00	124.00	0.00	110.00	0.00	286.00	C
216	105476	217.00	0.00	0.00	120.00	0.00	97.00	C
216	105509	181.50	134.00	0.00	110.00	0.00	205.50	C
216	105533	122.00	156.00	0.00	125.00	0.00	153.00	C
216	105544	742.00	154.00	-154.00	125.00	0.00	617.00	C
216	105566	627.50	186.00	0.00	125.00	0.00	688.50	C
216	105604	198.50	163.00	0.00	110.00	0.00	251.50	C
216	105615	125.50	127.50	0.00	110.00	0.00	143.00	C
216	105644	750.00	182.00	0.00	125.00	57.00	750.00	C
216	105660	294.00	144.00	0.00	125.00	0.00	313.00	C
216	105685	14.50	0.00	0.00	0.00	0.00	14.50	N
216	105707	281.50	149.50	0.00	125.00	0.00	306.00	C
216	105747	81.50	0.00	0.00	0.00	0.00	81.50	N
216	105776	301.00	128.00	0.00	110.00	0.00	319.00	C
216	105814	154.50	112.00	0.00	125.00	0.00	141.50	C
216	105834	96.50	154.00	0.00	120.00	0.00	130.50	C
216	105859	750.00	166.00	0.00	125.00	41.00	750.00	C
216	105886	86.50	0.00	0.00	0.00	0.00	86.50	N
216	105923	70.00	83.00	0.00	110.00	0.00	43.00	C
216	105939	91.00	144.00	0.00	125.00	0.00	110.00	C
216	105949	593.50	141.00	0.00	110.00	0.00	624.50	C
216	105989	414.00	130.00	0.00	125.00	0.00	419.00	C
216	106028	559.50	0.00	0.00	110.00	0.00	449.50	C
216	106046	627.00	189.00	0.00	125.00	0.00	691.00	C
216	106083	598.00	164.00	0.00	125.00	0.00	637.00	C
216	106105	138.00	188.00	40.00	110.00	0.00	256.00	C
216	106123	616.00	134.00	0.00	125.00	0.00	625.00	C
216	106145	84.50	135.50	0.00	125.00	0.00	95.00	C
216	106166	750.00	156.00	0.00	125.00	31.00	750.00	C
216	106192	281.50	0.00	0.00	110.00	0.00	171.50	C
216	106223	265.50	76.00	0.00	110.00	0.00	231.50	C
216	106244	750.00	194.00	0.00	125.00	69.00	750.00	C
216	106262	207.00	137.50	0.00	110.00	0.00	234.50	C
216	106283	334.50	130.00	0.00	120.00	0.00	344.50	C
216	106289	422.00	152.50	0.00	125.00	0.00	449.50	C
216	106294	430.00	247.00	0.00	125.00	0.00	552.00	C
216	106298	660.00	179.00	0.00	110.00	69.00	660.00	C
216	106313	423.00	136.00	0.00	120.00	0.00	439.00	C
216	106323	623.50	165.00	0.00	125.00	0.00	663.50	C
216	106362	702.50	195.50	0.00	125.00	23.00	750.00	C
216	106378	207.50	146.00	0.00	110.00	0.00	243.50	C
216	106411	171.50	119.50	0.00	125.00	0.00	166.00	C
216	106428	709.00	137.00	0.00	125.00	0.00	721.00	C
216	106431	351.50	0.00	0.00	110.00	0.00	241.50	C
216	106456	625.00	334.00	0.00	125.00	84.00	750.00	C
216	106488	477.00	177.00	0.00	120.00	54.00	480.00	C
216	106507	397.00	138.00	0.00	125.00	0.00	410.00	C
216	106516	275.50	0.00	0.00	0.00	0.00	275.50	N
216	106538	646.00	0.00	0.00	110.00	0.00	536.00	C
216	106552	450.50	144.00	0.00	125.00	0.00	469.50	C
216	106578	336.00	148.00	0.00	125.00	0.00	359.00	C
216	106587	172.00	50.00	0.00	0.00	0.00	222.00	N
216	106591	31.00	90.00	0.00	0.00	0.00	121.00	N
216	106608	714.00	126.00	0.00	125.00	0.00	715.00	C
216	106629	29.50	144.00	0.00	125.00	0.00	48.50	C
216	106659	98.50	153.00	0.00	110.00	0.00	141.50	C
216	106667	101.50	140.00	0.00	125.00	0.00	116.50	C
216	106672	272.50	118.00	0.00	125.00	0.00	265.50	C
216	106683	484.50	124.00	0.00	125.00	0.00	483.50	C
216	106715	154.00	144.00	0.00	125.00	0.00	173.00	C
216	106726	494.50	128.00	0.00	110.00	0.00	512.50	C
216	106738	60.50	188.00	0.00	110.00	0.00	138.50	C
216	106750	299.50	125.00	0.00	120.00	0.00	304.50	C
216	106775	131.00	119.50	0.00	125.00	0.00	125.50	C
216	106806	660.00	186.00	0.00	110.00	76.00	660.00	C
216	106834	650.00	128.00	0.00	110.00	8.00	660.00	C
216	106875	340.00	126.00	0.00	110.00	0.00	356.00	C
216	106886	266.00	120.00	0.00	125.00	0.00	261.00	C
216	106919	750.00	146.00	0.00	125.00	21.00	750.00	C
216	106953	750.00	201.50	0.00	125.00	76.50	750.00	C
216	106962	306.50	156.00	0.00	110.00	0.00	352.50	C
216	106990	207.00	0.00	0.00	125.00	0.00	82.00	C
216	107009	189.50	155.50	0.00	120.00	0.00	225.00	C
216	107037	346.50	138.00	0.00	125.00	0.00	359.50	C
216	107041	323.50	137.00	0.00	125.00	0.00	335.50	C
216	107050	41.00	0.00	0.00	0.00	0.00	41.00	N
216	107076	283.00	0.00	0.00	110.00	0.00	173.00	C
216	107086	665.50	163.50	0.00	125.00	0.00	704.00	C
216	107107	246.00	150.00	0.00	125.00	0.00	271.00	C
216	107135	118.50	122.00	0.00	110.00	0.00	130.50	C
216	107138	192.50	156.00	0.00	120.00	0.00	228.50	C
216	107153	48.50	72.50	0.00	110.00	0.00	11.00	C
216	107170	559.00	0.00	0.00	110.00	0.00	449.00	C
216	107174	503.50	181.00	0.00	125.00	0.00	559.50	C
216	107206	270.00	120.00	0.00	125.00	0.00	265.00	C
216	107228	221.50	150.50	0.00	110.00	0.00	262.00	C
216	107267	99.50	0.00	0.00	0.00	0.00	99.50	N
216	107295	10.50	144.00	0.00	125.00	0.00	29.50	C
216	107314	317.00	112.00	0.00	125.00	0.00	304.00	C
216	107325	245.50	136.00	0.00	125.00	0.00	256.50	C
216	107363	576.00	170.50	0.00	110.00	0.00	636.50	C
216	107391	750.00	192.00	0.00	125.00	67.00	750.00	C
216	107419	351.50	102.00	0.00	125.00	0.00	328.50	C
216	107444	647.50	194.00	0.00	125.00	0.00	716.50	C
216	107463	750.00	182.00	0.00	125.00	57.00	750.00	C
216	107499	288.00	132.00	0.00	110.00	0.00	310.00	C
216	107536	53.50	112.00	0.00	125.00	0.00	40.50	C
216	107554	300.00	136.00	0.00	125.00	0.00	311.00	C
216	107589	18.00	0.00	0.00	0.00	0.00	18.00	N
216	107623	548.50	346.00	0.00	125.00	19.50	750.00	C
216	107661	335.00	0.00	0.00	110.00	0.00	225.00	C
216	107680	186.50	124.00	0.00	125.00	0.00	185.50	C
216	107709	602.00	164.00	0.00	110.00	0.00	656.00	C
216	107740	479.00	0.00	0.00	110.00	0.00	369.00	C
216	107757	290.00	98.00	0.00	125.00	0.00	263.00	C
216	107761	241.50	0.00	0.00	0.00	0.00	241.50	N
216	107799	206.50	138.00	0.00	125.00	0.00	219.50	C
216	107824	196.50	114.00	0.00	110.00	0.00	200.50	C
216	107838	220.00	154.00	0.00	125.00	0.00	249.00	C
216	107856	64.00	100.00	0.00	0.00	0.00	164.00	N
216	107869	104.00	116.00	0.00	0.00	0.00	220.00	N
216	107881	0.00	194.00	0.00	0.00	0.00	194.00	N
216	107918	0.00	128.00	0.00	0.00	0.00	128.00	N
216	107938	0.00	109.50	0.00	0.00	0.00	109.50	N
217	100444	50.50	0.00	0.00	0.00	0.00	50.50	N
217	100466	429.00	162.00	0.00	125.00	0.00	466.00	C
217	100475	660.00	197.00	0.00	110.00	87.00	660.00	C
217	100478	660.00	168.00	0.00	110.00	58.00	660.00	C
217	100514	182.50	136.00	0.00	110.00	0.00	208.50	C
217	100546	152.00	96.00	0.00	125.00	0.00	123.00	C
217	100549	458.00	142.00	0.00	110.00	0.00	490.00	C
217	100572	472.00	165.50	0.00	125.00	0.00	512.50	C
217	100576	400.50	146.00	0.00	125.00	0.00	421.50	C
217	100604	406.50	118.00	0.00	110.00	0.00	414.50	C
217	100643	335.00	146.00	0.00	125.00	0.00	356.00	C
217	100668	23.50	112.00	0.00	125.00	0.00	10.50	C
217	100691	311.50	178.00	0.00	110.00	0.00	379.50	C
217	100698	230.50	136.50	0.00	125.00	0.00	242.00	C
217	100709	286.50	120.00	0.00	125.00	0.00	281.50	C
217	100748	608.00	134.00	0.00	125.00	0.00	617.00	C
217	100763	572.00	158.00	0.00	125.00	0.00	605.00	C
217	100786	286.50	86.00	0.00	125.00	0.00	247.50	C
217	100805	106.50	143.50	0.00	125.00	0.00	125.00	C
217	100844	184.50	142.00	0.00	125.00	0.00	201.50	C
217	100862	116.00	122.00	0.00	125.00	0.00	113.00	C
217	100897	223.00	134.00	0.00	110.00	0.00	247.00	C
217	100934	503.00	132.00	0.00	125.00	0.00	510.00	C
217	100953	146.50	196.00	0.00	110.00	0.00	232.50	C
217	100992	153.00	108.00	96.00	125.00	0.00	232.00	C
217	101015	97.50	166.50	0.00	110.00	0.00	154.00	C
217	101032	273.50	146.00	0.00	125.00	0.00	294.50	C
217	101073	339.50	146.00	0.00	125.00	0.00	360.50	C
217	101100	481.50	234.00	0.00	110.00	0.00	605.50	C
217	101131	307.00	133.00	0.00	110.00	0.00	330.00	C
217	101151	250.50	101.50	0.00	125.00	0.00	227.00	C
217	101173	617.00	126.00	0.00	125.00	0.00	618.00	C
217	101182	275.00	143.00	0.00	120.00	0.00	298.00	C
217	101218	386.00	154.00	0.00	125.00	0.00	415.00	C
217	101259	335.00	128.00	0.00	125.00	0.00	338.00	C
217	101285	550.00	252.00	0.00	110.00	32.00	660.00	C
217	101314	278.50	140.00	0.00	125.00	0.00	293.50	C
217	101346	655.50	196.00	0.00	125.00	0.00	726.50	C
217	101374	268.00	146.00	0.00	125.00	0.00	289.00	C
217	101387	103.00	136.00	0.00	125.00	0.00	114.00	C
217	101391	42.50	0.00	0.00	0.00	0.00	42.50	N
217	101423	230.00	290.50	0.00	110.00	0.00	410.50	C
217	101432	377.00	140.00	0.00	110.00	0.00	407.00	C
217	101446	555.50	158.00	0.00	125.00	0.00	588.50	C
217	101486	535.50	154.00	0.00	125.00	0.00	564.50	C
217	101490	750.00	152.00	0.00	125.00	27.00	750.00	C
217	101510	660.00	156.00	0.00	110.00	46.00	660.00	C
217	101528	214.50	126.00	0.00	125.00	0.00	215.50	C
217	101548	476.00	123.50	0.00	110.00	0.00	489.50	C
217	101557	326.00	83.00	0.00	120.00	0.00	289.00	C
217	101579	247.00	166.00	0.00	125.00	0.00	288.00	C
217	101603	95.00	277.00	0.00	110.00	0.00	262.00	C
217	101618	660.00	186.50	0.00	125.00	0.00	721.50	C
217	101653	566.50	146.00	0.00	125.00	0.00	587.50	C
217	101659	190.50	224.00	0.00	110.00	0.00	304.50	C
217	101663	78.50	115.00	0.00	110.00	0.00	83.50	C
217	101670	750.00	182.00	0.00	125.00	57.00	750.00	C
217	101685	52.50	76.00	0.00	125.00	0.00	3.50	C
217	101712	550.00	400.00	0.00	110.00	180.00	660.00	C
217	101749	384.50	138.00	0.00	125.00	0.00	397.50	C
217	101780	750.00	170.00	0.00	125.00	45.00	750.00	C
217	101784	10.00	54.00	0.00	0.00	0.00	64.00	N
217	101796	212.50	162.00	0.00	125.00	0.00	249.50	C
217	101830	133.50	72.00	0.00	0.00	0.00	205.50	N
217	101838	495.50	156.00	0.00	110.00	0.00	541.50	C
217	101871	60.50	78.00	0.00	110.00	0.00	28.50	C
217	101883	52.00	100.00	0.00	125.00	0.00	27.00	C
217	101886	132.00	158.50	0.00	110.00	0.00	180.50	C
217	101897	477.50	138.00	0.00	125.00	0.00	490.50	C
217	101938	638.50	120.00	0.00	125.00	0.00	633.50	C
217	101971	251.00	156.00	0.00	125.00	0.00	282.00	C
217	102001	259.50	0.00	0.00	125.00	0.00	134.50	C
217	102026	102.00	277.50	0.00	110.00	0.00	269.50	C
217	102054	341.00	167.50	0.00	125.00	0.00	383.50	C
217	102082	150.50	134.00	0.00	125.00	0.00	159.50	C
217	102098	207.50	133.00	0.00	120.00	0.00	220.50	C
217	102133	268.50	145.00	0.00	110.00	0.00	303.50	C
217	102160	743.50	154.00	0.00	125.00	22.50	750.00	C
217	102192	750.00	178.00	0.00	125.00	53.00	750.00	C
217	102203	54.00	324.00	0.00	110.00	0.00	268.00	C
217	102216	366.00	156.00	0.00	125.00	0.00	397.00	C
217	102234	750.00	168.00	0.00	125.00	43.00	750.00	C
217	102261	482.00	125.00	0.00	125.00	0.00	482.00	C
217	102291	112.00	130.00	0.00	110.00	0.00	132.00	C
217	102312	207.50	130.00	0.00	125.00	0.00	212.50	C
217	102325	449.00	142.00	0.00	125.00	0.00	466.00	C
217	102362	496.50	138.00	0.00	125.00	0.00	509.50	C
217	102382	570.00	178.00	0.00	125.00	0.00	623.00	C
217	102402	172.00	134.00	0.00	125.00	0.00	181.00	C
217	102434	541.00	147.50	0.00	125.00	0.00	563.50	C
217	102441	71.00	244.00	0.00	110.00	0.00	205.00	C
217	102469	216.50	0.00	0.00	0.00	0.00	216.50	N
217	102500	203.50	141.00	0.00	125.00	0.00	219.50	C
217	102516	549.50	152.00	0.00	110.00	0.00	591.50	C
217	102536	242.00	136.50	0.00	125.00	0.00	253.50	C
217	102541	165.50	162.00	0.00	125.00	0.00	202.50	C
217	102577	341.50	126.00	0.00	125.00	0.00	342.50	C
217	102612	189.50	98.00	0.00	125.00	0.00	162.50	C
217	102642	157.00	106.00	0.00	125.00	0.00	138.00	C
217	102682	214.50	169.00	0.00	125.00	0.00	258.50	C
217	102706	206.50	148.00	0.00	110.00	0.00	244.50	C
217	102711	172.50	144.00	0.00	125.00	0.00	191.50	C
217	102749	590.00	114.00	0.00	125.00	0.00	579.00	C
217	102770	660.00	126.00	0.00	110.00	16.00	660.00	C
217	102800	348.00	58.00	0.00	125.00	0.00	281.00	C
217	102803	695.00	162.00	0.00	125.00	0.00	732.00	C
217	102837	385.00	308.50	0.00	110.00	0.00	583.50	C
217	102876	339.00	144.00	0.00	125.00	0.00	358.00	C
217	102909	304.50	128.00	0.00	125.00	0.00	307.50	C
217	102950	257.00	115.00	0.00	110.00	0.00	262.00	C
217	102953	185.00	100.00	0.00	125.00	0.00	160.00	C
217	102964	328.50	120.00	0.00	110.00	0.00	338.50	C
217	102991	660.00	194.00	0.00	110.00	84.00	660.00	C
217	103017	288.50	112.00	0.00	125.00	0.00	275.50	C
217	103038	36.50	170.00	0.00	110.00	0.00	96.50	C
217	103047	750.00	190.00	0.00	125.00	65.00	750.00	C
217	103084	38.00	121.50	0.00	125.00	0.00	34.50	C
217	103115	281.00	138.00	0.00	125.00	0.00	294.00	C
217	103122	663.00	156.50	0.00	125.00	0.00	694.50	C
217	103139	52.00	146.00	0.00	125.00	0.00	73.00	C
217	103147	457.50	156.00	0.00	110.00	0.00	503.50	C
217	103172	486.50	138.00	0.00	125.00	0.00	499.50	C
217	103180	282.00	146.00	0.00	110.00	0.00	318.00	C
217	103194	457.00	133.50	0.00	125.00	0.00	465.50	C
217	103218	680.50	115.50	0.00	125.00	0.00	671.00	C
217	103235	48.00	128.00	0.00	125.00	0.00	51.00	C
217	103272	58.00	0.00	0.00	0.00	0.00	58.00	N
217	103298	215.00	108.00	0.00	125.00	0.00	198.00	C
217	103314	750.00	172.00	0.00	125.00	47.00	750.00	C
217	103353	695.50	120.00	0.00	125.00	0.00	690.50	C
217	103382	248.00	120.00	0.00	110.00	0.00	258.00	C
217	103396	573.00	140.00	0.00	125.00	0.00	588.00	C
217	103404	420.50	160.50	0.00	110.00	0.00	471.00	C
217	103417	264.50	140.50	0.00	125.00	0.00	280.00	C
217	103443	415.50	152.00	0.00	125.00	0.00	442.50	C
217	103454	298.00	138.00	0.00	120.00	0.00	316.00	C
217	103470	355.50	174.00	0.00	125.00	0.00	404.50	C
217	103478	366.50	138.00	0.00	125.00	0.00	379.50	C
217	103503	619.50	140.00	0.00	110.00	0.00	649.50	C
217	103530	682.50	172.00	0.00	125.00	0.00	729.50	C
217	103555	259.00	140.00	0.00	110.00	0.00	289.00	C
217	103582	750.00	193.00	0.00	125.00	68.00	750.00	C
217	103605	480.00	185.50	0.00	120.00	65.50	480.00	C
217	103620	478.00	146.00	0.00	110.00	0.00	514.00	C
217	103643	308.50	0.00	0.00	125.00	0.00	183.50	C
217	103670	109.50	86.00	0.00	125.00	0.00	70.50	C
217	103707	161.00	119.00	0.00	110.00	0.00	170.00	C
217	103748	545.50	134.50	0.00	125.00	0.00	555.00	C
217	103773	398.00	141.00	0.00	120.00	0.00	419.00	C
217	103780	177.00	0.00	0.00	0.00	0.00	177.00	N
217	103810	162.50	148.00	0.00	125.00	0.00	185.50	C
217	103815	105.50	132.00	0.00	110.00	0.00	127.50	C
217	103841	738.00	156.00	0.00	125.00	19.00	750.00	C
217	103871	165.00	0.00	0.00	125.00	0.00	40.00	C
217	103881	571.00	96.00	0.00	125.00	0.00	542.00	C
217	103920	420.50	102.00	0.00	110.00	0.00	412.50	C
217	103940	122.50	157.00	0.00	110.00	0.00	169.50	C
217	103973	420.50	124.00	0.00	110.00	0.00	434.50	C
217	103984	222.50	92.00	0.00	120.00	0.00	194.50	C
217	104019	42.00	194.00	0.00	125.00	0.00	111.00	C
217	104034	12.50	244.50	24.00	110.00	0.00	171.00	C
217	104054	453.00	158.00	0.00	125.00	0.00	486.00	C
217	104070	397.50	140.00	0.00	110.00	0.00	427.50	C
217	104086	423.00	155.00	0.00	125.00	0.00	453.00	C
217	104091	203.00	169.00	0.00	110.00	0.00	262.00	C
217	104130	743.50	208.00	0.00	125.00	76.50	750.00	C
217	104157	203.50	100.00	0.00	125.00	0.00	178.50	C
217	104195	578.50	0.00	0.00	125.00	0.00	453.50	C
217	104230	213.50	116.00	0.00	125.00	0.00	204.50	C
217	104252	750.00	192.00	0.00	125.00	67.00	750.00	C
217	104274	319.50	126.00	0.00	110.00	0.00	335.50	C
217	104289	57.50	40.00	0.00	0.00	0.00	97.50	N
217	104320	387.00	142.00	0.00	125.00	0.00	404.00	C
217	104336	215.50	262.50	0.00	110.00	0.00	368.00	C
217	104346	74.00	132.00	0.00	125.00	0.00	81.00	C
217	104383	612.50	134.00	0.00	110.00	0.00	636.50	C
217	104410	480.00	0.00	0.00	120.00	0.00	360.00	C
217	104438	458.50	172.00	0.00	125.00	0.00	505.50	C
217	104453	625.50	144.00	0.00	125.00	0.00	644.50	C
217	104474	293.00	140.00	0.00	125.00	0.00	308.00	C
217	104485	750.00	176.00	0.00	125.00	51.00	750.00	C
217	104499	96.50	148.00	0.00	125.00	0.00	119.50	C
217	104523	517.00	136.00	0.00	110.00	0.00	543.00	C
217	104558	316.00	174.50	0.00	125.00	0.00	365.50	C
217	104567	53.00	100.00	0.00	125.00	0.00	28.00	C
217	104584	255.50	0.00	0.00	0.00	0.00	255.50	N
217	104614	352.00	130.00	0.00	125.00	0.00	357.00	C
217	104643	550.00	357.00	0.00	110.00	137.00	660.00	C
217	104670	163.00	136.50	0.00	125.00	0.00	174.50	C
217	104683	740.00	152.00	0.00	125.00	17.00	750.00	C
217	104708	323.50	130.50	0.00	125.00	0.00	329.00	C
217	104714	481.00	143.50	0.00	125.00	0.00	499.50	C
217	104731	707.50	176.00	0.00	125.00	8.50	750.00	C
217	104749	95.50	60.00	0.00	0.00	0.00	155.50	N
217	104757	387.50	130.00	0.00	125.00	0.00	392.50	C
217	104789	72.00	181.00	0.00	125.00	0.00	128.00	C
217	104829	750.00	180.00	0.00	125.00	55.00	750.00	C
217	104832	119.50	136.00	0.00	125.00	0.00	130.50	C
217	104871	502.00	132.00	0.00	125.00	0.00	509.00	C
217	104882	106.50	330.00	0.00	110.00	0.00	326.50	C
217	104901	525.00	141.50	0.00	110.00	0.00	556.50	C
217	104920	235.50	0.00	0.00	110.00	0.00	125.50	C
217	104955	333.00	122.50	0.00	110.00	0.00	345.50	C
217	104975	214.00	133.00	0.00	125.00	0.00	222.00	C
217	104984	103.50	80.00	0.00	120.00	0.00	63.50	C
217	104995	266.50	130.00	0.00	110.00	0.00	286.50	C
217	105029	573.00	128.00	0.00	110.00	0.00	591.00	C
217	105045	119.50	0.00	0.00	0.00	0.00	119.50	N
217	105064	471.00	132.00	0.00	125.00	0.00	478.00	C
217	105088	55.00	154.00	0.00	120.00	0.00	89.00	C
217	105097	750.00	142.00	0.00	125.00	17.00	750.00	C
217	105125	533.50	150.00	0.00	125.00	0.00	558.50	C
217	105147	731.00	176.50	0.00	125.00	32.50	750.00	C
217	105166	124.50	174.50	0.00	125.00	0.00	174.00	C
217	105175	14.00	84.00	0.00	0.00	0.00	98.00	N
217	105188	66.50	26.00	0.00	0.00	0.00	92.50	N
217	105209	143.50	61.00	0.00	110.00	0.00	94.50	C
217	105243	163.00	127.50	24.00	110.00	0.00	204.50	C
217	105265	660.00	202.00	0.00	110.00	92.00	660.00	C
217	105280	155.50	142.50	0.00	125.00	0.00	173.00	C
217	105286	152.50	179.00	0.00	110.00	0.00	221.50	C
217	105304	164.50	120.00	0.00	125.00	0.00	159.50	C
217	105327	130.50	159.00	0.00	125.00	0.00	164.50	C
217	105352	442.00	146.00	0.00	125.00	0.00	463.00	C
217	105372	579.00	150.00	0.00	125.00	0.00	604.00	C
217	105393	474.00	128.50	0.00	120.00	2.50	480.00	C
217	105420	165.00	268.00	0.00	110.00	0.00	323.00	C
217	105438	371.50	156.00	0.00	110.00	0.00	417.50	C
217	105458	286.00	132.00	0.00	110.00	0.00	308.00	C
217	105476	97.00	100.00	0.00	120.00	0.00	77.00	C
217	105509	205.50	120.00	0.00	110.00	0.00	215.50	C
217	105533	153.00	152.00	0.00	125.00	0.00	180.00	C
217	105544	617.00	134.00	0.00	125.00	0.00	626.00	C
217	105566	688.50	174.00	0.00	125.00	0.00	737.50	C
217	105604	251.50	140.00	0.00	110.00	0.00	281.50	C
217	105615	143.00	104.00	0.00	110.00	0.00	137.00	C
217	105644	750.00	178.00	0.00	125.00	53.00	750.00	C
217	105660	313.00	144.00	0.00	125.00	0.00	332.00	C
217	105685	14.50	102.00	0.00	110.00	0.00	6.50	C
217	105707	306.00	160.00	0.00	125.00	0.00	341.00	C
217	105747	81.50	132.50	0.00	110.00	0.00	104.00	C
217	105776	319.00	152.00	0.00	110.00	0.00	361.00	C
217	105814	141.50	96.00	0.00	125.00	0.00	112.50	C
217	105834	130.50	142.00	0.00	120.00	0.00	152.50	C
217	105859	750.00	166.50	0.00	125.00	41.50	750.00	C
217	105886	86.50	0.00	0.00	0.00	0.00	86.50	N
217	105923	43.00	35.00	0.00	0.00	0.00	78.00	N
217	105939	110.00	117.00	0.00	125.00	0.00	102.00	C
217	105949	624.50	142.00	0.00	110.00	0.00	656.50	C
217	105989	419.00	132.00	0.00	125.00	0.00	426.00	C
217	106028	449.50	150.00	0.00	110.00	0.00	489.50	C
217	106046	691.00	170.00	0.00	125.00	0.00	736.00	C
217	106083	637.00	148.00	0.00	125.00	0.00	660.00	C
217	106105	256.00	154.00	0.00	110.00	0.00	300.00	C
217	106123	625.00	166.00	0.00	125.00	0.00	666.00	C
217	106145	95.00	103.00	0.00	125.00	0.00	73.00	C
217	106166	750.00	188.00	0.00	125.00	63.00	750.00	C
217	106192	171.50	188.50	0.00	110.00	0.00	250.00	C
217	106223	231.50	76.00	0.00	110.00	0.00	197.50	C
217	106244	750.00	186.00	0.00	125.00	61.00	750.00	C
217	106262	234.50	154.00	0.00	110.00	0.00	278.50	C
217	106283	344.50	119.00	0.00	120.00	0.00	343.50	C
217	106289	449.50	146.00	0.00	125.00	0.00	470.50	C
217	106294	552.00	126.00	0.00	125.00	0.00	553.00	C
217	106298	660.00	200.00	0.00	110.00	90.00	660.00	C
217	106313	439.00	142.50	0.00	120.00	0.00	461.50	C
217	106323	663.50	160.00	0.00	125.00	0.00	698.50	C
217	106362	750.00	180.00	0.00	125.00	55.00	750.00	C
217	106378	243.50	148.00	0.00	110.00	0.00	281.50	C
217	106411	166.00	169.50	0.00	125.00	0.00	210.50	C
217	106428	721.00	136.00	0.00	125.00	0.00	732.00	C
217	106431	241.50	136.50	0.00	110.00	0.00	268.00	C
217	106456	750.00	180.00	0.00	125.00	55.00	750.00	C
217	106488	480.00	176.00	0.00	120.00	56.00	480.00	C
217	106507	410.00	140.00	0.00	125.00	0.00	425.00	C
217	106516	275.50	0.00	8.00	0.00	0.00	283.50	N
217	106538	536.00	134.00	0.00	110.00	0.00	560.00	C
217	106552	469.50	170.00	0.00	125.00	0.00	514.50	C
217	106578	359.00	144.00	0.00	125.00	0.00	378.00	C
217	106587	222.00	80.00	0.00	110.00	0.00	192.00	C
217	106591	121.00	90.00	0.00	0.00	0.00	211.00	N
217	106608	715.00	152.50	0.00	125.00	0.00	742.50	C
217	106629	48.50	133.00	0.00	125.00	0.00	56.50	C
217	106659	141.50	108.00	0.00	110.00	0.00	139.50	C
217	106667	116.50	102.00	0.00	125.00	0.00	93.50	C
217	106672	265.50	144.00	0.00	125.00	0.00	284.50	C
217	106683	483.50	163.00	0.00	125.00	0.00	521.50	C
217	106715	173.00	142.50	0.00	125.00	0.00	190.50	C
217	106726	512.50	132.00	0.00	110.00	0.00	534.50	C
217	106738	138.50	148.00	0.00	110.00	0.00	176.50	C
217	106750	304.50	0.00	0.00	120.00	0.00	184.50	C
217	106775	125.50	136.00	0.00	125.00	0.00	136.50	C
217	106806	660.00	184.00	0.00	110.00	74.00	660.00	C
217	106834	660.00	160.00	0.00	110.00	50.00	660.00	C
217	106875	356.00	149.00	0.00	110.00	0.00	395.00	C
217	106886	261.00	128.00	0.00	125.00	0.00	264.00	C
217	106919	750.00	181.00	0.00	125.00	56.00	750.00	C
217	106953	750.00	170.00	0.00	125.00	45.00	750.00	C
217	106962	352.50	76.00	0.00	110.00	0.00	318.50	C
217	106990	82.00	0.00	0.00	0.00	0.00	82.00	N
217	107009	225.00	136.00	0.00	120.00	0.00	241.00	C
217	107037	359.50	168.00	0.00	125.00	0.00	402.50	C
217	107041	335.50	146.00	0.00	125.00	0.00	356.50	C
217	107050	41.00	0.00	0.00	0.00	0.00	41.00	N
217	107076	173.00	100.50	0.00	110.00	0.00	163.50	C
217	107086	704.00	190.00	0.00	125.00	19.00	750.00	C
217	107107	271.00	158.00	0.00	125.00	0.00	304.00	C
217	107135	130.50	0.00	0.00	110.00	0.00	20.50	C
217	107138	228.50	0.00	0.00	120.00	0.00	108.50	C
217	107153	11.00	0.00	0.00	0.00	0.00	11.00	N
217	107170	449.00	290.00	0.00	110.00	0.00	629.00	C
217	107174	559.50	126.00	0.00	125.00	0.00	560.50	C
217	107206	265.00	163.50	0.00	125.00	0.00	303.50	C
217	107228	262.00	166.50	0.00	110.00	0.00	318.50	C
217	107267	99.50	0.00	0.00	0.00	0.00	99.50	N
217	107295	29.50	156.00	0.00	125.00	0.00	60.50	C
217	107314	304.00	152.00	0.00	125.00	0.00	331.00	C
217	107325	256.50	0.00	0.00	125.00	0.00	131.50	C
217	107363	636.50	135.50	0.00	110.00	2.00	660.00	C
217	107391	750.00	197.00	0.00	125.00	72.00	750.00	C
217	107419	328.50	93.00	0.00	125.00	0.00	296.50	C
217	107444	716.50	182.00	0.00	125.00	23.50	750.00	C
217	107463	750.00	171.50	0.00	125.00	46.50	750.00	C
217	107499	310.00	166.00	0.00	110.00	0.00	366.00	C
217	107536	40.50	150.00	0.00	125.00	0.00	65.50	C
217	107554	311.00	122.00	0.00	125.00	0.00	308.00	C
217	107589	18.00	102.00	0.00	0.00	0.00	120.00	N
217	107623	750.00	174.00	0.00	125.00	49.00	750.00	C
217	107661	225.00	302.00	0.00	110.00	0.00	417.00	C
217	107680	185.50	144.00	0.00	125.00	0.00	204.50	C
217	107709	656.00	180.00	0.00	110.00	66.00	660.00	C
217	107740	369.00	285.00	0.00	110.00	0.00	544.00	C
217	107757	263.00	133.50	0.00	125.00	0.00	271.50	C
217	107761	241.50	0.00	60.00	110.00	0.00	191.50	C
217	107799	219.50	176.00	-8.00	125.00	0.00	262.50	C
217	107824	200.50	0.00	0.00	110.00	0.00	90.50	C
217	107838	249.00	154.00	0.00	125.00	0.00	278.00	C
217	107856	164.00	172.00	0.00	110.00	0.00	226.00	C
217	107869	220.00	142.50	0.00	125.00	0.00	237.50	C
217	107881	194.00	122.00	0.00	125.00	0.00	191.00	C
217	107893	0.00	129.50	0.00	0.00	0.00	129.50	N
217	107918	128.00	81.00	0.00	0.00	0.00	209.00	N
217	107938	109.50	122.50	0.00	0.00	0.00	232.00	N
217	107972	0.00	14.50	0.00	0.00	0.00	14.50	N
217	107977	0.00	126.00	0.00	0.00	0.00	126.00	N
217	108007	0.00	74.00	0.00	0.00	0.00	74.00	N
217	108044	0.00	164.50	0.00	0.00	0.00	164.50	N
218	100444	50.50	116.00	0.00	110.00	0.00	56.50	C
218	100466	466.00	156.00	0.00	125.00	0.00	497.00	C
218	100475	660.00	188.00	0.00	110.00	78.00	660.00	C
218	100478	660.00	182.00	0.00	110.00	72.00	660.00	C
218	100514	208.50	84.00	0.00	110.00	0.00	182.50	C
218	100546	123.00	137.50	0.00	125.00	0.00	135.50	C
218	100549	490.00	137.00	0.00	110.00	0.00	517.00	C
218	100572	512.50	144.00	0.00	125.00	0.00	531.50	C
218	100576	421.50	124.00	0.00	125.00	0.00	420.50	C
218	100604	414.50	175.50	-4.00	110.00	0.00	476.00	C
218	100643	356.00	0.00	0.00	125.00	0.00	231.00	C
218	100668	10.50	167.50	0.00	125.00	0.00	53.00	C
218	100691	379.50	117.50	0.00	110.00	0.00	387.00	C
218	100698	242.00	144.00	0.00	125.00	0.00	261.00	C
218	100709	281.50	138.00	0.00	125.00	0.00	294.50	C
218	100748	617.00	176.50	0.00	125.00	0.00	668.50	C
218	100763	605.00	138.00	0.00	125.00	0.00	618.00	C
218	100786	247.50	136.00	0.00	125.00	0.00	258.50	C
218	100805	125.00	112.00	0.00	125.00	0.00	112.00	C
218	100844	201.50	152.50	-8.00	125.00	0.00	221.00	C
218	100862	113.00	140.00	0.00	125.00	0.00	128.00	C
218	100897	247.00	154.00	0.00	110.00	0.00	291.00	C
218	100934	510.00	148.00	0.00	125.00	0.00	533.00	C
218	100953	232.50	0.00	0.00	110.00	0.00	122.50	C
218	100992	232.00	134.00	0.00	125.00	0.00	241.00	C
218	101015	154.00	142.50	0.00	110.00	0.00	186.50	C
218	101032	294.50	170.00	0.00	125.00	0.00	339.50	C
218	101073	360.50	142.00	0.00	125.00	0.00	377.50	C
218	101100	605.50	164.00	0.00	110.00	0.00	659.50	C
218	101131	330.00	172.00	0.00	110.00	0.00	392.00	C
218	101151	227.00	130.00	0.00	125.00	0.00	232.00	C
218	101173	618.00	134.50	0.00	125.00	0.00	627.50	C
218	101182	298.00	140.00	0.00	120.00	0.00	318.00	C
218	101218	415.00	152.00	0.00	125.00	0.00	442.00	C
218	101259	338.00	145.00	0.00	125.00	0.00	358.00	C
218	101285	660.00	140.00	0.00	110.00	30.00	660.00	C
218	101314	293.50	148.00	0.00	125.00	0.00	316.50	C
218	101346	726.50	196.00	0.00	125.00	47.50	750.00	C
218	101374	289.00	162.00	0.00	125.00	0.00	326.00	C
218	101387	114.00	158.00	0.00	125.00	0.00	147.00	C
218	101391	42.50	0.00	0.00	0.00	0.00	42.50	N
218	101423	410.50	164.00	0.00	110.00	0.00	464.50	C
218	101432	407.00	134.00	0.00	110.00	0.00	431.00	C
218	101446	588.50	148.00	0.00	125.00	0.00	611.50	C
218	101486	564.50	176.00	0.00	125.00	0.00	615.50	C
218	101490	750.00	190.00	0.00	125.00	65.00	750.00	C
218	101510	660.00	182.00	0.00	110.00	72.00	660.00	C
218	101528	215.50	154.00	0.00	125.00	0.00	244.50	C
218	101548	489.50	156.00	0.00	110.00	0.00	535.50	C
218	101557	289.00	193.00	0.00	120.00	0.00	362.00	C
218	101579	288.00	164.00	0.00	125.00	0.00	327.00	C
218	101603	262.00	146.00	20.00	110.00	0.00	318.00	C
218	101618	721.50	199.50	0.00	125.00	46.00	750.00	C
218	101653	587.50	151.50	0.00	125.00	0.00	614.00	C
218	101659	304.50	106.00	0.00	110.00	0.00	300.50	C
218	101663	83.50	86.00	0.00	110.00	0.00	59.50	C
218	101670	750.00	194.50	0.00	125.00	69.50	750.00	C
218	101685	3.50	64.00	0.00	0.00	0.00	67.50	N
218	101712	660.00	186.00	0.00	110.00	76.00	660.00	C
218	101749	397.50	143.50	0.00	125.00	0.00	416.00	C
218	101780	750.00	178.00	0.00	125.00	53.00	750.00	C
218	101784	64.00	0.00	0.00	0.00	0.00	64.00	N
218	101796	249.50	163.50	0.00	125.00	0.00	288.00	C
218	101830	205.50	0.00	0.00	0.00	0.00	205.50	N
218	101838	541.50	162.00	0.00	110.00	0.00	593.50	C
218	101871	28.50	142.00	0.00	110.00	0.00	60.50	C
218	101883	27.00	0.00	0.00	0.00	0.00	27.00	N
218	101886	180.50	92.50	0.00	110.00	0.00	163.00	C
218	101897	490.50	136.50	0.00	125.00	0.00	502.00	C
218	101938	633.50	148.00	0.00	125.00	0.00	656.50	C
218	101971	282.00	138.00	0.00	125.00	0.00	295.00	C
218	102001	134.50	127.00	0.00	125.00	0.00	136.50	C
218	102026	269.50	166.00	0.00	110.00	0.00	325.50	C
218	102054	383.50	170.00	0.00	125.00	0.00	428.50	C
218	102082	159.50	153.00	0.00	125.00	0.00	187.50	C
218	102098	220.50	156.00	0.00	120.00	0.00	256.50	C
218	102133	303.50	181.00	0.00	110.00	0.00	374.50	C
218	102160	750.00	142.00	0.00	125.00	17.00	750.00	C
218	102192	750.00	188.00	0.00	125.00	63.00	750.00	C
218	102203	268.00	94.00	0.00	110.00	0.00	252.00	C
218	102216	397.00	158.00	0.00	125.00	0.00	430.00	C
218	102234	750.00	176.50	0.00	125.00	51.50	750.00	C
218	102261	482.00	146.00	0.00	125.00	0.00	503.00	C
218	102291	132.00	174.00	0.00	110.00	0.00	196.00	C
218	102312	212.50	136.00	0.00	125.00	0.00	223.50	C
218	102325	466.00	146.00	0.00	125.00	0.00	487.00	C
218	102362	509.50	134.00	0.00	125.00	0.00	518.50	C
218	102382	623.00	140.00	0.00	125.00	0.00	638.00	C
218	102402	181.00	174.00	0.00	125.00	0.00	230.00	C
218	102434	563.50	160.00	0.00	125.00	0.00	598.50	C
218	102441	205.00	0.00	0.00	110.00	0.00	95.00	C
218	102469	216.50	88.00	0.00	125.00	0.00	179.50	C
218	102500	219.50	148.00	0.00	125.00	0.00	242.50	C
218	102516	591.50	114.50	0.00	110.00	0.00	596.00	C
218	102536	253.50	125.00	0.00	125.00	0.00	253.50	C
218	102541	202.50	141.50	0.00	125.00	0.00	219.00	C
218	102577	342.50	144.00	0.00	125.00	0.00	361.50	C
218	102612	162.50	0.00	0.00	125.00	0.00	37.50	C
218	102642	138.00	94.00	0.00	125.00	0.00	107.00	C
218	102682	258.50	190.00	0.00	125.00	0.00	323.50	C
218	102706	244.50	0.00	0.00	110.00	0.00	134.50	C
218	102711	191.50	152.50	0.00	125.00	0.00	219.00	C
218	102749	579.00	0.00	0.00	125.00	0.00	454.00	C
218	102770	660.00	136.00	0.00	110.00	26.00	660.00	C
218	102800	281.00	0.00	0.00	125.00	0.00	156.00	C
218	102803	732.00	170.00	0.00	125.00	27.00	750.00	C
218	102837	583.50	0.00	0.00	110.00	0.00	473.50	C
218	102876	358.00	140.00	0.00	125.00	0.00	373.00	C
218	102909	307.50	106.00	0.00	125.00	0.00	288.50	C
218	102950	262.00	137.00	0.00	110.00	0.00	289.00	C
218	102953	160.00	154.50	0.00	125.00	0.00	189.50	C
218	102964	338.50	158.50	0.00	110.00	0.00	387.00	C
218	102991	660.00	172.00	0.00	110.00	62.00	660.00	C
218	103017	275.50	106.00	0.00	125.00	0.00	256.50	C
218	103038	96.50	188.00	0.00	110.00	0.00	174.50	C
218	103047	750.00	156.00	0.00	125.00	31.00	750.00	C
218	103084	34.50	107.00	0.00	125.00	0.00	16.50	C
218	103115	294.00	164.50	0.00	125.00	0.00	333.50	C
218	103122	694.50	152.00	0.00	125.00	0.00	721.50	C
218	103139	73.00	162.00	0.00	125.00	0.00	110.00	C
218	103147	503.50	140.00	0.00	110.00	0.00	533.50	C
218	103172	499.50	134.00	0.00	125.00	0.00	508.50	C
218	103180	318.00	161.50	0.00	110.00	0.00	369.50	C
218	103194	465.50	156.00	0.00	125.00	0.00	496.50	C
218	103218	671.00	156.00	0.00	125.00	0.00	702.00	C
218	103235	51.00	126.00	0.00	125.00	0.00	52.00	C
218	103272	58.00	120.00	0.00	110.00	0.00	68.00	C
218	103298	198.00	178.00	0.00	125.00	0.00	251.00	C
218	103314	750.00	186.00	0.00	125.00	61.00	750.00	C
218	103353	690.50	160.00	0.00	125.00	0.00	725.50	C
218	103382	258.00	176.00	0.00	110.00	0.00	324.00	C
218	103396	588.00	134.00	0.00	125.00	0.00	597.00	C
218	103404	471.00	146.00	0.00	110.00	0.00	507.00	C
218	103417	280.00	152.00	0.00	125.00	0.00	307.00	C
218	103443	442.50	178.00	0.00	125.00	0.00	495.50	C
218	103454	316.00	148.00	0.00	120.00	0.00	344.00	C
218	103470	404.50	126.00	0.00	125.00	0.00	405.50	C
218	103478	379.50	144.00	0.00	125.00	0.00	398.50	C
218	103503	649.50	138.00	0.00	110.00	17.50	660.00	C
218	103530	729.50	170.00	0.00	125.00	24.50	750.00	C
218	103555	289.00	172.00	0.00	110.00	0.00	351.00	C
218	103582	750.00	174.00	0.00	125.00	49.00	750.00	C
218	103605	480.00	176.00	0.00	120.00	56.00	480.00	C
218	103620	514.00	142.00	0.00	110.00	0.00	546.00	C
218	103643	183.50	0.00	0.00	125.00	0.00	58.50	C
218	103670	70.50	0.00	0.00	0.00	0.00	70.50	N
218	103707	170.00	154.50	0.00	110.00	0.00	214.50	C
218	103748	555.00	158.00	0.00	125.00	0.00	588.00	C
218	103773	419.00	149.50	0.00	120.00	0.00	448.50	C
218	103780	177.00	112.00	0.00	110.00	0.00	179.00	C
218	103810	185.50	146.00	0.00	125.00	0.00	206.50	C
218	103815	127.50	130.00	0.00	110.00	0.00	147.50	C
218	103841	750.00	152.00	0.00	125.00	27.00	750.00	C
218	103871	40.00	156.00	0.00	125.00	0.00	71.00	C
218	103881	542.00	85.50	0.00	125.00	0.00	502.50	C
218	103920	412.50	160.00	0.00	110.00	0.00	462.50	C
218	103940	169.50	0.00	0.00	110.00	0.00	59.50	C
218	103973	434.50	158.00	0.00	110.00	0.00	482.50	C
218	103984	194.50	84.00	0.00	120.00	0.00	158.50	C
218	104019	111.00	124.00	0.00	125.00	0.00	110.00	C
218	104034	171.00	120.00	0.00	110.00	0.00	181.00	C
218	104054	486.00	138.00	0.00	125.00	0.00	499.00	C
218	104070	427.50	182.00	0.00	110.00	0.00	499.50	C
218	104086	453.00	150.00	0.00	125.00	0.00	478.00	C
218	104091	262.00	134.00	0.00	110.00	0.00	286.00	C
218	104130	750.00	200.00	0.00	125.00	75.00	750.00	C
218	104157	178.50	116.00	0.00	125.00	0.00	169.50	C
218	104195	453.50	0.00	0.00	125.00	0.00	328.50	C
218	104230	204.50	124.00	0.00	125.00	0.00	203.50	C
218	104252	750.00	176.50	0.00	125.00	51.50	750.00	C
218	104274	335.50	166.00	0.00	110.00	0.00	391.50	C
218	104289	97.50	136.00	0.00	125.00	0.00	108.50	C
218	104320	404.00	134.00	0.00	125.00	0.00	413.00	C
218	104336	368.00	162.00	0.00	110.00	0.00	420.00	C
218	104346	81.00	0.00	0.00	0.00	0.00	81.00	N
218	104383	636.50	160.00	0.00	110.00	26.50	660.00	C
218	104410	360.00	370.50	0.00	120.00	130.50	480.00	C
218	104438	505.50	177.50	0.00	125.00	0.00	558.00	C
218	104453	644.50	166.00	0.00	125.00	0.00	685.50	C
218	104474	308.00	242.00	0.00	125.00	0.00	425.00	C
218	104485	750.00	168.00	0.00	125.00	43.00	750.00	C
218	104499	119.50	122.00	0.00	125.00	0.00	116.50	C
218	104523	543.00	122.00	0.00	110.00	0.00	555.00	C
218	104558	365.50	162.00	0.00	125.00	0.00	402.50	C
218	104567	28.00	162.00	0.00	125.00	0.00	65.00	C
218	104584	255.50	133.50	0.00	125.00	0.00	264.00	C
218	104614	357.00	174.00	0.00	125.00	0.00	406.00	C
218	104643	660.00	182.00	0.00	110.00	72.00	660.00	C
218	104670	174.50	152.00	0.00	125.00	0.00	201.50	C
218	104683	750.00	144.00	0.00	125.00	19.00	750.00	C
218	104708	329.00	130.00	0.00	125.00	0.00	334.00	C
218	104714	499.50	128.50	0.00	125.00	0.00	503.00	C
218	104731	750.00	186.00	0.00	125.00	61.00	750.00	C
218	104749	155.50	0.00	0.00	0.00	0.00	155.50	N
218	104757	392.50	117.50	0.00	125.00	0.00	385.00	C
218	104789	128.00	66.00	0.00	125.00	0.00	69.00	C
218	104829	750.00	196.00	0.00	125.00	71.00	750.00	C
218	104832	130.50	90.50	0.00	125.00	0.00	96.00	C
218	104871	509.00	146.50	0.00	125.00	0.00	530.50	C
218	104882	326.50	116.00	0.00	110.00	0.00	332.50	C
218	104901	556.50	144.00	0.00	110.00	0.00	590.50	C
218	104920	125.50	0.00	0.00	110.00	0.00	15.50	C
218	104955	345.50	168.00	0.00	110.00	0.00	403.50	C
218	104975	222.00	138.00	0.00	125.00	0.00	235.00	C
218	104984	63.50	0.00	0.00	0.00	0.00	63.50	N
218	104995	286.50	142.00	0.00	110.00	0.00	318.50	C
218	105029	591.00	142.50	0.00	110.00	0.00	623.50	C
218	105045	119.50	74.00	0.00	0.00	0.00	193.50	N
218	105064	478.00	145.50	0.00	125.00	0.00	498.50	C
218	105088	89.00	0.00	0.00	0.00	0.00	89.00	N
218	105097	750.00	134.00	0.00	125.00	9.00	750.00	C
218	105125	558.50	172.00	0.00	125.00	0.00	605.50	C
218	105147	750.00	168.00	0.00	125.00	43.00	750.00	C
218	105166	174.00	151.00	0.00	125.00	0.00	200.00	C
218	105175	98.00	154.00	0.00	110.00	0.00	142.00	C
218	105188	92.50	0.00	0.00	0.00	0.00	92.50	N
218	105209	94.50	0.00	0.00	0.00	0.00	94.50	N
218	105243	204.50	149.50	0.00	110.00	0.00	244.00	C
218	105265	660.00	172.00	0.00	110.00	62.00	660.00	C
218	105280	173.00	142.50	0.00	125.00	0.00	190.50	C
218	105286	221.50	138.00	0.00	110.00	0.00	249.50	C
218	105304	159.50	158.00	0.00	125.00	0.00	192.50	C
218	105327	164.50	189.50	0.00	125.00	0.00	229.00	C
218	105352	463.00	160.00	0.00	125.00	0.00	498.00	C
218	105372	604.00	182.50	0.00	125.00	0.00	661.50	C
218	105393	480.00	138.00	0.00	120.00	18.00	480.00	C
218	105420	323.00	150.00	0.00	110.00	0.00	363.00	C
218	105438	417.50	144.00	0.00	110.00	0.00	451.50	C
218	105458	308.00	146.00	0.00	110.00	0.00	344.00	C
218	105476	77.00	126.00	0.00	120.00	0.00	83.00	C
218	105509	215.50	0.00	0.00	110.00	0.00	105.50	C
218	105533	180.00	152.00	0.00	125.00	0.00	207.00	C
218	105544	626.00	166.00	0.00	125.00	0.00	667.00	C
218	105566	737.50	176.00	0.00	125.00	38.50	750.00	C
218	105604	281.50	148.00	0.00	110.00	0.00	319.50	C
218	105615	137.00	157.00	0.00	110.00	0.00	184.00	C
218	105644	750.00	182.00	0.00	125.00	57.00	750.00	C
218	105660	332.00	162.00	0.00	125.00	0.00	369.00	C
218	105685	6.50	164.00	0.00	110.00	0.00	60.50	C
218	105707	341.00	112.00	0.00	125.00	0.00	328.00	C
218	105747	104.00	0.00	0.00	0.00	0.00	104.00	N
218	105776	361.00	167.00	0.00	110.00	0.00	418.00	C
218	105814	112.50	0.00	0.00	0.00	0.00	112.50	N
218	105834	152.50	160.00	0.00	120.00	0.00	192.50	C
218	105859	750.00	178.00	0.00	125.00	53.00	750.00	C
218	105886	86.50	110.00	0.00	125.00	0.00	71.50	C
218	105923	78.00	146.00	0.00	110.00	0.00	114.00	C
218	105939	102.00	139.50	0.00	125.00	0.00	116.50	C
218	105949	656.50	160.00	0.00	110.00	46.50	660.00	C
218	105989	426.00	136.00	0.00	125.00	0.00	437.00	C
218	106028	489.50	84.00	0.00	110.00	0.00	463.50	C
218	106046	736.00	180.00	0.00	125.00	41.00	750.00	C
218	106083	660.00	124.00	0.00	125.00	0.00	659.00	C
218	106105	300.00	165.50	0.00	110.00	0.00	355.50	C
218	106123	666.00	132.50	0.00	125.00	0.00	673.50	C
218	106145	73.00	124.00	0.00	125.00	0.00	72.00	C
218	106166	750.00	174.00	0.00	125.00	49.00	750.00	C
218	106192	250.00	148.00	0.00	110.00	0.00	288.00	C
218	106223	197.50	149.00	0.00	110.00	0.00	236.50	C
218	106244	750.00	197.00	0.00	125.00	72.00	750.00	C
218	106262	278.50	135.00	0.00	110.00	0.00	303.50	C
218	106283	343.50	164.00	0.00	120.00	0.00	387.50	C
218	106289	470.50	130.00	0.00	125.00	0.00	475.50	C
218	106294	553.00	136.00	0.00	125.00	0.00	564.00	C
218	106298	660.00	182.00	0.00	110.00	72.00	660.00	C
218	106313	461.50	129.00	0.00	120.00	0.00	470.50	C
218	106323	698.50	156.00	0.00	125.00	0.00	729.50	C
218	106362	750.00	184.00	0.00	125.00	59.00	750.00	C
218	106378	281.50	139.00	0.00	110.00	0.00	310.50	C
218	106411	210.50	140.00	0.00	125.00	0.00	225.50	C
218	106428	732.00	120.00	0.00	125.00	0.00	727.00	C
218	106431	268.00	170.00	0.00	110.00	0.00	328.00	C
218	106456	750.00	190.50	0.00	125.00	65.50	750.00	C
218	106488	480.00	174.00	0.00	120.00	54.00	480.00	C
218	106507	425.00	118.00	0.00	125.00	0.00	418.00	C
218	106516	283.50	0.00	0.00	0.00	0.00	283.50	N
218	106538	560.00	116.00	0.00	110.00	0.00	566.00	C
218	106552	514.50	148.50	0.00	125.00	0.00	538.00	C
218	106578	378.00	175.00	0.00	125.00	0.00	428.00	C
218	106587	192.00	0.00	0.00	110.00	0.00	82.00	C
218	106591	211.00	36.00	0.00	0.00	0.00	247.00	N
218	106608	742.50	134.00	0.00	125.00	1.50	750.00	C
218	106629	56.50	114.00	60.00	125.00	0.00	105.50	C
218	106659	139.50	148.00	0.00	110.00	0.00	177.50	C
218	106667	93.50	148.00	0.00	125.00	0.00	116.50	C
218	106672	284.50	124.00	0.00	125.00	0.00	283.50	C
218	106683	521.50	140.00	0.00	125.00	0.00	536.50	C
218	106715	190.50	118.00	0.00	125.00	0.00	183.50	C
218	106726	534.50	167.00	0.00	110.00	0.00	591.50	C
218	106738	176.50	118.00	0.00	110.00	0.00	184.50	C
218	106750	184.50	333.00	40.00	120.00	0.00	437.50	C
218	106775	136.50	140.00	0.00	125.00	0.00	151.50	C
218	106806	660.00	168.50	0.00	110.00	58.50	660.00	C
218	106834	660.00	154.00	0.00	110.00	44.00	660.00	C
218	106875	395.00	158.00	0.00	110.00	0.00	443.00	C
218	106886	264.00	134.00	0.00	125.00	0.00	273.00	C
218	106919	750.00	184.00	0.00	125.00	59.00	750.00	C
218	106953	750.00	202.50	0.00	125.00	77.50	750.00	C
218	106962	318.50	174.50	0.00	110.00	0.00	383.00	C
218	106990	82.00	0.00	0.00	0.00	0.00	82.00	N
218	107009	241.00	162.00	0.00	120.00	0.00	283.00	C
218	107037	402.50	158.00	0.00	125.00	0.00	435.50	C
218	107041	356.50	154.00	0.00	125.00	0.00	385.50	C
218	107050	41.00	0.00	0.00	0.00	0.00	41.00	N
218	107076	163.50	162.00	0.00	110.00	0.00	215.50	C
218	107086	750.00	178.00	0.00	125.00	53.00	750.00	C
218	107107	304.00	138.00	0.00	125.00	0.00	317.00	C
218	107135	20.50	138.00	0.00	110.00	0.00	48.50	C
218	107138	108.50	298.00	0.00	120.00	0.00	286.50	C
218	107153	11.00	42.00	0.00	0.00	0.00	53.00	N
218	107170	629.00	149.00	0.00	110.00	8.00	660.00	C
218	107174	560.50	150.00	0.00	125.00	0.00	585.50	C
218	107206	303.50	146.00	0.00	125.00	0.00	324.50	C
218	107228	318.50	176.00	0.00	110.00	0.00	384.50	C
218	107267	99.50	0.00	0.00	0.00	0.00	99.50	N
218	107295	60.50	66.00	0.00	125.00	0.00	1.50	C
218	107314	331.00	154.00	0.00	125.00	0.00	360.00	C
218	107325	131.50	0.00	0.00	125.00	0.00	6.50	C
218	107363	660.00	146.00	0.00	110.00	36.00	660.00	C
218	107391	750.00	179.00	0.00	125.00	54.00	750.00	C
218	107419	296.50	136.00	0.00	125.00	0.00	307.50	C
218	107444	750.00	182.00	0.00	125.00	57.00	750.00	C
218	107463	750.00	163.00	0.00	125.00	38.00	750.00	C
218	107499	366.00	146.00	0.00	110.00	0.00	402.00	C
218	107536	65.50	70.50	0.00	125.00	0.00	11.00	C
218	107554	308.00	174.00	0.00	125.00	0.00	357.00	C
218	107589	120.00	44.00	0.00	0.00	0.00	164.00	N
218	107623	750.00	184.00	0.00	125.00	59.00	750.00	C
218	107661	417.00	133.00	0.00	110.00	0.00	440.00	C
218	107680	204.50	148.00	0.00	125.00	0.00	227.50	C
218	107709	660.00	182.00	0.00	110.00	72.00	660.00	C
218	107740	544.00	149.50	0.00	110.00	0.00	583.50	C
218	107757	271.50	146.50	0.00	125.00	0.00	293.00	C
218	107761	191.50	68.00	0.00	110.00	0.00	149.50	C
218	107799	262.50	144.50	0.00	125.00	0.00	282.00	C
218	107824	90.50	174.00	0.00	110.00	0.00	154.50	C
218	107838	278.00	110.00	0.00	125.00	0.00	263.00	C
218	107856	226.00	154.00	0.00	110.00	0.00	270.00	C
218	107869	237.50	150.00	0.00	125.00	0.00	262.50	C
218	107881	191.00	158.00	0.00	125.00	0.00	224.00	C
218	107893	129.50	0.00	0.00	0.00	0.00	129.50	N
218	107918	209.00	121.00	0.00	110.00	0.00	220.00	C
218	107938	232.00	130.00	0.00	125.00	0.00	237.00	C
218	107972	14.50	178.00	0.00	0.00	0.00	192.50	N
218	107977	126.00	169.00	0.00	0.00	0.00	295.00	N
218	108007	74.00	186.00	0.00	110.00	0.00	150.00	C
218	108044	164.50	201.50	0.00	125.00	0.00	241.00	C
218	108071	0.00	70.00	0.00	0.00	0.00	70.00	N
218	108085	0.00	126.00	0.00	0.00	0.00	126.00	N
218	108093	0.00	188.50	0.00	0.00	0.00	188.50	N
218	108133	0.00	82.00	0.00	0.00	0.00	82.00	N
219	100444	56.50	88.00	0.00	110.00	0.00	34.50	C
219	100466	497.00	174.50	0.00	125.00	0.00	546.50	C
219	100475	660.00	204.00	0.00	110.00	94.00	660.00	C
219	100478	660.00	204.00	0.00	110.00	94.00	660.00	C
219	100514	182.50	144.00	0.00	110.00	0.00	216.50	C
219	100546	135.50	197.00	0.00	125.00	0.00	207.50	C
219	100549	517.00	183.00	0.00	110.00	0.00	590.00	C
219	100572	531.50	129.00	0.00	125.00	0.00	535.50	C
219	100576	420.50	159.50	0.00	125.00	0.00	455.00	C
219	100604	476.00	140.00	0.00	110.00	0.00	506.00	C
219	100643	231.00	130.00	0.00	125.00	0.00	236.00	C
219	100668	53.00	140.00	0.00	125.00	0.00	68.00	C
219	100691	387.00	146.00	0.00	110.00	0.00	423.00	C
219	100698	261.00	162.00	0.00	125.00	0.00	298.00	C
219	100709	294.50	112.00	0.00	125.00	0.00	281.50	C
219	100748	668.50	174.00	0.00	125.00	0.00	717.50	C
219	100763	618.00	144.00	-4.00	125.00	0.00	633.00	C
219	100786	258.50	0.00	0.00	125.00	0.00	133.50	C
219	100805	112.00	122.00	0.00	125.00	0.00	109.00	C
219	100844	221.00	112.00	0.00	125.00	0.00	208.00	C
219	100862	128.00	198.00	0.00	125.00	0.00	201.00	C
219	100897	291.00	140.00	0.00	110.00	0.00	321.00	C
219	100934	533.00	156.00	0.00	125.00	0.00	564.00	C
219	100953	122.50	112.00	0.00	110.00	0.00	124.50	C
219	100992	241.00	126.00	0.00	125.00	0.00	242.00	C
219	101015	186.50	150.00	0.00	110.00	0.00	226.50	C
219	101032	339.50	156.00	120.50	125.00	0.00	491.00	C
219	101073	377.50	142.00	0.00	125.00	0.00	394.50	C
219	101100	659.50	167.50	0.00	110.00	57.00	660.00	C
219	101131	392.00	0.00	0.00	110.00	0.00	282.00	C
219	101151	232.00	206.00	0.00	125.00	0.00	313.00	C
219	101173	627.50	143.00	0.00	125.00	0.00	645.50	C
219	101182	318.00	158.00	0.00	120.00	0.00	356.00	C
219	101218	442.00	170.50	0.00	125.00	0.00	487.50	C
219	101259	358.00	148.50	0.00	125.00	0.00	381.50	C
219	101285	660.00	120.00	0.00	110.00	10.00	660.00	C
219	101314	316.50	116.00	0.00	125.00	0.00	307.50	C
219	101346	750.00	175.00	0.00	125.00	50.00	750.00	C
219	101374	326.00	158.00	0.00	125.00	0.00	359.00	C
219	101387	147.00	103.50	0.00	125.00	0.00	125.50	C
219	101391	42.50	0.00	0.00	0.00	0.00	42.50	N
219	101423	464.50	140.00	0.00	110.00	0.00	494.50	C
219	101432	431.00	144.00	0.00	110.00	0.00	465.00	C
219	101446	611.50	154.00	0.00	125.00	0.00	640.50	C
219	101486	615.50	130.50	0.00	125.00	0.00	621.00	C
219	101490	750.00	148.00	0.00	125.00	23.00	750.00	C
219	101510	660.00	186.00	0.00	110.00	76.00	660.00	C
219	101528	244.50	166.00	0.00	125.00	0.00	285.50	C
219	101548	535.50	200.00	0.00	110.00	0.00	625.50	C
219	101557	362.00	158.00	0.00	120.00	0.00	400.00	C
219	101579	327.00	138.00	0.00	125.00	0.00	340.00	C
219	101603	318.00	174.00	0.00	110.00	0.00	382.00	C
219	101618	750.00	176.00	0.00	125.00	51.00	750.00	C
219	101653	614.00	166.00	0.00	125.00	0.00	655.00	C
219	101659	300.50	112.00	0.00	110.00	0.00	302.50	C
219	101663	59.50	152.00	0.00	110.00	0.00	101.50	C
219	101670	750.00	208.00	0.00	125.00	83.00	750.00	C
219	101685	67.50	0.00	0.00	0.00	0.00	67.50	N
219	101712	660.00	192.00	0.00	110.00	82.00	660.00	C
219	101749	416.00	152.00	0.00	125.00	0.00	443.00	C
219	101780	750.00	176.00	0.00	125.00	51.00	750.00	C
219	101784	64.00	0.00	0.00	0.00	0.00	64.00	N
219	101796	288.00	168.50	0.00	125.00	0.00	331.50	C
219	101830	205.50	0.00	0.00	0.00	0.00	205.50	N
219	101838	593.50	136.00	0.00	110.00	0.00	619.50	C
219	101871	60.50	82.00	0.00	110.00	0.00	32.50	C
219	101883	27.00	0.00	0.00	0.00	0.00	27.00	N
219	101886	163.00	154.00	0.00	110.00	0.00	207.00	C
219	101897	502.00	142.00	0.00	125.00	0.00	519.00	C
219	101938	656.50	128.00	0.00	125.00	0.00	659.50	C
219	101971	295.00	170.00	0.00	125.00	0.00	340.00	C
219	102001	136.50	0.00	0.00	125.00	0.00	11.50	C
219	102026	325.50	173.50	0.00	110.00	0.00	389.00	C
219	102054	428.50	155.50	0.00	125.00	0.00	459.00	C
219	102082	187.50	142.00	0.00	125.00	0.00	204.50	C
219	102098	256.50	184.00	0.00	120.00	0.00	320.50	C
219	102133	374.50	183.50	0.00	110.00	0.00	448.00	C
219	102160	750.00	174.50	0.00	125.00	49.50	750.00	C
219	102192	750.00	156.00	0.00	125.00	31.00	750.00	C
219	102203	252.00	94.00	0.00	110.00	0.00	236.00	C
219	102216	430.00	176.00	0.00	125.00	0.00	481.00	C
219	102234	750.00	87.00	0.00	125.00	0.00	712.00	C
219	102261	503.00	149.00	0.00	125.00	0.00	527.00	C
219	102291	196.00	136.00	0.00	110.00	0.00	222.00	C
219	102312	223.50	0.00	0.00	125.00	0.00	98.50	C
219	102325	487.00	146.00	0.00	125.00	0.00	508.00	C
219	102362	518.50	140.00	0.00	125.00	0.00	533.50	C
219	102382	638.00	150.00	0.00	125.00	0.00	663.00	C
219	102402	230.00	152.00	0.00	125.00	0.00	257.00	C
219	102434	598.50	128.00	0.00	125.00	0.00	601.50	C
219	102441	95.00	0.00	0.00	0.00	0.00	95.00	N
219	102469	179.50	128.00	0.00	125.00	0.00	182.50	C
219	102500	242.50	174.00	0.00	125.00	0.00	291.50	C
219	102516	596.00	130.00	0.00	110.00	0.00	616.00	C
219	102536	253.50	150.50	0.00	125.00	0.00	279.00	C
219	102541	219.00	148.00	0.00	125.00	0.00	242.00	C
219	102577	361.50	170.00	0.00	125.00	0.00	406.50	C
219	102612	37.50	0.00	0.00	0.00	0.00	37.50	N
219	102642	107.00	221.50	0.00	125.00	0.00	203.50	C
219	102682	323.50	144.00	0.00	125.00	0.00	342.50	C
219	102706	134.50	0.00	0.00	110.00	0.00	24.50	C
219	102711	219.00	165.50	0.00	125.00	0.00	259.50	C
219	102749	454.00	156.00	0.00	125.00	0.00	485.00	C
219	102770	660.00	0.00	0.00	110.00	0.00	550.00	C
219	102800	156.00	43.00	0.00	125.00	0.00	74.00	C
219	102803	750.00	170.00	0.00	125.00	45.00	750.00	C
219	102837	473.50	59.00	0.00	110.00	0.00	422.50	C
219	102876	373.00	128.00	0.00	125.00	0.00	376.00	C
219	102909	288.50	170.00	0.00	125.00	0.00	333.50	C
219	102950	289.00	132.50	0.00	110.00	0.00	311.50	C
219	102953	189.50	131.00	0.00	125.00	0.00	195.50	C
219	102964	387.00	162.00	0.00	110.00	0.00	439.00	C
219	102991	660.00	196.00	0.00	110.00	86.00	660.00	C
219	103017	256.50	102.00	0.00	125.00	0.00	233.50	C
219	103038	174.50	131.00	0.00	110.00	0.00	195.50	C
219	103047	750.00	172.00	0.00	125.00	47.00	750.00	C
219	103084	16.50	132.00	0.00	125.00	0.00	23.50	C
219	103115	333.50	137.50	0.00	125.00	0.00	346.00	C
219	103122	721.50	148.00	0.00	125.00	0.00	744.50	C
219	103139	110.00	200.50	0.00	125.00	0.00	185.50	C
219	103147	533.50	157.50	0.00	110.00	0.00	581.00	C
219	103172	508.50	159.00	0.00	125.00	0.00	542.50	C
219	103180	369.50	144.00	0.00	110.00	0.00	403.50	C
219	103194	496.50	172.00	0.00	125.00	0.00	543.50	C
219	103218	702.00	124.00	0.00	125.00	0.00	701.00	C
219	103235	52.00	132.00	0.00	125.00	0.00	59.00	C
219	103272	68.00	0.00	0.00	0.00	0.00	68.00	N
219	103298	251.00	0.00	0.00	125.00	0.00	126.00	C
219	103314	750.00	188.00	0.00	125.00	63.00	750.00	C
219	103353	725.50	164.00	96.00	125.00	110.50	750.00	C
219	103382	324.00	142.00	0.00	110.00	0.00	356.00	C
219	103396	597.00	138.00	0.00	125.00	0.00	610.00	C
219	103404	507.00	138.00	0.00	110.00	0.00	535.00	C
219	103417	307.00	138.00	0.00	125.00	0.00	320.00	C
219	103443	495.50	154.00	0.00	125.00	0.00	524.50	C
219	103454	344.00	220.00	0.00	120.00	0.00	444.00	C
219	103470	405.50	160.00	0.00	125.00	0.00	440.50	C
219	103478	398.50	171.50	0.00	125.00	0.00	445.00	C
219	103503	660.00	168.00	0.00	110.00	58.00	660.00	C
219	103530	750.00	174.00	0.00	125.00	49.00	750.00	C
219	103555	351.00	130.00	0.00	110.00	0.00	371.00	C
219	103582	750.00	182.00	0.00	125.00	57.00	750.00	C
219	103605	480.00	184.00	0.00	120.00	64.00	480.00	C
219	103620	546.00	0.00	0.00	110.00	0.00	436.00	C
219	103643	58.50	99.00	0.00	125.00	0.00	32.50	C
219	103670	70.50	0.00	0.00	0.00	0.00	70.50	N
219	103707	214.50	0.00	0.00	110.00	0.00	104.50	C
219	103748	588.00	144.00	0.00	125.00	0.00	607.00	C
219	103773	448.50	146.00	0.00	120.00	0.00	474.50	C
219	103780	179.00	0.00	0.00	110.00	0.00	69.00	C
219	103810	206.50	150.00	0.00	125.00	0.00	231.50	C
219	103815	147.50	144.00	0.00	110.00	0.00	181.50	C
219	103841	750.00	128.00	0.00	125.00	3.00	750.00	C
219	103871	71.00	90.00	0.00	125.00	0.00	36.00	C
219	103881	502.50	150.00	0.00	125.00	0.00	527.50	C
219	103920	462.50	124.00	0.00	110.00	0.00	476.50	C
219	103940	59.50	64.50	0.00	110.00	0.00	14.00	C
219	103973	482.50	120.00	0.00	110.00	0.00	492.50	C
219	103984	158.50	0.00	0.00	120.00	0.00	38.50	C
219	104019	110.00	120.50	0.00	125.00	0.00	105.50	C
219	104034	181.00	90.00	0.00	110.00	0.00	161.00	C
219	104054	499.00	170.00	38.00	125.00	0.00	582.00	C
219	104070	499.50	136.00	0.00	110.00	0.00	525.50	C
219	104086	478.00	158.00	0.00	125.00	0.00	511.00	C
219	104091	286.00	168.00	0.00	110.00	0.00	344.00	C
219	104130	750.00	168.00	0.00	125.00	43.00	750.00	C
219	104157	169.50	214.00	0.00	125.00	0.00	258.50	C
219	104195	328.50	0.00	0.00	125.00	0.00	203.50	C
219	104230	203.50	62.50	0.00	125.00	0.00	141.00	C
219	104252	750.00	196.00	0.00	125.00	71.00	750.00	C
219	104274	391.50	134.00	0.00	110.00	0.00	415.50	C
219	104289	108.50	110.00	0.00	125.00	0.00	93.50	C
219	104320	413.00	134.50	0.00	125.00	0.00	422.50	C
219	104336	420.00	168.00	0.00	110.00	0.00	478.00	C
219	104346	81.00	0.00	0.00	0.00	0.00	81.00	N
219	104383	660.00	116.00	0.00	110.00	6.00	660.00	C
219	104410	480.00	196.00	0.00	120.00	76.00	480.00	C
219	104438	558.00	144.00	0.00	125.00	0.00	577.00	C
219	104453	685.50	162.00	0.00	125.00	0.00	722.50	C
219	104474	425.00	156.00	0.00	125.00	0.00	456.00	C
219	104485	750.00	183.50	0.00	125.00	58.50	750.00	C
219	104499	116.50	176.00	0.00	125.00	0.00	167.50	C
219	104523	555.00	178.00	0.00	110.00	0.00	623.00	C
219	104558	402.50	116.00	0.00	125.00	0.00	393.50	C
219	104567	65.00	98.00	0.00	125.00	0.00	38.00	C
219	104584	264.00	0.00	0.00	125.00	0.00	139.00	C
219	104614	406.00	140.00	0.00	125.00	0.00	421.00	C
219	104643	660.00	188.00	0.00	110.00	78.00	660.00	C
219	104670	201.50	142.00	0.00	125.00	0.00	218.50	C
219	104683	750.00	164.00	0.00	125.00	39.00	750.00	C
219	104708	334.00	134.00	0.00	125.00	0.00	343.00	C
219	104714	503.00	158.00	0.00	125.00	0.00	536.00	C
219	104731	750.00	172.00	0.00	125.00	47.00	750.00	C
219	104749	155.50	66.00	0.00	0.00	0.00	221.50	N
219	104757	385.00	142.50	0.00	125.00	0.00	402.50	C
219	104789	69.00	124.50	24.00	125.00	0.00	92.50	C
219	104829	750.00	178.00	0.00	125.00	53.00	750.00	C
219	104832	96.00	111.00	0.00	125.00	0.00	82.00	C
219	104871	530.50	156.50	0.00	125.00	0.00	562.00	C
219	104882	332.50	110.00	0.00	110.00	0.00	332.50	C
219	104901	590.50	163.50	0.00	110.00	0.00	644.00	C
219	104920	15.50	83.00	0.00	0.00	0.00	98.50	N
219	104955	403.50	156.00	0.00	110.00	0.00	449.50	C
219	104975	235.00	107.50	0.00	125.00	0.00	217.50	C
219	104984	63.50	110.00	0.00	120.00	0.00	53.50	C
219	104995	318.50	156.50	0.00	110.00	0.00	365.00	C
219	105029	623.50	184.00	0.00	110.00	37.50	660.00	C
219	105045	193.50	0.00	0.00	0.00	0.00	193.50	N
219	105064	498.50	128.00	0.00	125.00	0.00	501.50	C
219	105088	89.00	102.00	0.00	120.00	0.00	71.00	C
219	105097	750.00	152.00	0.00	125.00	27.00	750.00	C
219	105125	605.50	138.00	0.00	125.00	0.00	618.50	C
219	105147	750.00	162.50	0.00	125.00	37.50	750.00	C
219	105166	200.00	98.00	0.00	125.00	0.00	173.00	C
219	105175	142.00	121.00	0.00	110.00	0.00	153.00	C
219	105188	92.50	90.00	0.00	120.00	0.00	62.50	C
219	105209	94.50	0.00	0.00	0.00	0.00	94.50	N
219	105243	244.00	0.00	0.00	110.00	0.00	134.00	C
219	105265	660.00	192.00	0.00	110.00	82.00	660.00	C
219	105280	190.50	122.00	0.00	125.00	0.00	187.50	C
219	105286	249.50	142.00	0.00	110.00	0.00	281.50	C
219	105304	192.50	120.50	0.00	125.00	0.00	188.00	C
219	105327	229.00	92.50	0.00	125.00	0.00	196.50	C
219	105352	498.00	164.00	0.00	125.00	0.00	537.00	C
219	105372	661.50	139.00	0.00	125.00	0.00	675.50	C
219	105393	480.00	142.00	0.00	120.00	22.00	480.00	C
219	105420	363.00	134.00	0.00	110.00	0.00	387.00	C
219	105438	451.50	171.50	0.00	110.00	0.00	513.00	C
219	105458	344.00	126.00	0.00	110.00	0.00	360.00	C
219	105476	83.00	132.00	0.00	120.00	0.00	95.00	C
219	105509	105.50	114.00	0.00	110.00	0.00	109.50	C
219	105533	207.00	134.50	0.00	125.00	0.00	216.50	C
219	105544	667.00	160.00	0.00	125.00	0.00	702.00	C
219	105566	750.00	190.00	0.00	125.00	65.00	750.00	C
219	105604	319.50	0.00	0.00	110.00	0.00	209.50	C
219	105615	184.00	88.50	0.00	110.00	0.00	162.50	C
219	105644	750.00	175.00	0.00	125.00	50.00	750.00	C
219	105660	369.00	0.00	0.00	125.00	0.00	244.00	C
219	105685	60.50	186.00	0.00	110.00	0.00	136.50	C
219	105707	328.00	160.00	0.00	125.00	0.00	363.00	C
219	105747	104.00	54.00	0.00	110.00	0.00	48.00	C
219	105776	418.00	178.00	0.00	110.00	0.00	486.00	C
219	105814	112.50	122.50	0.00	125.00	0.00	110.00	C
219	105834	192.50	154.00	0.00	120.00	0.00	226.50	C
219	105859	750.00	187.50	0.00	125.00	62.50	750.00	C
219	105886	71.50	0.00	0.00	0.00	0.00	71.50	N
219	105923	114.00	0.00	0.00	110.00	0.00	4.00	C
219	105939	116.50	160.00	0.00	125.00	0.00	151.50	C
219	105949	660.00	138.00	0.00	110.00	28.00	660.00	C
219	105989	437.00	146.00	0.00	125.00	0.00	458.00	C
219	106028	463.50	165.00	0.00	110.00	0.00	518.50	C
219	106046	750.00	190.00	0.00	125.00	65.00	750.00	C
219	106083	659.00	144.00	0.00	125.00	0.00	678.00	C
219	106105	355.50	154.00	0.00	110.00	0.00	399.50	C
219	106123	673.50	135.50	0.00	125.00	0.00	684.00	C
219	106145	72.00	130.00	0.00	125.00	0.00	77.00	C
219	106166	750.00	162.00	0.00	125.00	37.00	750.00	C
219	106192	288.00	97.50	0.00	110.00	0.00	275.50	C
219	106223	236.50	165.00	0.00	110.00	0.00	291.50	C
219	106244	750.00	186.00	0.00	125.00	61.00	750.00	C
219	106262	303.50	146.00	0.00	110.00	0.00	339.50	C
219	106283	387.50	168.00	0.00	120.00	0.00	435.50	C
219	106289	475.50	167.00	0.00	125.00	0.00	517.50	C
219	106294	564.00	144.00	0.00	125.00	0.00	583.00	C
219	106298	660.00	192.00	0.00	110.00	82.00	660.00	C
219	106313	470.50	124.00	0.00	120.00	0.00	474.50	C
219	106323	729.50	144.50	0.00	125.00	0.00	749.00	C
219	106362	750.00	0.00	0.00	125.00	0.00	625.00	C
219	106378	310.50	0.00	0.00	110.00	0.00	200.50	C
219	106411	225.50	132.00	0.00	125.00	0.00	232.50	C
219	106428	727.00	172.00	40.00	125.00	64.00	750.00	C
219	106431	328.00	0.00	0.00	110.00	0.00	218.00	C
219	106456	750.00	190.00	0.00	125.00	65.00	750.00	C
219	106488	480.00	174.50	0.00	120.00	54.50	480.00	C
219	106507	418.00	140.00	0.00	125.00	0.00	433.00	C
219	106516	283.50	44.00	0.00	125.00	0.00	202.50	C
219	106538	566.00	85.00	0.00	110.00	0.00	541.00	C
219	106552	538.00	172.00	0.00	125.00	0.00	585.00	C
219	106578	428.00	164.00	0.00	125.00	0.00	467.00	C
219	106587	82.00	93.50	0.00	110.00	0.00	65.50	C
219	106591	247.00	0.00	0.00	0.00	0.00	247.00	N
219	106608	750.00	164.50	0.00	125.00	39.50	750.00	C
219	106629	105.50	148.00	0.00	125.00	0.00	128.50	C
219	106659	177.50	192.00	0.00	110.00	0.00	259.50	C
219	106667	116.50	162.00	0.00	125.00	0.00	153.50	C
219	106672	283.50	148.00	0.00	125.00	0.00	306.50	C
219	106683	536.50	155.00	0.00	125.00	0.00	566.50	C
219	106715	183.50	102.00	0.00	125.00	0.00	160.50	C
219	106726	591.50	146.00	0.00	110.00	0.00	627.50	C
219	106738	184.50	150.00	0.00	110.00	0.00	224.50	C
219	106750	437.50	138.00	0.00	120.00	0.00	455.50	C
219	106775	151.50	170.00	0.00	125.00	0.00	196.50	C
219	106806	660.00	0.00	0.00	110.00	0.00	550.00	C
219	106834	660.00	150.00	0.00	110.00	40.00	660.00	C
219	106875	443.00	140.50	0.00	110.00	0.00	473.50	C
219	106886	273.00	142.00	0.00	125.00	0.00	290.00	C
219	106919	750.00	176.00	0.00	125.00	51.00	750.00	C
219	106953	750.00	171.00	0.00	125.00	46.00	750.00	C
219	106962	383.00	133.00	0.00	110.00	0.00	406.00	C
219	106990	82.00	0.00	0.00	0.00	0.00	82.00	N
219	107009	283.00	175.50	0.00	120.00	0.00	338.50	C
219	107037	435.50	168.50	0.00	125.00	0.00	479.00	C
219	107041	385.50	154.00	0.00	125.00	0.00	414.50	C
219	107050	41.00	76.00	0.00	110.00	0.00	7.00	C
219	107076	215.50	170.50	0.00	110.00	0.00	276.00	C
219	107086	750.00	222.50	0.00	125.00	97.50	750.00	C
219	107107	317.00	131.00	0.00	125.00	0.00	323.00	C
219	107135	48.50	52.50	0.00	0.00	0.00	101.00	N
219	107138	286.50	128.00	0.00	120.00	0.00	294.50	C
219	107153	53.00	86.00	0.00	110.00	0.00	29.00	C
219	107170	660.00	156.00	0.00	110.00	46.00	660.00	C
219	107174	585.50	139.50	0.00	125.00	0.00	600.00	C
219	107206	324.50	160.00	0.00	125.00	0.00	359.50	C
219	107228	384.50	128.00	0.00	110.00	0.00	402.50	C
219	107267	99.50	0.00	0.00	0.00	0.00	99.50	N
219	107295	1.50	140.00	0.00	125.00	0.00	16.50	C
219	107314	360.00	138.00	0.00	125.00	0.00	373.00	C
219	107325	6.50	152.00	0.00	125.00	0.00	33.50	C
219	107363	660.00	156.00	0.00	110.00	46.00	660.00	C
219	107391	750.00	182.00	0.00	125.00	57.00	750.00	C
219	107419	307.50	135.00	0.00	125.00	0.00	317.50	C
219	107444	750.00	174.00	0.00	125.00	49.00	750.00	C
219	107463	750.00	168.50	0.00	125.00	43.50	750.00	C
219	107499	402.00	146.00	0.00	110.00	0.00	438.00	C
219	107536	11.00	158.00	0.00	125.00	0.00	44.00	C
219	107554	357.00	179.00	0.00	125.00	0.00	411.00	C
219	107589	164.00	0.00	0.00	0.00	0.00	164.00	N
219	107623	750.00	189.00	0.00	125.00	64.00	750.00	C
219	107661	440.00	196.00	0.00	110.00	0.00	526.00	C
219	107680	227.50	146.00	0.00	125.00	0.00	248.50	C
219	107709	660.00	0.00	0.00	110.00	0.00	550.00	C
219	107740	583.50	165.00	0.00	110.00	0.00	638.50	C
219	107757	293.00	138.00	0.00	125.00	0.00	306.00	C
219	107761	149.50	112.00	0.00	110.00	0.00	151.50	C
219	107799	282.00	150.00	0.00	125.00	0.00	307.00	C
219	107824	154.50	116.00	0.00	110.00	0.00	160.50	C
219	107838	263.00	166.00	0.00	125.00	0.00	304.00	C
219	107856	270.00	178.00	0.00	110.00	0.00	338.00	C
219	107869	262.50	138.00	0.00	125.00	0.00	275.50	C
219	107881	224.00	122.00	0.00	125.00	0.00	221.00	C
219	107893	129.50	164.00	0.00	110.00	0.00	183.50	C
219	107918	220.00	129.50	0.00	110.00	0.00	239.50	C
219	107938	237.00	151.50	0.00	125.00	0.00	263.50	C
219	107972	192.50	126.00	-4.00	120.00	0.00	194.50	C
219	107977	295.00	202.00	0.00	125.00	0.00	372.00	C
219	108007	150.00	204.00	0.00	110.00	0.00	244.00	C
219	108044	241.00	162.00	0.00	125.00	0.00	278.00	C
219	108071	70.00	166.00	0.00	0.00	0.00	236.00	N
219	108085	126.00	169.00	0.00	120.00	0.00	175.00	C
219	108093	188.50	200.00	0.00	125.00	0.00	263.50	C
219	108133	82.00	156.00	0.00	0.00	0.00	238.00	N
219	108164	0.00	94.00	0.00	0.00	0.00	94.00	N
219	108188	0.00	138.00	0.00	0.00	0.00	138.00	N
219	108206	0.00	103.50	0.00	0.00	0.00	103.50	N
220	100444	34.50	0.00	0.00	0.00	0.00	34.50	N
220	100466	546.50	152.00	0.00	125.00	0.00	573.50	C
220	100475	660.00	0.00	0.00	110.00	0.00	550.00	C
220	100478	660.00	0.00	0.00	110.00	0.00	550.00	C
220	100514	216.50	0.00	0.00	110.00	0.00	106.50	C
220	100546	207.50	160.00	0.00	125.00	0.00	242.50	C
220	100549	590.00	0.00	0.00	110.00	0.00	480.00	C
220	100572	535.50	150.00	0.00	125.00	0.00	560.50	C
220	100576	455.00	0.00	0.00	125.00	0.00	330.00	C
220	100604	506.00	112.00	0.00	110.00	0.00	508.00	C
220	100643	236.00	0.00	0.00	125.00	0.00	111.00	C
220	100668	68.00	98.50	0.00	125.00	0.00	41.50	C
220	100691	423.00	114.00	0.00	110.00	0.00	427.00	C
220	100698	298.00	152.00	40.00	125.00	0.00	365.00	C
220	100709	281.50	124.00	0.00	125.00	0.00	280.50	C
220	100748	717.50	158.00	0.00	125.00	0.50	750.00	C
220	100763	633.00	179.00	0.00	125.00	0.00	687.00	C
220	100786	133.50	0.00	0.00	125.00	0.00	8.50	C
220	100805	109.00	186.00	0.00	125.00	0.00	170.00	C
220	100844	208.00	166.00	0.00	125.00	0.00	249.00	C
220	100862	201.00	152.00	0.00	125.00	0.00	228.00	C
220	100897	321.00	0.00	0.00	110.00	0.00	211.00	C
220	100934	564.00	0.00	0.00	125.00	0.00	439.00	C
220	100953	124.50	0.00	0.00	110.00	0.00	14.50	C
220	100992	242.00	146.00	0.00	125.00	0.00	263.00	C
220	101015	226.50	112.00	0.00	110.00	0.00	228.50	C
220	101032	491.00	141.50	0.00	125.00	0.00	507.50	C
220	101073	394.50	130.00	0.00	125.00	0.00	399.50	C
220	101100	660.00	176.00	0.00	110.00	66.00	660.00	C
220	101131	282.00	315.00	0.00	110.00	0.00	487.00	C
220	101151	313.00	160.50	0.00	125.00	0.00	348.50	C
220	101173	645.50	140.00	0.00	125.00	0.00	660.50	C
220	101182	356.00	57.00	0.00	120.00	0.00	293.00	C
220	101218	487.50	139.50	0.00	125.00	0.00	502.00	C
220	101259	381.50	150.00	0.00	125.00	0.00	406.50	C
220	101285	660.00	130.00	0.00	110.00	20.00	660.00	C
220	101314	307.50	148.00	0.00	125.00	0.00	330.50	C
220	101346	750.00	194.50	0.00	125.00	69.50	750.00	C
220	101374	359.00	137.50	0.00	125.00	0.00	371.50	C
220	101387	125.50	124.00	0.00	125.00	0.00	124.50	C
220	101391	42.50	76.00	0.00	0.00	0.00	118.50	N
220	101423	494.50	126.00	0.00	110.00	0.00	510.50	C
220	101432	465.00	172.00	0.00	110.00	0.00	527.00	C
220	101446	640.50	167.50	60.00	125.00	0.00	743.00	C
220	101486	621.00	158.00	0.00	125.00	0.00	654.00	C
220	101490	750.00	170.00	0.00	125.00	45.00	750.00	C
220	101510	660.00	0.00	0.00	110.00	0.00	550.00	C
220	101528	285.50	144.00	0.00	125.00	0.00	304.50	C
220	101548	625.50	0.00	10.00	110.00	0.00	525.50	C
220	101557	400.00	148.00	0.00	120.00	0.00	428.00	C
220	101579	340.00	158.50	0.00	125.00	0.00	373.50	C
220	101603	382.00	149.00	0.00	110.00	0.00	421.00	C
220	101618	750.00	168.50	0.00	125.00	43.50	750.00	C
220	101653	655.00	184.00	0.00	125.00	0.00	714.00	C
220	101659	302.50	122.00	0.00	110.00	0.00	314.50	C
220	101663	101.50	92.00	0.00	110.00	0.00	83.50	C
220	101670	750.00	182.00	0.00	125.00	57.00	750.00	C
220	101685	67.50	140.00	0.00	125.00	0.00	82.50	C
220	101712	660.00	178.00	0.00	110.00	68.00	660.00	C
220	101749	443.00	142.00	0.00	125.00	0.00	460.00	C
220	101780	750.00	188.00	0.00	125.00	63.00	750.00	C
220	101784	64.00	0.00	0.00	0.00	0.00	64.00	N
220	101796	331.50	158.50	0.00	125.00	0.00	365.00	C
220	101830	205.50	105.50	0.00	125.00	0.00	186.00	C
220	101838	619.50	0.00	0.00	110.00	0.00	509.50	C
220	101871	32.50	76.00	0.00	0.00	0.00	108.50	N
220	101883	27.00	0.00	0.00	0.00	0.00	27.00	N
220	101886	207.00	0.00	0.00	110.00	0.00	97.00	C
220	101897	519.00	156.00	0.00	125.00	0.00	550.00	C
220	101938	659.50	146.00	0.00	125.00	0.00	680.50	C
220	101971	340.00	137.00	0.00	125.00	0.00	352.00	C
220	102001	11.50	0.00	0.00	0.00	0.00	11.50	N
220	102026	389.00	165.50	0.00	110.00	0.00	444.50	C
220	102054	459.00	144.50	0.00	125.00	0.00	478.50	C
220	102082	204.50	98.00	0.00	125.00	0.00	177.50	C
220	102098	320.50	0.00	0.00	120.00	0.00	200.50	C
220	102133	448.00	166.00	0.00	110.00	0.00	504.00	C
220	102160	750.00	158.00	0.00	125.00	33.00	750.00	C
220	102192	750.00	194.50	0.00	125.00	69.50	750.00	C
220	102203	236.00	80.00	0.00	110.00	0.00	206.00	C
220	102216	481.00	144.00	-8.00	125.00	0.00	492.00	C
220	102234	712.00	287.00	0.00	125.00	124.00	750.00	C
220	102261	527.00	0.00	0.00	125.00	0.00	402.00	C
220	102291	222.00	0.00	0.00	110.00	0.00	112.00	C
220	102312	98.50	168.00	0.00	125.00	0.00	141.50	C
220	102325	508.00	154.50	0.00	125.00	0.00	537.50	C
220	102362	533.50	156.00	0.00	125.00	0.00	564.50	C
220	102382	663.00	184.00	0.00	125.00	0.00	722.00	C
220	102402	257.00	146.00	0.00	125.00	0.00	278.00	C
220	102434	601.50	0.00	0.00	125.00	0.00	476.50	C
220	102441	95.00	120.00	0.00	110.00	0.00	105.00	C
220	102469	182.50	104.00	0.00	125.00	0.00	161.50	C
220	102500	291.50	150.00	0.00	125.00	0.00	316.50	C
220	102516	616.00	152.00	0.00	110.00	0.00	658.00	C
220	102536	279.00	138.00	0.00	125.00	0.00	292.00	C
220	102541	242.00	168.00	0.00	125.00	0.00	285.00	C
220	102577	406.50	142.00	-142.00	125.00	0.00	281.50	C
220	102612	37.50	0.00	0.00	0.00	0.00	37.50	N
220	102642	203.50	184.00	0.00	125.00	0.00	262.50	C
220	102682	342.50	148.00	0.00	125.00	0.00	365.50	C
220	102706	24.50	0.00	0.00	0.00	0.00	24.50	N
220	102711	259.50	128.00	0.00	125.00	0.00	262.50	C
220	102749	485.00	169.50	0.00	125.00	0.00	529.50	C
220	102770	550.00	330.00	0.00	110.00	110.00	660.00	C
220	102800	74.00	0.00	0.00	0.00	0.00	74.00	N
220	102803	750.00	182.00	0.00	125.00	57.00	750.00	C
220	102837	422.50	89.00	0.00	110.00	0.00	401.50	C
220	102876	376.00	139.50	0.00	125.00	0.00	390.50	C
220	102909	333.50	140.00	0.00	125.00	0.00	348.50	C
220	102950	311.50	0.00	0.00	110.00	0.00	201.50	C
220	102953	195.50	168.00	0.00	125.00	0.00	238.50	C
220	102964	439.00	0.00	0.00	110.00	0.00	329.00	C
220	102991	660.00	0.00	0.00	110.00	0.00	550.00	C
220	103017	233.50	154.00	0.00	125.00	0.00	262.50	C
220	103038	195.50	132.00	0.00	110.00	0.00	217.50	C
220	103047	750.00	190.00	0.00	125.00	65.00	750.00	C
220	103084	23.50	168.00	0.00	125.00	0.00	66.50	C
220	103115	346.00	142.00	0.00	125.00	0.00	363.00	C
220	103122	744.50	140.00	0.00	125.00	9.50	750.00	C
220	103139	185.50	176.00	0.00	125.00	0.00	236.50	C
220	103147	581.00	0.00	0.00	110.00	0.00	471.00	C
220	103172	542.50	144.00	0.00	125.00	0.00	561.50	C
220	103180	403.50	124.00	0.00	110.00	0.00	417.50	C
220	103194	543.50	164.00	0.00	125.00	0.00	582.50	C
220	103218	701.00	142.00	0.00	125.00	0.00	718.00	C
220	103235	59.00	140.00	0.00	125.00	0.00	74.00	C
220	103272	68.00	0.00	0.00	0.00	0.00	68.00	N
220	103298	126.00	180.00	0.00	125.00	0.00	181.00	C
220	103314	750.00	200.00	0.00	125.00	75.00	750.00	C
220	103353	750.00	190.50	0.00	125.00	65.50	750.00	C
220	103382	356.00	130.00	0.00	110.00	0.00	376.00	C
220	103396	610.00	158.00	0.00	125.00	0.00	643.00	C
220	103404	535.00	0.00	0.00	110.00	0.00	425.00	C
220	103417	320.00	149.00	0.00	125.00	0.00	344.00	C
220	103443	524.50	144.00	0.00	125.00	0.00	543.50	C
220	103454	444.00	150.00	0.00	120.00	0.00	474.00	C
220	103470	440.50	157.50	0.00	125.00	0.00	473.00	C
220	103478	445.00	142.00	0.00	125.00	0.00	462.00	C
220	103503	660.00	0.00	0.00	110.00	0.00	550.00	C
220	103530	750.00	175.50	0.00	125.00	50.50	750.00	C
220	103555	371.00	138.00	0.00	110.00	0.00	399.00	C
220	103582	750.00	180.00	0.00	125.00	55.00	750.00	C
220	103605	480.00	188.00	0.00	120.00	68.00	480.00	C
220	103620	436.00	0.00	0.00	110.00	0.00	326.00	C
220	103643	32.50	0.00	0.00	0.00	0.00	32.50	N
220	103670	70.50	46.00	0.00	0.00	0.00	116.50	N
220	103707	104.50	352.50	0.00	110.00	0.00	347.00	C
220	103748	607.00	164.00	0.00	125.00	0.00	646.00	C
220	103773	474.50	73.00	0.00	120.00	0.00	427.50	C
220	103780	69.00	124.00	0.00	110.00	0.00	83.00	C
220	103810	231.50	184.00	0.00	125.00	0.00	290.50	C
220	103815	181.50	0.00	0.00	110.00	0.00	71.50	C
220	103841	750.00	162.00	0.00	125.00	37.00	750.00	C
220	103871	36.00	170.00	0.00	125.00	0.00	81.00	C
220	103881	527.50	144.00	0.00	125.00	0.00	546.50	C
220	103920	476.50	0.00	0.00	110.00	0.00	366.50	C
220	103940	14.00	144.00	0.00	110.00	0.00	48.00	C
220	103973	492.50	0.00	0.00	110.00	0.00	382.50	C
220	103984	38.50	28.00	0.00	0.00	0.00	66.50	N
220	104019	105.50	152.00	0.00	125.00	0.00	132.50	C
220	104034	161.00	218.50	0.00	110.00	0.00	269.50	C
220	104054	582.00	146.00	0.00	125.00	0.00	603.00	C
220	104070	525.50	0.00	0.00	110.00	0.00	415.50	C
220	104086	511.00	144.00	0.00	125.00	0.00	530.00	C
220	104091	344.00	0.00	0.00	110.00	0.00	234.00	C
220	104130	750.00	191.00	0.00	125.00	66.00	750.00	C
220	104157	258.50	108.00	0.00	125.00	0.00	241.50	C
220	104195	203.50	38.00	0.00	125.00	0.00	116.50	C
220	104230	141.00	0.00	0.00	125.00	0.00	16.00	C
220	104252	750.00	172.00	0.00	125.00	47.00	750.00	C
220	104274	415.50	116.00	0.00	110.00	0.00	421.50	C
220	104289	93.50	122.50	0.00	125.00	0.00	91.00	C
220	104320	422.50	121.00	0.00	125.00	0.00	418.50	C
220	104336	478.00	159.00	0.00	110.00	0.00	527.00	C
220	104346	81.00	106.00	0.00	125.00	0.00	62.00	C
220	104383	660.00	146.00	0.00	110.00	36.00	660.00	C
220	104410	480.00	192.00	0.00	120.00	72.00	480.00	C
220	104438	577.00	152.00	0.00	125.00	0.00	604.00	C
220	104453	722.50	148.00	0.00	125.00	0.00	745.50	C
220	104474	456.00	88.00	0.00	125.00	0.00	419.00	C
220	104485	750.00	196.00	0.00	125.00	71.00	750.00	C
220	104499	167.50	122.50	0.00	125.00	0.00	165.00	C
220	104523	623.00	132.00	0.00	110.00	0.00	645.00	C
220	104558	393.50	178.00	0.00	125.00	0.00	446.50	C
220	104567	38.00	118.00	0.00	125.00	0.00	31.00	C
220	104584	139.00	0.00	0.00	125.00	0.00	14.00	C
220	104614	421.00	165.50	0.00	125.00	0.00	461.50	C
220	104643	660.00	178.00	0.00	110.00	68.00	660.00	C
220	104670	218.50	168.50	0.00	125.00	0.00	262.00	C
220	104683	750.00	162.00	0.00	125.00	37.00	750.00	C
220	104708	343.00	148.00	0.00	125.00	0.00	366.00	C
220	104714	536.00	160.00	0.00	125.00	0.00	571.00	C
220	104731	750.00	178.00	0.00	125.00	53.00	750.00	C
220	104749	221.50	0.00	0.00	0.00	0.00	221.50	N
220	104757	402.50	126.00	112.00	125.00	0.00	515.50	C
220	104789	92.50	150.50	0.00	125.00	0.00	118.00	C
220	104829	750.00	156.00	0.00	125.00	31.00	750.00	C
220	104832	82.00	148.00	0.00	125.00	0.00	105.00	C
220	104871	562.00	186.00	0.00	125.00	0.00	623.00	C
220	104882	332.50	160.00	0.00	110.00	0.00	382.50	C
220	104901	644.00	81.00	0.00	110.00	0.00	615.00	C
220	104920	98.50	0.00	0.00	0.00	0.00	98.50	N
220	104955	449.50	177.50	0.00	110.00	0.00	517.00	C
220	104975	217.50	160.00	0.00	125.00	0.00	252.50	C
220	104984	53.50	0.00	0.00	0.00	0.00	53.50	N
220	104995	365.00	49.00	0.00	110.00	0.00	304.00	C
220	105029	660.00	0.00	0.00	110.00	0.00	550.00	C
220	105045	193.50	114.00	0.00	125.00	0.00	182.50	C
220	105064	501.50	148.00	0.00	125.00	0.00	524.50	C
220	105088	71.00	178.00	0.00	120.00	0.00	129.00	C
220	105097	750.00	168.00	0.00	125.00	43.00	750.00	C
220	105125	618.50	162.00	0.00	125.00	0.00	655.50	C
220	105147	750.00	162.50	0.00	125.00	37.50	750.00	C
220	105166	173.00	0.00	0.00	125.00	0.00	48.00	C
220	105175	153.00	144.00	0.00	110.00	0.00	187.00	C
220	105188	62.50	0.00	0.00	0.00	0.00	62.50	N
220	105209	94.50	0.00	0.00	0.00	0.00	94.50	N
220	105243	134.00	279.00	0.00	110.00	0.00	303.00	C
220	105265	660.00	0.00	0.00	110.00	0.00	550.00	C
220	105280	187.50	79.50	0.00	125.00	0.00	142.00	C
220	105286	281.50	0.00	0.00	110.00	0.00	171.50	C
220	105304	188.00	163.00	0.00	125.00	0.00	226.00	C
220	105327	196.50	104.00	0.00	125.00	0.00	175.50	C
220	105352	537.00	159.50	0.00	125.00	0.00	571.50	C
220	105372	675.50	116.00	0.00	125.00	0.00	666.50	C
220	105393	480.00	0.00	0.00	120.00	0.00	360.00	C
220	105420	387.00	130.00	0.00	110.00	0.00	407.00	C
220	105438	513.00	0.00	0.00	110.00	0.00	403.00	C
220	105458	360.00	0.00	0.00	110.00	0.00	250.00	C
220	105476	95.00	0.00	0.00	0.00	0.00	95.00	N
220	105509	109.50	0.00	0.00	0.00	0.00	109.50	N
220	105533	216.50	158.00	0.00	125.00	0.00	249.50	C
220	105544	702.00	134.00	-134.00	125.00	0.00	577.00	C
220	105566	750.00	196.00	0.00	125.00	71.00	750.00	C
220	105604	209.50	276.00	0.00	110.00	0.00	375.50	C
220	105615	162.50	0.00	0.00	110.00	0.00	52.50	C
220	105644	750.00	187.50	0.00	125.00	62.50	750.00	C
220	105660	244.00	0.00	0.00	125.00	0.00	119.00	C
220	105685	136.50	0.00	0.00	110.00	0.00	26.50	C
220	105707	363.00	140.00	0.00	125.00	0.00	378.00	C
220	105747	48.00	0.00	0.00	0.00	0.00	48.00	N
220	105776	486.00	0.00	0.00	110.00	0.00	376.00	C
220	105814	110.00	124.00	0.00	125.00	0.00	109.00	C
220	105834	226.50	137.00	0.00	120.00	0.00	243.50	C
220	105859	750.00	170.00	0.00	125.00	45.00	750.00	C
220	105886	71.50	50.00	0.00	0.00	0.00	121.50	N
220	105923	4.00	0.00	0.00	0.00	0.00	4.00	N
220	105939	151.50	160.00	0.00	125.00	0.00	186.50	C
220	105949	660.00	0.00	0.00	110.00	0.00	550.00	C
220	105989	458.00	174.00	0.00	125.00	0.00	507.00	C
220	106028	518.50	0.00	0.00	110.00	0.00	408.50	C
220	106046	750.00	183.50	0.00	125.00	58.50	750.00	C
220	106083	678.00	138.00	0.00	125.00	0.00	691.00	C
220	106105	399.50	148.00	0.00	110.00	0.00	437.50	C
220	106123	684.00	166.00	0.00	125.00	0.00	725.00	C
220	106145	77.00	112.00	0.00	125.00	0.00	64.00	C
220	106166	750.00	168.00	0.00	125.00	43.00	750.00	C
220	106192	275.50	95.00	0.00	110.00	0.00	260.50	C
220	106223	291.50	0.00	0.00	110.00	0.00	181.50	C
220	106244	750.00	184.50	0.00	125.00	59.50	750.00	C
220	106262	339.50	0.00	0.00	110.00	0.00	229.50	C
220	106283	435.50	155.50	0.00	120.00	0.00	471.00	C
220	106289	517.50	174.00	0.00	125.00	0.00	566.50	C
220	106294	583.00	160.00	0.00	125.00	0.00	618.00	C
220	106298	660.00	188.00	0.00	110.00	78.00	660.00	C
220	106313	474.50	151.50	0.00	120.00	26.00	480.00	C
220	106323	749.00	122.00	0.00	125.00	0.00	746.00	C
220	106362	625.00	370.00	0.00	125.00	120.00	750.00	C
220	106378	200.50	320.50	0.00	110.00	0.00	411.00	C
220	106411	232.50	164.00	0.00	125.00	0.00	271.50	C
220	106428	750.00	161.00	0.00	125.00	36.00	750.00	C
220	106431	218.00	230.00	0.00	110.00	0.00	338.00	C
220	106456	750.00	196.00	0.00	125.00	71.00	750.00	C
220	106488	480.00	192.00	0.00	120.00	72.00	480.00	C
220	106507	433.00	184.00	0.00	125.00	0.00	492.00	C
220	106516	202.50	90.00	0.00	125.00	0.00	167.50	C
220	106538	541.00	107.50	0.00	110.00	0.00	538.50	C
220	106552	585.00	142.00	0.00	125.00	0.00	602.00	C
220	106578	467.00	142.50	0.00	125.00	0.00	484.50	C
220	106587	65.50	0.00	0.00	0.00	0.00	65.50	N
220	106591	247.00	0.00	0.00	0.00	0.00	247.00	N
220	106608	750.00	156.00	0.00	125.00	31.00	750.00	C
220	106629	128.50	138.00	0.00	125.00	0.00	141.50	C
220	106659	259.50	0.00	0.00	110.00	0.00	149.50	C
220	106667	153.50	178.00	0.00	125.00	0.00	206.50	C
220	106672	306.50	0.00	0.00	125.00	0.00	181.50	C
220	106683	566.50	162.00	0.00	125.00	0.00	603.50	C
220	106715	160.50	0.00	0.00	125.00	0.00	35.50	C
220	106726	627.50	0.00	24.00	110.00	0.00	541.50	C
220	106738	224.50	186.00	0.00	110.00	0.00	300.50	C
220	106750	455.50	146.00	0.00	120.00	1.50	480.00	C
220	106775	196.50	154.00	0.00	125.00	0.00	225.50	C
220	106806	550.00	396.00	0.00	110.00	176.00	660.00	C
220	106834	660.00	171.00	0.00	110.00	61.00	660.00	C
220	106875	473.50	160.00	0.00	110.00	0.00	523.50	C
220	106886	290.00	136.50	0.00	125.00	0.00	301.50	C
220	106919	750.00	188.00	0.00	125.00	63.00	750.00	C
220	106953	750.00	184.00	0.00	125.00	59.00	750.00	C
220	106962	406.00	0.00	0.00	110.00	0.00	296.00	C
220	106990	82.00	0.00	0.00	0.00	0.00	82.00	N
220	107009	338.50	151.50	0.00	120.00	0.00	370.00	C
220	107037	479.00	154.00	0.00	125.00	0.00	508.00	C
220	107041	414.50	128.00	0.00	125.00	0.00	417.50	C
220	107050	7.00	0.00	0.00	0.00	0.00	7.00	N
220	107076	276.00	0.00	0.00	110.00	0.00	166.00	C
220	107086	750.00	209.00	0.00	125.00	84.00	750.00	C
220	107107	323.00	146.00	0.00	125.00	0.00	344.00	C
220	107135	101.00	92.50	0.00	110.00	0.00	83.50	C
220	107138	294.50	138.50	0.00	120.00	0.00	313.00	C
220	107153	29.00	0.00	0.00	0.00	0.00	29.00	N
220	107170	660.00	152.00	0.00	110.00	42.00	660.00	C
220	107174	600.00	146.00	0.00	125.00	0.00	621.00	C
220	107206	359.50	0.00	0.00	125.00	0.00	234.50	C
220	107228	402.50	152.00	0.00	110.00	0.00	444.50	C
220	107267	99.50	32.00	0.00	120.00	0.00	11.50	C
220	107295	16.50	162.50	0.00	125.00	0.00	54.00	C
220	107314	373.00	152.00	0.00	125.00	0.00	400.00	C
220	107325	33.50	0.00	0.00	0.00	0.00	33.50	N
220	107363	660.00	142.00	0.00	110.00	32.00	660.00	C
220	107391	750.00	188.00	0.00	125.00	63.00	750.00	C
220	107419	317.50	156.00	0.00	125.00	0.00	348.50	C
220	107444	750.00	176.00	0.00	125.00	51.00	750.00	C
220	107463	750.00	186.00	0.00	125.00	61.00	750.00	C
220	107499	438.00	0.00	0.00	110.00	0.00	328.00	C
220	107536	44.00	84.00	0.00	125.00	0.00	3.00	C
220	107554	411.00	139.00	0.00	125.00	0.00	425.00	C
220	107589	164.00	128.00	0.00	110.00	0.00	182.00	C
220	107623	750.00	164.00	0.00	125.00	39.00	750.00	C
220	107661	526.00	164.00	0.00	110.00	0.00	580.00	C
220	107680	248.50	160.00	0.00	125.00	0.00	283.50	C
220	107709	550.00	381.50	0.00	110.00	161.50	660.00	C
220	107740	638.50	141.00	0.00	110.00	9.50	660.00	C
220	107757	306.00	99.00	0.00	125.00	0.00	280.00	C
220	107761	151.50	0.00	0.00	110.00	0.00	41.50	C
220	107799	307.00	138.50	0.00	125.00	0.00	320.50	C
220	107824	160.50	0.00	0.00	110.00	0.00	50.50	C
220	107838	304.00	0.00	0.00	125.00	0.00	179.00	C
220	107856	338.00	35.00	0.00	110.00	0.00	263.00	C
220	107869	275.50	140.00	0.00	125.00	0.00	290.50	C
220	107881	221.00	162.00	0.00	125.00	0.00	258.00	C
220	107893	183.50	112.00	0.00	110.00	0.00	185.50	C
220	107918	239.50	71.50	0.00	110.00	0.00	201.00	C
220	107938	263.50	146.00	0.00	125.00	0.00	284.50	C
220	107972	194.50	218.50	0.00	120.00	0.00	293.00	C
220	107977	372.00	178.00	0.00	125.00	0.00	425.00	C
220	108007	244.00	150.00	0.00	110.00	0.00	284.00	C
220	108044	278.00	176.50	0.00	125.00	0.00	329.50	C
220	108071	236.00	145.00	0.00	125.00	0.00	256.00	C
220	108085	175.00	170.00	0.00	120.00	0.00	225.00	C
220	108093	263.50	192.50	0.00	125.00	0.00	331.00	C
220	108133	238.00	142.00	0.00	110.00	0.00	270.00	C
220	108164	94.00	0.00	0.00	0.00	0.00	94.00	N
220	108188	138.00	64.00	0.00	0.00	0.00	202.00	N
220	108206	103.50	139.50	0.00	0.00	0.00	243.00	N
220	108209	0.00	78.00	0.00	0.00	0.00	78.00	N
220	108244	0.00	82.00	0.00	0.00	0.00	82.00	N
220	108254	0.00	101.00	0.00	0.00	0.00	101.00	N
220	108287	0.00	80.00	0.00	0.00	0.00	80.00	N
220	108331	0.00	94.00	0.00	0.00	0.00	94.00	N
221	100444	34.50	0.00	0.00	0.00	0.00	34.50	N
221	100466	573.50	151.00	0.00	125.00	0.00	599.50	C
221	100475	550.00	354.50	0.00	110.00	134.50	660.00	C
221	100478	550.00	352.00	0.00	110.00	132.00	660.00	C
221	100514	106.50	282.00	0.00	110.00	0.00	278.50	C
221	100546	242.50	120.00	0.00	125.00	0.00	237.50	C
221	100549	480.00	298.00	0.00	110.00	8.00	660.00	C
221	100572	560.50	160.00	0.00	125.00	0.00	595.50	C
221	100576	330.00	331.00	0.00	125.00	0.00	536.00	C
221	100604	508.00	0.00	0.00	110.00	0.00	398.00	C
221	100643	111.00	150.00	0.00	125.00	0.00	136.00	C
221	100668	41.50	0.00	10.00	0.00	0.00	51.50	N
221	100691	427.00	116.00	0.00	110.00	0.00	433.00	C
221	100698	365.00	118.00	0.00	125.00	0.00	358.00	C
221	100709	280.50	126.00	0.00	125.00	0.00	281.50	C
221	100748	750.00	154.00	0.00	125.00	29.00	750.00	C
221	100763	687.00	150.00	0.00	125.00	0.00	712.00	C
221	100786	8.50	120.00	0.00	125.00	0.00	3.50	C
221	100805	170.00	142.00	0.00	125.00	0.00	187.00	C
221	100844	249.00	173.00	0.00	125.00	0.00	297.00	C
221	100862	228.00	166.00	0.00	125.00	0.00	269.00	C
221	100897	211.00	293.00	0.00	110.00	0.00	394.00	C
221	100934	439.00	139.50	0.00	125.00	0.00	453.50	C
221	100953	14.50	264.50	0.00	110.00	0.00	169.00	C
221	100992	263.00	0.00	0.00	125.00	0.00	138.00	C
221	101015	228.50	0.00	0.00	110.00	0.00	118.50	C
221	101032	507.50	143.50	0.00	125.00	0.00	526.00	C
221	101073	399.50	156.00	0.00	125.00	0.00	430.50	C
221	101100	660.00	132.00	0.00	110.00	22.00	660.00	C
221	101131	487.00	144.00	0.00	110.00	0.00	521.00	C
221	101151	348.50	134.00	0.00	125.00	0.00	357.50	C
221	101173	660.50	146.00	0.00	125.00	0.00	681.50	C
221	101182	293.00	261.00	0.00	120.00	0.00	434.00	C
221	101218	502.00	126.00	0.00	125.00	0.00	503.00	C
221	101259	406.50	125.00	0.00	125.00	0.00	406.50	C
221	101285	660.00	170.00	0.00	110.00	60.00	660.00	C
221	101314	330.50	144.00	0.00	125.00	0.00	349.50	C
221	101346	750.00	182.00	0.00	125.00	57.00	750.00	C
221	101374	371.50	152.00	0.00	125.00	0.00	398.50	C
221	101387	124.50	190.00	0.00	125.00	0.00	189.50	C
221	101391	118.50	108.50	0.00	0.00	0.00	227.00	N
221	101423	510.50	161.50	0.00	110.00	0.00	562.00	C
221	101432	527.00	148.00	0.00	110.00	0.00	565.00	C
221	101446	743.00	158.00	0.00	125.00	26.00	750.00	C
221	101486	654.00	143.50	0.00	125.00	0.00	672.50	C
221	101490	750.00	0.00	0.00	125.00	0.00	625.00	C
221	101510	550.00	365.50	0.00	110.00	145.50	660.00	C
221	101528	304.50	130.00	0.00	125.00	0.00	309.50	C
221	101548	525.50	304.00	0.00	110.00	59.50	660.00	C
221	101557	428.00	140.00	0.00	120.00	0.00	448.00	C
221	101579	373.50	109.00	0.00	125.00	0.00	357.50	C
221	101603	421.00	158.50	0.00	110.00	0.00	469.50	C
221	101618	750.00	176.00	0.00	125.00	51.00	750.00	C
221	101653	714.00	0.00	0.00	125.00	0.00	589.00	C
221	101659	314.50	138.00	0.00	110.00	0.00	342.50	C
221	101663	83.50	126.00	0.00	110.00	0.00	99.50	C
221	101670	750.00	189.50	0.00	125.00	64.50	750.00	C
221	101685	82.50	0.00	0.00	0.00	0.00	82.50	N
221	101712	660.00	193.50	0.00	110.00	83.50	660.00	C
221	101749	460.00	178.00	0.00	125.00	0.00	513.00	C
221	101780	750.00	174.00	0.00	125.00	49.00	750.00	C
221	101784	64.00	99.50	0.00	120.00	0.00	43.50	C
221	101796	365.00	0.00	0.00	125.00	0.00	240.00	C
221	101830	186.00	89.00	0.00	125.00	0.00	150.00	C
221	101838	509.50	278.00	0.00	110.00	17.50	660.00	C
221	101871	108.50	161.00	0.00	110.00	0.00	159.50	C
221	101883	27.00	49.00	0.00	0.00	0.00	76.00	N
221	101886	97.00	208.00	0.00	110.00	0.00	195.00	C
221	101897	550.00	147.50	0.00	125.00	0.00	572.50	C
221	101938	680.50	158.50	0.00	125.00	0.00	714.00	C
221	101971	352.00	146.00	0.00	125.00	0.00	373.00	C
221	102001	11.50	127.00	0.00	125.00	0.00	13.50	C
221	102026	444.50	141.00	0.00	110.00	0.00	475.50	C
221	102054	478.50	182.00	0.00	125.00	0.00	535.50	C
221	102082	177.50	164.00	0.00	125.00	0.00	216.50	C
221	102098	200.50	301.50	0.00	120.00	0.00	382.00	C
221	102133	504.00	150.00	0.00	110.00	0.00	544.00	C
221	102160	750.00	122.00	0.00	125.00	0.00	747.00	C
221	102192	750.00	170.00	0.00	125.00	45.00	750.00	C
221	102203	206.00	222.00	0.00	110.00	0.00	318.00	C
221	102216	492.00	143.00	0.00	125.00	0.00	510.00	C
221	102234	750.00	170.00	96.00	125.00	141.00	750.00	C
221	102261	402.00	0.00	0.00	125.00	0.00	277.00	C
221	102291	112.00	132.00	0.00	110.00	0.00	134.00	C
221	102312	141.50	144.00	0.00	125.00	0.00	160.50	C
221	102325	537.50	136.00	0.00	125.00	0.00	548.50	C
221	102362	564.50	170.00	0.00	125.00	0.00	609.50	C
221	102382	722.00	161.50	0.00	125.00	8.50	750.00	C
221	102402	278.00	138.00	0.00	125.00	0.00	291.00	C
221	102434	476.50	0.00	0.00	125.00	0.00	351.50	C
221	102441	105.00	122.00	0.00	110.00	0.00	117.00	C
221	102469	161.50	116.00	0.00	125.00	0.00	152.50	C
221	102500	316.50	150.00	0.00	125.00	0.00	341.50	C
221	102516	658.00	138.00	0.00	110.00	26.00	660.00	C
221	102536	292.00	139.00	0.00	125.00	0.00	306.00	C
221	102541	285.00	144.00	0.00	125.00	0.00	304.00	C
221	102577	281.50	162.00	-162.00	125.00	0.00	156.50	C
221	102612	37.50	0.00	0.00	0.00	0.00	37.50	N
221	102642	262.50	114.50	0.00	125.00	0.00	252.00	C
221	102682	365.50	104.00	0.00	125.00	0.00	344.50	C
221	102706	24.50	128.00	0.00	110.00	0.00	42.50	C
221	102711	262.50	106.00	0.00	125.00	0.00	243.50	C
221	102749	529.50	132.00	0.00	125.00	0.00	536.50	C
221	102770	660.00	137.00	0.00	110.00	27.00	660.00	C
221	102800	74.00	38.00	0.00	0.00	0.00	112.00	N
221	102803	750.00	0.00	0.00	125.00	0.00	625.00	C
221	102837	401.50	152.00	0.00	110.00	0.00	443.50	C
221	102876	390.50	149.00	0.00	125.00	0.00	414.50	C
221	102909	348.50	148.00	0.00	125.00	0.00	371.50	C
221	102950	201.50	306.00	0.00	110.00	0.00	397.50	C
221	102953	238.50	59.50	0.00	125.00	0.00	173.00	C
221	102964	329.00	284.00	0.00	110.00	0.00	503.00	C
221	102991	550.00	378.00	0.00	110.00	158.00	660.00	C
221	103017	262.50	0.00	0.00	125.00	0.00	137.50	C
221	103038	217.50	108.00	0.00	110.00	0.00	215.50	C
221	103047	750.00	174.00	0.00	125.00	49.00	750.00	C
221	103084	66.50	119.00	0.00	125.00	0.00	60.50	C
221	103115	363.00	164.00	0.00	125.00	0.00	402.00	C
221	103122	750.00	150.00	0.00	125.00	25.00	750.00	C
221	103139	236.50	0.00	0.00	125.00	0.00	111.50	C
221	103147	471.00	281.50	0.00	110.00	0.00	642.50	C
221	103172	561.50	0.00	0.00	125.00	0.00	436.50	C
221	103180	417.50	150.00	0.00	110.00	0.00	457.50	C
221	103194	582.50	128.00	0.00	125.00	0.00	585.50	C
221	103218	718.00	152.00	0.00	125.00	0.00	745.00	C
221	103235	74.00	110.00	0.00	125.00	0.00	59.00	C
221	103272	68.00	0.00	0.00	0.00	0.00	68.00	N
221	103298	181.00	134.00	0.00	125.00	0.00	190.00	C
221	103314	750.00	194.00	0.00	125.00	69.00	750.00	C
221	103353	750.00	144.00	0.00	125.00	19.00	750.00	C
221	103382	376.00	170.00	0.00	110.00	0.00	436.00	C
221	103396	643.00	118.00	0.00	125.00	0.00	636.00	C
221	103404	425.00	288.50	0.00	110.00	0.00	603.50	C
221	103417	344.00	160.00	0.00	125.00	0.00	379.00	C
221	103443	543.50	150.00	0.00	125.00	0.00	568.50	C
221	103454	474.00	161.50	0.00	120.00	35.50	480.00	C
221	103470	473.00	120.00	0.00	125.00	0.00	468.00	C
221	103478	462.00	138.00	0.00	125.00	0.00	475.00	C
221	103503	550.00	298.00	0.00	110.00	78.00	660.00	C
221	103530	750.00	185.00	0.00	125.00	60.00	750.00	C
221	103555	399.00	150.00	0.00	110.00	0.00	439.00	C
221	103582	750.00	198.00	0.00	125.00	73.00	750.00	C
221	103605	480.00	166.00	12.00	120.00	58.00	480.00	C
221	103620	326.00	0.00	0.00	110.00	0.00	216.00	C
221	103643	32.50	286.00	0.00	125.00	0.00	193.50	C
221	103670	116.50	110.00	0.00	125.00	0.00	101.50	C
221	103707	347.00	134.00	0.00	110.00	0.00	371.00	C
221	103748	646.00	138.00	0.00	125.00	0.00	659.00	C
221	103773	427.50	243.00	0.00	120.00	70.50	480.00	C
221	103780	83.00	0.00	0.00	0.00	0.00	83.00	N
221	103810	290.50	126.00	0.00	125.00	0.00	291.50	C
221	103815	71.50	300.50	0.00	110.00	0.00	262.00	C
221	103841	750.00	144.00	0.00	125.00	19.00	750.00	C
221	103871	81.00	0.00	0.00	0.00	0.00	81.00	N
221	103881	546.50	122.00	0.00	125.00	0.00	543.50	C
221	103920	366.50	340.00	0.00	110.00	0.00	596.50	C
221	103940	48.00	72.00	0.00	110.00	0.00	10.00	C
221	103973	382.50	330.50	-8.00	110.00	0.00	595.00	C
221	103984	66.50	50.00	0.00	0.00	0.00	116.50	N
221	104019	132.50	159.50	0.00	125.00	0.00	167.00	C
221	104034	269.50	132.00	0.00	110.00	0.00	291.50	C
221	104054	603.00	142.00	0.00	125.00	0.00	620.00	C
221	104070	415.50	322.00	0.00	110.00	0.00	627.50	C
221	104086	530.00	152.00	0.00	125.00	0.00	557.00	C
221	104091	234.00	298.00	0.00	110.00	0.00	422.00	C
221	104130	750.00	178.50	0.00	125.00	53.50	750.00	C
221	104157	241.50	156.00	0.00	125.00	0.00	272.50	C
221	104195	116.50	0.00	0.00	0.00	0.00	116.50	N
221	104230	16.00	134.00	0.00	125.00	0.00	25.00	C
221	104252	750.00	166.00	0.00	125.00	41.00	750.00	C
221	104274	421.50	174.00	0.00	110.00	0.00	485.50	C
221	104289	91.00	116.00	0.00	125.00	0.00	82.00	C
221	104320	418.50	144.00	0.00	125.00	0.00	437.50	C
221	104336	527.00	131.50	0.00	110.00	0.00	548.50	C
221	104346	62.00	98.00	0.00	125.00	0.00	35.00	C
221	104383	660.00	139.50	0.00	110.00	29.50	660.00	C
221	104410	480.00	215.00	0.00	120.00	95.00	480.00	C
221	104438	604.00	156.00	0.00	125.00	0.00	635.00	C
221	104453	745.50	159.00	0.00	125.00	29.50	750.00	C
221	104474	419.00	0.00	0.00	125.00	0.00	294.00	C
221	104485	750.00	180.00	0.00	125.00	55.00	750.00	C
221	104499	165.00	0.00	0.00	125.00	0.00	40.00	C
221	104523	645.00	144.00	0.00	110.00	19.00	660.00	C
221	104558	446.50	165.00	0.00	125.00	0.00	486.50	C
221	104567	31.00	111.50	0.00	125.00	0.00	17.50	C
221	104584	14.00	120.00	0.00	125.00	0.00	9.00	C
221	104614	461.50	146.00	0.00	125.00	0.00	482.50	C
221	104643	660.00	206.00	0.00	110.00	96.00	660.00	C
221	104670	262.00	116.00	-116.00	125.00	0.00	137.00	C
221	104683	750.00	143.50	0.00	125.00	18.50	750.00	C
221	104708	366.00	150.00	0.00	125.00	0.00	391.00	C
221	104714	571.00	144.00	0.00	125.00	0.00	590.00	C
221	104731	750.00	183.00	0.00	125.00	58.00	750.00	C
221	104749	221.50	38.00	0.00	110.00	0.00	149.50	C
221	104757	515.50	0.00	0.00	125.00	0.00	390.50	C
221	104789	118.00	130.00	0.00	125.00	0.00	123.00	C
221	104829	750.00	0.00	0.00	125.00	0.00	625.00	C
221	104832	105.00	126.00	0.00	125.00	0.00	106.00	C
221	104871	623.00	164.00	0.00	125.00	0.00	662.00	C
221	104882	382.50	130.50	0.00	110.00	0.00	403.00	C
221	104901	615.00	83.00	0.00	110.00	0.00	588.00	C
221	104920	98.50	108.00	0.00	110.00	0.00	96.50	C
221	104955	517.00	182.00	0.00	110.00	0.00	589.00	C
221	104975	252.50	156.00	0.00	125.00	0.00	283.50	C
221	104984	53.50	124.00	0.00	120.00	0.00	57.50	C
221	104995	304.00	271.00	0.00	110.00	0.00	465.00	C
221	105029	550.00	281.00	96.00	110.00	157.00	660.00	C
221	105045	182.50	0.00	0.00	125.00	0.00	57.50	C
221	105064	524.50	134.00	0.00	125.00	0.00	533.50	C
221	105088	129.00	100.00	0.00	120.00	0.00	109.00	C
221	105097	750.00	140.00	0.00	125.00	15.00	750.00	C
221	105125	655.50	136.00	0.00	125.00	0.00	666.50	C
221	105147	750.00	164.00	0.00	125.00	39.00	750.00	C
221	105166	48.00	280.00	0.00	125.00	0.00	203.00	C
221	105175	187.00	92.00	0.00	110.00	0.00	169.00	C
221	105188	62.50	90.00	0.00	120.00	0.00	32.50	C
221	105209	94.50	98.00	0.00	110.00	0.00	82.50	C
221	105243	303.00	142.00	0.00	110.00	0.00	335.00	C
221	105265	550.00	364.50	0.00	110.00	144.50	660.00	C
221	105280	142.00	140.00	0.00	125.00	0.00	157.00	C
221	105286	171.50	256.00	0.00	110.00	0.00	317.50	C
221	105304	226.00	132.00	0.00	125.00	0.00	233.00	C
221	105327	175.50	188.00	0.00	125.00	0.00	238.50	C
221	105352	571.50	176.00	0.00	125.00	0.00	622.50	C
221	105372	666.50	142.00	0.00	125.00	0.00	683.50	C
221	105393	360.00	298.50	0.00	120.00	58.50	480.00	C
221	105420	407.00	166.00	0.00	110.00	0.00	463.00	C
221	105438	403.00	318.00	0.00	110.00	0.00	611.00	C
221	105458	250.00	280.50	0.00	110.00	0.00	420.50	C
221	105476	95.00	75.50	0.00	120.00	0.00	50.50	C
221	105509	109.50	115.00	0.00	110.00	0.00	114.50	C
221	105533	249.50	150.00	0.00	125.00	0.00	274.50	C
221	105544	577.00	116.00	0.00	125.00	0.00	568.00	C
221	105566	750.00	178.00	0.00	125.00	53.00	750.00	C
221	105604	375.50	166.00	0.00	110.00	0.00	431.50	C
221	105615	52.50	102.00	0.00	110.00	0.00	44.50	C
221	105644	750.00	188.00	0.00	125.00	63.00	750.00	C
221	105660	119.00	0.00	0.00	0.00	0.00	119.00	N
221	105685	26.50	216.00	0.00	110.00	0.00	132.50	C
221	105707	378.00	123.50	0.00	125.00	0.00	376.50	C
221	105747	48.00	54.00	0.00	0.00	0.00	102.00	N
221	105776	376.00	320.00	0.00	110.00	0.00	586.00	C
221	105814	109.00	150.00	0.00	125.00	0.00	134.00	C
221	105834	243.50	114.00	0.00	120.00	0.00	237.50	C
221	105859	750.00	200.00	0.00	125.00	75.00	750.00	C
221	105886	121.50	120.00	0.00	125.00	0.00	116.50	C
221	105923	4.00	256.00	0.00	110.00	0.00	150.00	C
221	105939	186.50	174.00	0.00	125.00	0.00	235.50	C
221	105949	550.00	275.50	0.00	110.00	55.50	660.00	C
221	105989	507.00	136.00	0.00	125.00	0.00	518.00	C
221	106028	408.50	266.00	0.00	110.00	0.00	564.50	C
221	106046	750.00	187.00	0.00	125.00	62.00	750.00	C
221	106083	691.00	130.00	0.00	125.00	0.00	696.00	C
221	106105	437.50	144.50	0.00	110.00	0.00	472.00	C
221	106123	725.00	150.00	0.00	125.00	0.00	750.00	C
221	106145	64.00	0.00	0.00	0.00	0.00	64.00	N
221	106166	750.00	198.00	0.00	125.00	73.00	750.00	C
221	106192	260.50	166.00	0.00	110.00	0.00	316.50	C
221	106223	181.50	258.00	0.00	110.00	0.00	329.50	C
221	106244	750.00	176.00	0.00	125.00	51.00	750.00	C
221	106262	229.50	283.50	0.00	110.00	0.00	403.00	C
221	106283	471.00	132.00	0.00	120.00	3.00	480.00	C
221	106289	566.50	148.00	0.00	125.00	0.00	589.50	C
221	106294	618.00	140.00	0.00	125.00	0.00	633.00	C
221	106298	660.00	184.00	0.00	110.00	74.00	660.00	C
221	106313	480.00	150.00	0.00	120.00	30.00	480.00	C
221	106323	746.00	134.00	0.00	125.00	5.00	750.00	C
221	106362	750.00	176.50	0.00	125.00	51.50	750.00	C
221	106378	411.00	149.50	0.00	110.00	0.00	450.50	C
221	106411	271.50	155.50	0.00	125.00	0.00	302.00	C
221	106428	750.00	130.00	0.00	125.00	5.00	750.00	C
221	106431	338.00	160.00	0.00	110.00	0.00	388.00	C
221	106456	750.00	188.00	0.00	125.00	63.00	750.00	C
221	106488	480.00	176.00	0.00	120.00	56.00	480.00	C
221	106507	492.00	136.00	0.00	125.00	0.00	503.00	C
221	106516	167.50	0.00	0.00	125.00	0.00	42.50	C
221	106538	538.50	170.00	0.00	110.00	0.00	598.50	C
221	106552	602.00	126.00	0.00	125.00	0.00	603.00	C
221	106578	484.50	168.00	0.00	125.00	0.00	527.50	C
221	106587	65.50	123.50	0.00	110.00	0.00	79.00	C
221	106591	247.00	0.00	0.00	0.00	0.00	247.00	N
221	106608	750.00	122.50	0.00	125.00	0.00	747.50	C
221	106629	141.50	124.00	0.00	125.00	0.00	140.50	C
221	106659	149.50	322.00	0.00	110.00	0.00	361.50	C
221	106667	206.50	136.00	0.00	125.00	0.00	217.50	C
221	106672	181.50	126.00	0.00	125.00	0.00	182.50	C
221	106683	603.50	154.00	0.00	125.00	0.00	632.50	C
221	106715	35.50	292.00	0.00	125.00	0.00	202.50	C
221	106726	541.50	278.50	0.00	110.00	50.00	660.00	C
221	106738	300.50	118.00	0.00	110.00	0.00	308.50	C
221	106750	480.00	138.00	0.00	120.00	18.00	480.00	C
221	106775	225.50	177.50	0.00	125.00	0.00	278.00	C
221	106806	660.00	177.00	0.00	110.00	67.00	660.00	C
221	106834	660.00	124.50	0.00	110.00	14.50	660.00	C
221	106875	523.50	166.00	0.00	110.00	0.00	579.50	C
221	106886	301.50	180.00	0.00	125.00	0.00	356.50	C
221	106919	750.00	188.00	0.00	125.00	63.00	750.00	C
221	106953	750.00	164.00	0.00	125.00	39.00	750.00	C
221	106962	296.00	284.00	0.00	110.00	0.00	470.00	C
221	106990	82.00	108.00	0.00	125.00	0.00	65.00	C
221	107009	370.00	138.00	0.00	120.00	0.00	388.00	C
221	107037	508.00	148.00	0.00	125.00	0.00	531.00	C
221	107041	417.50	130.00	0.00	125.00	0.00	422.50	C
221	107050	7.00	0.00	0.00	0.00	0.00	7.00	N
221	107076	166.00	94.00	0.00	110.00	0.00	150.00	C
221	107086	750.00	164.00	0.00	125.00	39.00	750.00	C
221	107107	344.00	122.00	0.00	125.00	0.00	341.00	C
221	107135	83.50	0.00	0.00	0.00	0.00	83.50	N
221	107138	313.00	158.00	0.00	120.00	0.00	351.00	C
221	107153	29.00	112.00	0.00	110.00	0.00	31.00	C
221	107174	621.00	138.00	0.00	125.00	0.00	634.00	C
221	107206	234.50	260.00	0.00	125.00	0.00	369.50	C
221	107228	444.50	140.50	0.00	110.00	0.00	475.00	C
221	107267	11.50	53.00	0.00	0.00	0.00	64.50	N
221	107295	54.00	150.00	0.00	125.00	0.00	79.00	C
221	107314	400.00	149.00	0.00	125.00	0.00	424.00	C
221	107325	33.50	308.00	0.00	125.00	0.00	216.50	C
221	107363	660.00	138.00	0.00	110.00	28.00	660.00	C
221	107391	750.00	184.00	0.00	125.00	59.00	750.00	C
221	107419	348.50	148.50	96.00	125.00	0.00	468.00	C
221	107444	750.00	191.00	0.00	125.00	66.00	750.00	C
221	107463	750.00	170.00	0.00	125.00	45.00	750.00	C
221	107499	328.00	304.00	0.00	110.00	0.00	522.00	C
221	107536	3.00	124.00	0.00	125.00	0.00	2.00	C
221	107554	425.00	158.00	0.00	125.00	0.00	458.00	C
221	107589	182.00	53.50	0.00	110.00	0.00	125.50	C
221	107623	750.00	173.50	0.00	125.00	48.50	750.00	C
221	107661	580.00	142.00	0.00	110.00	0.00	612.00	C
221	107680	283.50	156.00	0.00	125.00	0.00	314.50	C
221	107709	660.00	187.50	0.00	110.00	77.50	660.00	C
221	107740	660.00	163.00	0.00	110.00	53.00	660.00	C
221	107757	280.00	88.00	0.00	125.00	0.00	243.00	C
221	107761	41.50	80.00	0.00	110.00	0.00	11.50	C
221	107799	320.50	162.00	0.00	125.00	0.00	357.50	C
221	107824	50.50	284.00	0.00	110.00	0.00	224.50	C
221	107838	179.00	274.00	0.00	125.00	0.00	328.00	C
221	107856	263.00	61.00	0.00	110.00	0.00	214.00	C
221	107869	290.50	152.00	0.00	125.00	0.00	317.50	C
221	107881	258.00	126.00	0.00	125.00	0.00	259.00	C
221	107893	185.50	125.00	0.00	110.00	0.00	200.50	C
221	107918	201.00	269.00	0.00	110.00	0.00	360.00	C
221	107938	284.50	122.00	0.00	125.00	0.00	281.50	C
221	107972	293.00	102.00	0.00	120.00	0.00	275.00	C
221	107977	425.00	170.00	0.00	125.00	0.00	470.00	C
221	108007	284.00	150.00	0.00	110.00	0.00	324.00	C
221	108044	329.50	191.50	0.00	125.00	0.00	396.00	C
221	108071	256.00	130.00	0.00	125.00	0.00	261.00	C
221	108085	225.00	189.00	0.00	120.00	0.00	294.00	C
221	108093	331.00	178.00	0.00	125.00	0.00	384.00	C
221	108133	270.00	154.00	0.00	110.00	0.00	314.00	C
221	108164	94.00	324.00	0.00	110.00	0.00	308.00	C
221	108188	202.00	166.00	0.00	125.00	0.00	243.00	C
221	108206	243.00	164.00	0.00	125.00	0.00	282.00	C
221	108209	78.00	160.00	0.00	0.00	0.00	238.00	N
221	108244	82.00	132.00	0.00	0.00	0.00	214.00	N
221	108254	101.00	247.00	0.00	125.00	0.00	223.00	C
221	108287	80.00	160.00	0.00	0.00	0.00	240.00	N
221	108298	0.00	273.00	0.00	110.00	0.00	163.00	C
221	108331	94.00	170.00	0.00	0.00	0.00	264.00	N
221	108367	0.00	80.00	0.00	0.00	0.00	80.00	N
221	108389	0.00	106.00	0.00	0.00	0.00	106.00	N
221	108405	0.00	102.00	0.00	0.00	0.00	102.00	N
221	108413	0.00	122.00	0.00	0.00	0.00	122.00	N
222	100444	34.50	52.00	0.00	0.00	0.00	86.50	N
222	100466	599.50	140.00	0.00	125.00	0.00	614.50	C
222	100475	660.00	206.00	0.00	110.00	96.00	660.00	C
222	100478	660.00	198.00	64.00	110.00	152.00	660.00	C
222	100514	278.50	138.00	0.00	110.00	0.00	306.50	C
222	100546	237.50	168.00	0.00	125.00	0.00	280.50	C
222	100549	660.00	110.00	0.00	110.00	0.00	660.00	C
222	100572	595.50	0.00	0.00	125.00	0.00	470.50	C
222	100576	536.00	170.00	0.00	125.00	0.00	581.00	C
222	100604	398.00	86.00	0.00	110.00	0.00	374.00	C
222	100643	136.00	120.00	0.00	125.00	0.00	131.00	C
222	100668	51.50	0.00	0.00	0.00	0.00	51.50	N
222	100691	433.00	58.00	0.00	110.00	0.00	381.00	C
222	100698	358.00	156.00	0.00	125.00	0.00	389.00	C
222	100709	281.50	158.00	0.00	125.00	0.00	314.50	C
222	100748	750.00	167.00	0.00	125.00	42.00	750.00	C
222	100763	712.00	0.00	0.00	125.00	0.00	587.00	C
222	100786	3.50	116.00	0.00	0.00	0.00	119.50	N
222	100805	187.00	115.00	0.00	125.00	0.00	177.00	C
222	100844	297.00	133.50	0.00	125.00	0.00	305.50	C
222	100862	269.00	146.50	0.00	125.00	0.00	290.50	C
222	100897	394.00	136.00	0.00	110.00	0.00	420.00	C
222	100934	453.50	66.00	0.00	125.00	0.00	394.50	C
222	100953	169.00	0.00	0.00	110.00	0.00	59.00	C
222	100992	138.00	110.00	0.00	125.00	0.00	123.00	C
222	101015	118.50	120.00	0.00	110.00	0.00	128.50	C
222	101032	526.00	155.50	0.00	125.00	0.00	556.50	C
222	101073	430.50	134.00	0.00	125.00	0.00	439.50	C
222	101100	660.00	112.00	0.00	110.00	2.00	660.00	C
222	101131	521.00	174.00	0.00	110.00	0.00	585.00	C
222	101151	357.50	162.00	0.00	125.00	0.00	394.50	C
222	101173	681.50	176.00	0.00	125.00	0.00	732.50	C
222	101182	434.00	144.00	0.00	120.00	0.00	458.00	C
222	101218	503.00	170.00	0.00	125.00	0.00	548.00	C
222	101259	406.50	163.00	0.00	125.00	0.00	444.50	C
222	101285	660.00	126.00	0.00	110.00	16.00	660.00	C
222	101314	349.50	138.00	0.00	125.00	0.00	362.50	C
222	101346	750.00	206.00	0.00	125.00	81.00	750.00	C
222	101374	398.50	142.50	0.00	125.00	0.00	416.00	C
222	101387	189.50	202.00	0.00	125.00	0.00	266.50	C
222	101391	227.00	44.00	0.00	110.00	0.00	161.00	C
222	101423	562.00	143.00	0.00	110.00	0.00	595.00	C
222	101432	565.00	100.00	0.00	110.00	0.00	555.00	C
222	101446	750.00	158.00	0.00	125.00	33.00	750.00	C
222	101486	672.50	164.00	0.00	125.00	0.00	711.50	C
222	101490	625.00	301.00	0.00	125.00	51.00	750.00	C
222	101510	660.00	198.00	0.00	110.00	88.00	660.00	C
222	101528	309.50	134.00	0.00	125.00	0.00	318.50	C
222	101548	660.00	150.00	0.00	110.00	40.00	660.00	C
222	101557	448.00	130.00	0.00	120.00	0.00	458.00	C
222	101579	357.50	134.00	0.00	125.00	0.00	366.50	C
222	101603	469.50	155.00	0.00	110.00	0.00	514.50	C
222	101618	750.00	196.00	0.00	125.00	71.00	750.00	C
222	101653	589.00	307.00	0.00	125.00	21.00	750.00	C
222	101659	342.50	152.00	0.00	110.00	0.00	384.50	C
222	101663	99.50	104.50	0.00	110.00	0.00	94.00	C
222	101670	750.00	202.00	0.00	125.00	77.00	750.00	C
222	101685	82.50	93.00	0.00	125.00	0.00	50.50	C
222	101712	660.00	200.00	0.00	110.00	90.00	660.00	C
222	101749	513.00	170.00	0.00	125.00	0.00	558.00	C
222	101780	750.00	184.00	0.00	125.00	59.00	750.00	C
222	101784	43.50	0.00	0.00	0.00	0.00	43.50	N
222	101796	240.00	303.50	0.00	125.00	0.00	418.50	C
222	101830	150.00	0.00	0.00	125.00	0.00	25.00	C
222	101838	660.00	0.00	0.00	110.00	0.00	550.00	C
222	101871	159.50	76.00	0.00	110.00	0.00	125.50	C
222	101883	76.00	90.00	0.00	125.00	0.00	41.00	C
222	101886	195.00	132.00	0.00	110.00	0.00	217.00	C
222	101897	572.50	144.00	0.00	125.00	0.00	591.50	C
222	101938	714.00	0.00	0.00	125.00	0.00	589.00	C
222	101971	373.00	144.50	0.00	125.00	0.00	392.50	C
222	102001	13.50	171.00	0.00	125.00	0.00	59.50	C
222	102026	475.50	130.00	0.00	110.00	0.00	495.50	C
222	102054	535.50	170.00	0.00	125.00	0.00	580.50	C
222	102082	216.50	142.00	0.00	125.00	0.00	233.50	C
222	102098	382.00	140.00	0.00	120.00	0.00	402.00	C
222	102133	544.00	140.00	0.00	110.00	0.00	574.00	C
222	102160	747.00	132.00	0.00	125.00	4.00	750.00	C
222	102192	750.00	188.00	0.00	125.00	63.00	750.00	C
222	102203	318.00	124.00	0.00	110.00	0.00	332.00	C
222	102216	510.00	142.00	0.00	125.00	0.00	527.00	C
222	102234	750.00	179.00	0.00	125.00	54.00	750.00	C
222	102261	277.00	0.00	0.00	125.00	0.00	152.00	C
222	102291	134.00	116.00	0.00	110.00	0.00	140.00	C
222	102312	160.50	127.50	0.00	125.00	0.00	163.00	C
222	102325	548.50	134.00	0.00	125.00	0.00	557.50	C
222	102362	609.50	167.50	0.00	125.00	0.00	652.00	C
222	102382	750.00	166.00	0.00	125.00	41.00	750.00	C
222	102402	291.00	130.00	0.00	125.00	0.00	296.00	C
222	102434	351.50	0.00	0.00	125.00	0.00	226.50	C
222	102441	117.00	184.00	0.00	110.00	0.00	191.00	C
222	102469	152.50	62.00	0.00	125.00	0.00	89.50	C
222	102500	341.50	140.00	0.00	125.00	0.00	356.50	C
222	102516	660.00	156.00	0.00	110.00	46.00	660.00	C
222	102536	306.00	134.00	8.00	125.00	0.00	323.00	C
222	102541	304.00	0.00	0.00	125.00	0.00	179.00	C
222	102577	156.50	136.00	0.00	125.00	0.00	167.50	C
222	102612	37.50	0.00	0.00	0.00	0.00	37.50	N
222	102642	252.00	97.00	0.00	125.00	0.00	224.00	C
222	102682	344.50	0.00	0.00	125.00	0.00	219.50	C
222	102706	42.50	84.00	0.00	110.00	0.00	16.50	C
222	102711	243.50	117.50	0.00	125.00	0.00	236.00	C
222	102749	536.50	156.00	0.00	125.00	0.00	567.50	C
222	102770	660.00	139.50	0.00	110.00	29.50	660.00	C
222	102800	112.00	0.00	0.00	0.00	0.00	112.00	N
222	102803	625.00	414.00	0.00	125.00	164.00	750.00	C
222	102837	443.50	160.00	0.00	110.00	0.00	493.50	C
222	102876	414.50	150.00	0.00	125.00	0.00	439.50	C
222	102909	371.50	0.00	0.00	125.00	0.00	246.50	C
222	102950	397.50	122.00	0.00	110.00	0.00	409.50	C
222	102953	173.00	161.50	0.00	125.00	0.00	209.50	C
222	102964	503.00	136.00	0.00	110.00	0.00	529.00	C
222	102991	660.00	168.00	0.00	110.00	58.00	660.00	C
222	103017	137.50	270.50	0.00	125.00	0.00	283.00	C
222	103038	215.50	0.00	0.00	110.00	0.00	105.50	C
222	103047	750.00	184.00	0.00	125.00	59.00	750.00	C
222	103084	60.50	174.00	0.00	125.00	0.00	109.50	C
222	103115	402.00	150.00	0.00	125.00	0.00	427.00	C
222	103122	750.00	120.00	0.00	125.00	0.00	745.00	C
222	103139	111.50	142.00	0.00	125.00	0.00	128.50	C
222	103147	642.50	134.50	0.00	110.00	7.00	660.00	C
222	103172	436.50	0.00	0.00	125.00	0.00	311.50	C
222	103180	457.50	140.00	0.00	110.00	0.00	487.50	C
222	103194	585.50	0.00	0.00	125.00	0.00	460.50	C
222	103218	745.00	114.00	0.00	125.00	0.00	734.00	C
222	103235	59.00	136.00	0.00	125.00	0.00	70.00	C
222	103272	68.00	0.00	0.00	0.00	0.00	68.00	N
222	103298	190.00	110.00	0.00	125.00	0.00	175.00	C
222	103314	750.00	182.00	0.00	125.00	57.00	750.00	C
222	103353	750.00	138.50	0.00	125.00	13.50	750.00	C
222	103382	436.00	154.00	0.00	110.00	0.00	480.00	C
222	103396	636.00	126.00	0.00	125.00	0.00	637.00	C
222	103404	603.50	156.00	0.00	110.00	0.00	649.50	C
222	103417	379.00	156.00	0.00	125.00	0.00	410.00	C
222	103443	568.50	150.00	0.00	125.00	0.00	593.50	C
222	103454	480.00	0.00	0.00	120.00	0.00	360.00	C
222	103470	468.00	164.50	0.00	125.00	0.00	507.50	C
222	103478	475.00	176.00	0.00	125.00	0.00	526.00	C
222	103503	660.00	146.00	0.00	110.00	36.00	660.00	C
222	103530	750.00	170.00	0.00	125.00	45.00	750.00	C
222	103555	439.00	118.00	0.00	110.00	0.00	447.00	C
222	103582	750.00	0.00	0.00	125.00	0.00	625.00	C
222	103605	480.00	190.00	0.00	120.00	70.00	480.00	C
222	103620	216.00	0.00	0.00	110.00	0.00	106.00	C
222	103643	193.50	82.00	0.00	125.00	0.00	150.50	C
222	103670	101.50	48.00	-4.00	125.00	0.00	20.50	C
222	103707	371.00	0.00	0.00	110.00	0.00	261.00	C
222	103748	659.00	118.00	0.00	125.00	0.00	652.00	C
222	103773	480.00	152.00	0.00	120.00	32.00	480.00	C
222	103780	83.00	0.00	0.00	0.00	0.00	83.00	N
222	103810	291.50	118.00	0.00	125.00	0.00	284.50	C
222	103815	262.00	0.00	0.00	110.00	0.00	152.00	C
222	103841	750.00	140.00	0.00	125.00	15.00	750.00	C
222	103871	81.00	0.00	0.00	0.00	0.00	81.00	N
222	103881	543.50	0.00	0.00	125.00	0.00	418.50	C
222	103920	596.50	150.00	0.00	110.00	0.00	636.50	C
222	103940	10.00	140.00	0.00	110.00	0.00	40.00	C
222	103973	595.00	158.00	0.00	110.00	0.00	643.00	C
222	103984	116.50	52.00	0.00	120.00	0.00	48.50	C
222	104019	167.00	178.00	0.00	125.00	0.00	220.00	C
222	104034	291.50	129.00	0.00	110.00	0.00	310.50	C
222	104054	620.00	140.00	0.00	125.00	0.00	635.00	C
222	104070	627.50	159.50	0.00	110.00	17.00	660.00	C
222	104086	557.00	138.50	0.00	125.00	0.00	570.50	C
222	104091	422.00	158.00	0.00	110.00	0.00	470.00	C
222	104130	750.00	184.00	0.00	125.00	59.00	750.00	C
222	104157	272.50	0.00	0.00	125.00	0.00	147.50	C
222	104195	116.50	0.00	0.00	0.00	0.00	116.50	N
222	104230	25.00	169.50	0.00	125.00	0.00	69.50	C
222	104252	750.00	192.00	0.00	125.00	67.00	750.00	C
222	104274	485.50	154.00	0.00	110.00	0.00	529.50	C
222	104289	82.00	28.00	0.00	0.00	0.00	110.00	N
222	104320	437.50	128.00	0.00	125.00	0.00	440.50	C
222	104336	548.50	127.50	0.00	110.00	0.00	566.00	C
222	104346	35.00	0.00	0.00	0.00	0.00	35.00	N
222	104383	660.00	144.00	0.00	110.00	34.00	660.00	C
222	104410	480.00	204.50	0.00	120.00	84.50	480.00	C
222	104438	635.00	154.00	0.00	125.00	0.00	664.00	C
222	104453	750.00	146.00	0.00	125.00	21.00	750.00	C
222	104474	294.00	231.00	0.00	125.00	0.00	400.00	C
222	104485	750.00	200.00	0.00	125.00	75.00	750.00	C
222	104499	40.00	0.00	0.00	0.00	0.00	40.00	N
222	104523	660.00	158.00	0.00	110.00	48.00	660.00	C
222	104558	486.50	146.00	0.00	125.00	0.00	507.50	C
222	104567	17.50	104.00	0.00	0.00	0.00	121.50	N
222	104584	9.00	105.50	0.00	0.00	0.00	114.50	N
222	104614	482.50	0.00	0.00	125.00	0.00	357.50	C
222	104643	660.00	178.00	0.00	110.00	68.00	660.00	C
222	104670	137.00	154.00	0.00	125.00	0.00	166.00	C
222	104683	750.00	133.50	0.00	125.00	8.50	750.00	C
222	104708	391.00	156.00	0.00	125.00	0.00	422.00	C
222	104714	590.00	156.00	0.00	125.00	0.00	621.00	C
222	104731	750.00	174.50	0.00	125.00	49.50	750.00	C
222	104749	149.50	139.50	0.00	110.00	0.00	179.00	C
222	104757	390.50	302.00	0.00	125.00	0.00	567.50	C
222	104789	123.00	77.00	0.00	125.00	0.00	75.00	C
222	104829	625.00	366.00	0.00	125.00	116.00	750.00	C
222	104832	106.00	98.00	0.00	125.00	0.00	79.00	C
222	104871	662.00	0.00	0.00	125.00	0.00	537.00	C
222	104882	403.00	0.00	0.00	110.00	0.00	293.00	C
222	104901	588.00	0.00	0.00	110.00	0.00	478.00	C
222	104920	96.50	0.00	0.00	0.00	0.00	96.50	N
222	104955	589.00	102.00	0.00	110.00	0.00	581.00	C
222	104975	283.50	103.50	0.00	125.00	0.00	262.00	C
222	104984	57.50	62.50	0.00	120.00	0.00	0.00	C
222	104995	465.00	146.00	0.00	110.00	0.00	501.00	C
222	105029	660.00	128.00	0.00	110.00	18.00	660.00	C
222	105045	57.50	0.00	0.00	0.00	0.00	57.50	N
222	105064	533.50	165.00	40.00	125.00	0.00	613.50	C
222	105088	109.00	126.00	0.00	120.00	0.00	115.00	C
222	105097	750.00	0.00	0.00	125.00	0.00	625.00	C
222	105125	666.50	0.00	0.00	125.00	0.00	541.50	C
222	105147	750.00	0.00	40.00	125.00	0.00	665.00	C
222	105166	203.00	210.50	0.00	125.00	0.00	288.50	C
222	105175	169.00	114.00	0.00	110.00	0.00	173.00	C
222	105188	32.50	0.00	0.00	0.00	0.00	32.50	N
222	105209	82.50	115.50	0.00	110.00	0.00	88.00	C
222	105243	335.00	96.00	0.00	110.00	0.00	321.00	C
222	105265	660.00	187.00	0.00	110.00	77.00	660.00	C
222	105280	157.00	98.00	0.00	125.00	0.00	130.00	C
222	105286	317.50	152.00	0.00	110.00	0.00	359.50	C
222	105304	233.00	0.00	0.00	125.00	0.00	108.00	C
222	105327	238.50	0.00	0.00	125.00	0.00	113.50	C
222	105352	622.50	148.00	0.00	125.00	0.00	645.50	C
222	105372	683.50	144.00	0.00	125.00	0.00	702.50	C
222	105393	480.00	140.50	0.00	120.00	20.50	480.00	C
222	105420	463.00	119.00	0.00	110.00	0.00	472.00	C
222	105438	611.00	136.00	0.00	110.00	0.00	637.00	C
222	105458	420.50	144.00	0.00	110.00	0.00	454.50	C
222	105476	50.50	134.00	0.00	120.00	0.00	64.50	C
222	105509	114.50	148.00	0.00	110.00	0.00	152.50	C
222	105533	274.50	127.00	0.00	125.00	0.00	276.50	C
222	105544	568.00	158.00	-158.00	125.00	0.00	443.00	C
222	105566	750.00	180.00	0.00	125.00	55.00	750.00	C
222	105604	431.50	132.00	0.00	110.00	0.00	453.50	C
222	105615	44.50	103.00	0.00	110.00	0.00	37.50	C
222	105644	750.00	180.00	0.00	125.00	55.00	750.00	C
222	105660	119.00	0.00	0.00	0.00	0.00	119.00	N
222	105685	132.50	157.50	0.00	110.00	0.00	180.00	C
222	105707	376.50	140.00	0.00	125.00	0.00	391.50	C
222	105747	102.00	30.00	0.00	110.00	0.00	22.00	C
222	105776	586.00	149.50	0.00	110.00	0.00	625.50	C
222	105814	134.00	174.00	0.00	125.00	0.00	183.00	C
222	105834	237.50	156.00	0.00	120.00	0.00	273.50	C
222	105859	750.00	192.00	0.00	125.00	67.00	750.00	C
222	105886	116.50	94.00	0.00	125.00	0.00	85.50	C
222	105923	150.00	192.00	0.00	110.00	0.00	232.00	C
222	105939	235.50	135.50	0.00	125.00	0.00	246.00	C
222	105949	660.00	138.00	0.00	110.00	28.00	660.00	C
222	105989	518.00	126.00	0.00	125.00	0.00	519.00	C
222	106028	564.50	140.00	0.00	110.00	0.00	594.50	C
222	106046	750.00	166.00	0.00	125.00	41.00	750.00	C
222	106083	696.00	128.00	0.00	125.00	0.00	699.00	C
222	106105	472.00	116.00	0.00	110.00	0.00	478.00	C
222	106123	750.00	0.00	0.00	125.00	0.00	625.00	C
222	106145	64.00	108.00	0.00	125.00	0.00	47.00	C
222	106166	750.00	158.50	0.00	125.00	33.50	750.00	C
222	106192	316.50	135.50	0.00	110.00	0.00	342.00	C
222	106223	329.50	84.00	0.00	110.00	0.00	303.50	C
222	106244	750.00	160.00	0.00	125.00	35.00	750.00	C
222	106262	403.00	120.00	0.00	110.00	0.00	413.00	C
222	106283	480.00	158.50	0.00	120.00	38.50	480.00	C
222	106289	589.50	130.00	0.00	125.00	0.00	594.50	C
222	106294	633.00	150.00	0.00	125.00	0.00	658.00	C
222	106298	660.00	196.00	0.00	110.00	86.00	660.00	C
222	106313	480.00	142.50	0.00	120.00	22.50	480.00	C
222	106323	750.00	128.00	0.00	125.00	3.00	750.00	C
222	106362	750.00	158.00	0.00	125.00	33.00	750.00	C
222	106378	450.50	160.00	0.00	110.00	0.00	500.50	C
222	106411	302.00	132.00	0.00	125.00	0.00	309.00	C
222	106428	750.00	139.00	0.00	125.00	14.00	750.00	C
222	106431	388.00	88.00	0.00	110.00	0.00	366.00	C
222	106456	750.00	172.00	0.00	125.00	47.00	750.00	C
222	106488	480.00	182.00	0.00	120.00	62.00	480.00	C
222	106507	503.00	146.00	0.00	125.00	0.00	524.00	C
222	106516	42.50	74.00	0.00	0.00	0.00	116.50	N
222	106538	598.50	169.00	0.00	110.00	0.00	657.50	C
222	106552	603.00	177.00	0.00	125.00	0.00	655.00	C
222	106578	527.50	136.50	0.00	125.00	0.00	539.00	C
222	106587	79.00	34.50	0.00	110.00	0.00	3.50	C
222	106591	247.00	111.50	0.00	110.00	0.00	248.50	C
222	106608	747.50	120.00	0.00	125.00	0.00	742.50	C
222	106629	140.50	176.00	0.00	125.00	0.00	191.50	C
222	106659	361.50	174.00	0.00	110.00	0.00	425.50	C
222	106667	217.50	146.00	0.00	125.00	0.00	238.50	C
222	106672	182.50	154.00	0.00	125.00	0.00	211.50	C
222	106683	632.50	130.50	0.00	125.00	0.00	638.00	C
222	106715	202.50	142.00	0.00	125.00	0.00	219.50	C
222	106726	660.00	142.00	0.00	110.00	32.00	660.00	C
222	106738	308.50	145.50	0.00	110.00	0.00	344.00	C
222	106750	480.00	144.00	0.00	120.00	24.00	480.00	C
222	106775	278.00	148.00	0.00	125.00	0.00	301.00	C
222	106806	660.00	174.00	0.00	110.00	64.00	660.00	C
222	106834	660.00	160.00	0.00	110.00	50.00	660.00	C
222	106875	579.50	137.00	0.00	110.00	0.00	606.50	C
222	106886	356.50	136.00	0.00	125.00	0.00	367.50	C
222	106919	750.00	190.50	0.00	125.00	65.50	750.00	C
222	106953	750.00	0.00	0.00	125.00	0.00	625.00	C
222	106962	470.00	74.00	0.00	110.00	0.00	434.00	C
222	106990	65.00	52.00	0.00	0.00	0.00	117.00	N
222	107009	388.00	120.50	0.00	120.00	0.00	388.50	C
222	107037	531.00	124.00	0.00	125.00	0.00	530.00	C
222	107041	422.50	154.00	0.00	125.00	0.00	451.50	C
222	107050	7.00	0.00	0.00	0.00	0.00	7.00	N
222	107076	150.00	82.00	0.00	110.00	0.00	122.00	C
222	107086	750.00	192.00	0.00	125.00	67.00	750.00	C
222	107107	341.00	173.00	0.00	125.00	0.00	389.00	C
222	107135	83.50	52.00	0.00	110.00	0.00	25.50	C
222	107138	351.00	128.00	0.00	120.00	0.00	359.00	C
222	107153	31.00	0.00	0.00	0.00	0.00	31.00	N
222	107174	634.00	144.00	0.00	125.00	0.00	653.00	C
222	107206	369.50	144.00	0.00	125.00	0.00	388.50	C
222	107228	475.00	173.50	0.00	110.00	0.00	538.50	C
222	107267	64.50	0.00	0.00	0.00	0.00	64.50	N
222	107295	79.00	128.00	0.00	125.00	0.00	82.00	C
222	107314	424.00	140.00	0.00	125.00	0.00	439.00	C
222	107325	216.50	182.50	0.00	125.00	0.00	274.00	C
222	107363	660.00	142.00	0.00	110.00	32.00	660.00	C
222	107391	750.00	168.00	0.00	125.00	43.00	750.00	C
222	107419	468.00	140.00	0.00	125.00	0.00	483.00	C
222	107444	750.00	154.50	0.00	125.00	29.50	750.00	C
222	107463	750.00	194.50	0.00	125.00	69.50	750.00	C
222	107499	522.00	166.00	0.00	110.00	0.00	578.00	C
222	107536	2.00	137.00	0.00	125.00	0.00	14.00	C
222	107554	458.00	116.50	0.00	125.00	0.00	449.50	C
222	107589	125.50	48.50	0.00	110.00	0.00	64.00	C
222	107623	750.00	180.00	0.00	125.00	55.00	750.00	C
222	107661	612.00	153.50	0.00	110.00	0.00	655.50	C
222	107680	314.50	160.00	0.00	125.00	0.00	349.50	C
222	107709	660.00	178.00	0.00	110.00	68.00	660.00	C
222	107740	660.00	142.50	0.00	110.00	32.50	660.00	C
222	107757	243.00	159.00	0.00	125.00	0.00	277.00	C
222	107761	11.50	112.00	0.00	110.00	0.00	13.50	C
222	107799	357.50	122.00	0.00	125.00	0.00	354.50	C
222	107824	224.50	146.00	0.00	110.00	0.00	260.50	C
222	107838	328.00	141.50	0.00	125.00	0.00	344.50	C
222	107856	214.00	96.00	0.00	110.00	0.00	200.00	C
222	107869	317.50	156.50	0.00	125.00	0.00	349.00	C
222	107881	259.00	124.00	0.00	125.00	0.00	258.00	C
222	107893	200.50	158.00	0.00	110.00	0.00	248.50	C
222	107918	360.00	100.00	0.00	110.00	0.00	350.00	C
222	107938	281.50	98.50	0.00	125.00	0.00	255.00	C
222	107972	275.00	180.00	0.00	120.00	0.00	335.00	C
222	107977	470.00	173.50	0.00	125.00	0.00	518.50	C
222	108007	324.00	150.00	0.00	110.00	0.00	364.00	C
222	108044	396.00	198.00	0.00	125.00	0.00	469.00	C
222	108071	261.00	95.00	0.00	125.00	0.00	231.00	C
222	108085	294.00	178.00	0.00	120.00	0.00	352.00	C
222	108093	384.00	186.00	0.00	125.00	0.00	445.00	C
222	108121	0.00	96.50	0.00	0.00	0.00	96.50	N
222	108133	314.00	156.00	0.00	110.00	0.00	360.00	C
222	108164	308.00	135.50	0.00	110.00	0.00	333.50	C
222	108188	243.00	84.00	0.00	125.00	0.00	202.00	C
222	108206	282.00	164.50	0.00	125.00	0.00	321.50	C
222	108209	238.00	0.00	0.00	0.00	0.00	238.00	N
222	108244	214.00	88.00	0.00	125.00	0.00	177.00	C
222	108254	223.00	208.00	0.00	125.00	0.00	306.00	C
222	108287	240.00	128.00	0.00	125.00	0.00	243.00	C
222	108298	163.00	163.00	0.00	110.00	0.00	216.00	C
222	108331	264.00	142.00	0.00	125.00	0.00	281.00	C
222	108346	0.00	262.00	0.00	0.00	0.00	262.00	N
222	108367	80.00	138.00	0.00	0.00	0.00	218.00	N
222	108389	106.00	176.00	0.00	110.00	0.00	172.00	C
222	108405	102.00	142.00	0.00	0.00	0.00	244.00	N
222	108413	122.00	133.00	0.00	110.00	0.00	145.00	C
222	108438	0.00	76.00	0.00	0.00	0.00	76.00	N
222	108480	0.00	134.00	0.00	0.00	0.00	134.00	N
222	108484	0.00	126.50	0.00	0.00	0.00	126.50	N
222	108512	0.00	100.00	0.00	0.00	0.00	100.00	N
223	100444	86.50	0.00	0.00	0.00	0.00	86.50	N
223	100466	614.50	122.00	0.00	130.00	0.00	606.50	C
223	100475	660.00	154.00	0.00	110.00	44.00	660.00	C
223	100478	660.00	180.00	0.00	110.00	70.00	660.00	C
223	100514	306.50	156.00	0.00	110.00	0.00	352.50	C
223	100546	280.50	125.00	0.00	130.00	0.00	275.50	C
223	100549	660.00	124.00	0.00	110.00	14.00	660.00	C
223	100572	470.50	271.50	0.00	130.00	0.00	612.00	C
223	100576	581.00	130.00	0.00	130.00	0.00	581.00	C
223	100604	374.00	54.00	0.00	110.00	0.00	318.00	C
223	100643	131.00	121.50	0.00	130.00	0.00	122.50	C
223	100668	51.50	157.50	0.00	130.00	0.00	79.00	C
223	100691	381.00	136.00	0.00	110.00	0.00	407.00	C
223	100698	389.00	114.00	0.00	130.00	0.00	373.00	C
223	100709	314.50	164.00	0.00	130.00	0.00	348.50	C
223	100748	750.00	118.00	-118.00	130.00	0.00	620.00	C
223	100763	587.00	140.00	0.00	130.00	0.00	597.00	C
223	100786	119.50	132.00	0.00	130.00	0.00	121.50	C
223	100805	177.00	116.50	0.00	130.00	0.00	163.50	C
223	100844	305.50	146.00	0.00	130.00	0.00	321.50	C
223	100862	290.50	129.00	0.00	130.00	0.00	289.50	C
223	100897	420.00	138.00	0.00	110.00	0.00	448.00	C
223	100934	394.50	201.00	0.00	130.00	0.00	465.50	C
223	100953	59.00	132.00	0.00	110.00	0.00	81.00	C
223	100992	123.00	106.00	0.00	130.00	0.00	99.00	C
223	101015	128.50	118.00	0.00	110.00	0.00	136.50	C
223	101032	556.50	140.00	0.00	130.00	0.00	566.50	C
223	101073	439.50	166.00	0.00	130.00	0.00	475.50	C
223	101100	660.00	154.00	0.00	110.00	44.00	660.00	C
223	101131	585.00	120.00	0.00	110.00	0.00	595.00	C
223	101151	394.50	37.50	0.00	130.00	0.00	302.00	C
223	101173	732.50	102.00	0.00	130.00	0.00	704.50	C
223	101182	458.00	144.50	0.00	120.00	2.50	480.00	C
223	101218	548.00	48.00	0.00	130.00	0.00	466.00	C
223	101259	444.50	102.00	0.00	130.00	0.00	416.50	C
223	101285	660.00	119.00	0.00	110.00	9.00	660.00	C
223	101314	362.50	144.00	0.00	130.00	0.00	376.50	C
223	101346	750.00	168.50	0.00	130.00	8.50	780.00	C
223	101374	416.00	136.00	0.00	130.00	0.00	422.00	C
223	101387	266.50	128.00	0.00	130.00	0.00	264.50	C
223	101391	161.00	0.00	0.00	110.00	0.00	51.00	C
223	101423	595.00	126.00	0.00	110.00	0.00	611.00	C
223	101432	555.00	0.00	0.00	110.00	0.00	445.00	C
223	101446	750.00	136.00	0.00	130.00	0.00	756.00	C
223	101486	711.50	110.00	0.00	130.00	0.00	691.50	C
223	101490	750.00	116.00	0.00	130.00	0.00	736.00	C
223	101510	660.00	166.00	0.00	110.00	56.00	660.00	C
223	101528	318.50	150.00	0.00	130.00	0.00	338.50	C
223	101548	660.00	140.00	0.00	110.00	30.00	660.00	C
223	101557	458.00	134.00	0.00	120.00	0.00	472.00	C
223	101579	366.50	132.00	0.00	130.00	0.00	368.50	C
223	101603	514.50	0.00	0.00	110.00	0.00	404.50	C
223	101618	750.00	166.00	0.00	130.00	6.00	780.00	C
223	101653	750.00	132.00	0.00	130.00	0.00	752.00	C
223	101659	384.50	92.00	0.00	110.00	0.00	366.50	C
223	101663	94.00	160.00	0.00	110.00	0.00	144.00	C
223	101670	750.00	156.00	0.00	130.00	0.00	776.00	C
223	101685	50.50	0.00	0.00	0.00	0.00	50.50	N
223	101712	660.00	164.00	0.00	110.00	54.00	660.00	C
223	101749	558.00	122.50	0.00	130.00	0.00	550.50	C
223	101780	750.00	166.00	0.00	130.00	6.00	780.00	C
223	101784	43.50	0.00	0.00	0.00	0.00	43.50	N
223	101796	418.50	120.50	0.00	130.00	0.00	409.00	C
223	101830	25.00	0.00	0.00	0.00	0.00	25.00	N
223	101838	550.00	112.00	0.00	110.00	0.00	552.00	C
223	101871	125.50	125.00	0.00	110.00	0.00	140.50	C
223	101883	41.00	0.00	0.00	0.00	0.00	41.00	N
223	101886	217.00	94.00	0.00	110.00	0.00	201.00	C
223	101897	591.50	98.00	0.00	130.00	0.00	559.50	C
223	101938	589.00	256.00	0.00	130.00	0.00	715.00	C
223	101971	392.50	128.50	0.00	130.00	0.00	391.00	C
223	102001	59.50	64.00	0.00	0.00	0.00	123.50	N
223	102026	495.50	124.00	0.00	110.00	0.00	509.50	C
223	102054	580.50	124.00	0.00	130.00	0.00	574.50	C
223	102082	233.50	120.00	0.00	130.00	0.00	223.50	C
223	102098	402.00	70.00	0.00	120.00	0.00	352.00	C
223	102133	574.00	129.50	0.00	110.00	0.00	593.50	C
223	102160	750.00	112.50	0.00	130.00	0.00	732.50	C
223	102192	750.00	171.00	0.00	130.00	11.00	780.00	C
223	102203	332.00	108.00	0.00	110.00	0.00	330.00	C
223	102216	527.00	124.00	0.00	130.00	0.00	521.00	C
223	102234	750.00	160.00	0.00	130.00	0.00	780.00	C
223	102261	152.00	0.00	0.00	130.00	0.00	22.00	C
223	102291	140.00	140.00	0.00	110.00	0.00	170.00	C
223	102312	163.00	143.00	0.00	130.00	0.00	176.00	C
223	102325	557.50	120.00	0.00	130.00	0.00	547.50	C
223	102362	652.00	130.00	0.00	130.00	0.00	652.00	C
223	102382	750.00	164.00	0.00	130.00	4.00	780.00	C
223	102402	296.00	152.00	0.00	130.00	0.00	318.00	C
223	102434	226.50	0.00	0.00	130.00	0.00	96.50	C
223	102441	191.00	84.00	0.00	110.00	0.00	165.00	C
223	102469	89.50	100.00	0.00	130.00	0.00	59.50	C
223	102500	356.50	132.00	0.00	130.00	0.00	358.50	C
223	102516	660.00	118.00	0.00	110.00	8.00	660.00	C
223	102536	323.00	132.00	0.00	130.00	0.00	325.00	C
223	102541	179.00	238.50	0.00	130.00	0.00	287.50	C
223	102577	167.50	131.50	0.00	130.00	0.00	169.00	C
223	102612	37.50	126.00	0.00	130.00	0.00	33.50	C
223	102642	224.00	92.00	0.00	130.00	0.00	186.00	C
223	102682	219.50	134.00	0.00	130.00	0.00	223.50	C
223	102706	16.50	56.00	0.00	0.00	0.00	72.50	N
223	102711	236.00	116.00	0.00	130.00	0.00	222.00	C
223	102749	567.50	108.00	0.00	130.00	0.00	545.50	C
223	102770	660.00	154.00	0.00	110.00	44.00	660.00	C
223	102800	112.00	0.00	0.00	0.00	0.00	112.00	N
223	102803	750.00	172.00	0.00	130.00	12.00	780.00	C
223	102837	493.50	124.00	0.00	110.00	0.00	507.50	C
223	102876	439.50	124.00	0.00	130.00	0.00	433.50	C
223	102909	246.50	82.00	0.00	130.00	0.00	198.50	C
223	102950	409.50	114.00	0.00	110.00	0.00	413.50	C
223	102953	209.50	108.00	0.00	130.00	0.00	187.50	C
223	102964	529.00	112.00	0.00	110.00	0.00	531.00	C
223	102991	660.00	163.50	0.00	110.00	53.50	660.00	C
223	103017	283.00	82.00	0.00	130.00	0.00	235.00	C
223	103038	105.50	116.00	0.00	110.00	0.00	111.50	C
223	103047	750.00	162.00	0.00	130.00	2.00	780.00	C
223	103084	109.50	145.50	0.00	130.00	0.00	125.00	C
223	103115	427.00	134.00	0.00	130.00	0.00	431.00	C
223	103122	745.00	108.00	0.00	130.00	0.00	723.00	C
223	103139	128.50	141.50	0.00	130.00	0.00	140.00	C
223	103147	660.00	126.00	0.00	110.00	16.00	660.00	C
223	103172	311.50	0.00	0.00	130.00	0.00	181.50	C
223	103180	487.50	112.00	40.00	110.00	0.00	529.50	C
223	103194	460.50	301.50	0.00	130.00	0.00	632.00	C
223	103218	734.00	102.00	0.00	130.00	0.00	706.00	C
223	103235	70.00	114.00	0.00	130.00	0.00	54.00	C
223	103272	68.00	26.00	16.00	110.00	0.00	0.00	C
223	103298	175.00	0.00	0.00	130.00	0.00	45.00	C
223	103314	750.00	188.00	0.00	130.00	28.00	780.00	C
223	103353	750.00	120.00	0.00	130.00	0.00	740.00	C
223	103382	480.00	0.00	0.00	110.00	0.00	370.00	C
223	103396	637.00	100.00	0.00	130.00	0.00	607.00	C
223	103404	649.50	122.00	0.00	110.00	1.50	660.00	C
223	103417	410.00	104.00	0.00	130.00	0.00	384.00	C
223	103443	593.50	128.00	0.00	130.00	0.00	591.50	C
223	103454	360.00	158.00	0.00	120.00	0.00	398.00	C
223	103470	507.50	146.00	0.00	130.00	0.00	523.50	C
223	103478	526.00	125.50	0.00	130.00	0.00	521.50	C
223	103503	660.00	119.50	0.00	110.00	9.50	660.00	C
223	103530	750.00	190.00	0.00	130.00	30.00	780.00	C
223	103555	447.00	134.00	0.00	110.00	0.00	471.00	C
223	103582	625.00	355.50	0.00	130.00	70.50	780.00	C
223	103605	480.00	158.00	0.00	120.00	38.00	480.00	C
223	103620	106.00	0.00	0.00	0.00	0.00	106.00	N
223	103643	150.50	123.00	0.00	130.00	0.00	143.50	C
223	103670	20.50	0.00	-4.00	0.00	0.00	16.50	N
223	103707	261.00	0.00	0.00	110.00	0.00	151.00	C
223	103748	652.00	135.00	0.00	130.00	0.00	657.00	C
223	103773	480.00	137.50	0.00	120.00	17.50	480.00	C
223	103780	83.00	0.00	0.00	0.00	0.00	83.00	N
223	103810	284.50	136.00	0.00	130.00	0.00	290.50	C
223	103815	152.00	158.00	0.00	110.00	0.00	200.00	C
223	103841	750.00	150.00	0.00	130.00	0.00	770.00	C
223	103871	81.00	126.00	0.00	130.00	0.00	77.00	C
223	103881	418.50	118.00	0.00	130.00	0.00	406.50	C
223	103920	636.50	128.00	0.00	110.00	0.00	654.50	C
223	103940	40.00	108.00	0.00	110.00	0.00	38.00	C
223	103973	643.00	136.00	0.00	110.00	9.00	660.00	C
223	103984	48.50	0.00	0.00	0.00	0.00	48.50	N
223	104019	220.00	111.50	0.00	130.00	0.00	201.50	C
223	104034	310.50	114.00	0.00	110.00	0.00	314.50	C
223	104054	635.00	144.00	0.00	130.00	0.00	649.00	C
223	104070	660.00	113.50	0.00	110.00	3.50	660.00	C
223	104086	570.50	149.00	0.00	130.00	0.00	589.50	C
223	104091	470.00	150.00	0.00	110.00	0.00	510.00	C
223	104130	750.00	183.50	0.00	130.00	23.50	780.00	C
223	104157	147.50	90.00	0.00	130.00	0.00	107.50	C
223	104195	116.50	0.00	0.00	0.00	0.00	116.50	N
223	104230	69.50	149.00	0.00	130.00	0.00	88.50	C
223	104252	750.00	158.00	0.00	130.00	0.00	778.00	C
223	104274	529.50	128.00	0.00	110.00	0.00	547.50	C
223	104289	110.00	60.00	40.00	130.00	0.00	80.00	C
223	104320	440.50	108.00	0.00	130.00	0.00	418.50	C
223	104336	566.00	136.00	0.00	110.00	0.00	592.00	C
223	104346	35.00	52.50	0.00	0.00	0.00	87.50	N
223	104383	660.00	134.00	0.00	110.00	24.00	660.00	C
223	104410	480.00	0.00	0.00	120.00	0.00	360.00	C
223	104438	664.00	142.00	0.00	130.00	0.00	676.00	C
223	104453	750.00	114.00	0.00	130.00	0.00	734.00	C
223	104474	400.00	144.00	0.00	130.00	0.00	414.00	C
223	104485	750.00	164.00	0.00	130.00	4.00	780.00	C
223	104499	40.00	0.00	0.00	0.00	0.00	40.00	N
223	104523	660.00	129.50	0.00	110.00	19.50	660.00	C
223	104558	507.50	148.00	0.00	130.00	0.00	525.50	C
223	104567	121.50	98.00	0.00	130.00	0.00	89.50	C
223	104584	114.50	94.00	0.00	130.00	0.00	78.50	C
223	104614	357.50	0.00	0.00	130.00	0.00	227.50	C
223	104643	660.00	174.00	0.00	110.00	64.00	660.00	C
223	104670	166.00	138.00	0.00	130.00	0.00	174.00	C
223	104683	750.00	150.00	0.00	130.00	0.00	770.00	C
223	104708	422.00	116.00	0.00	130.00	0.00	408.00	C
223	104714	621.00	133.50	0.00	130.00	0.00	624.50	C
223	104731	750.00	186.00	0.00	130.00	26.00	780.00	C
223	104749	179.00	0.00	0.00	110.00	0.00	69.00	C
223	104757	567.50	124.00	0.00	130.00	0.00	561.50	C
223	104789	75.00	104.00	0.00	130.00	0.00	49.00	C
223	104829	750.00	167.50	0.00	130.00	7.50	780.00	C
223	104832	79.00	92.00	0.00	130.00	0.00	41.00	C
223	104871	537.00	290.00	0.00	130.00	0.00	697.00	C
223	104882	293.00	80.50	0.00	110.00	0.00	263.50	C
223	104901	478.00	0.00	0.00	110.00	0.00	368.00	C
223	104920	96.50	0.00	0.00	0.00	0.00	96.50	N
223	104955	581.00	124.00	0.00	110.00	0.00	595.00	C
223	104975	262.00	118.00	0.00	130.00	0.00	250.00	C
223	104984	0.00	0.00	0.00	0.00	0.00	0.00	N
223	104995	501.00	114.00	0.00	110.00	0.00	505.00	C
223	105029	660.00	112.00	0.00	110.00	2.00	660.00	C
223	105045	57.50	54.00	0.00	0.00	0.00	111.50	N
223	105064	613.50	136.00	0.00	130.00	0.00	619.50	C
223	105088	115.00	138.00	0.00	120.00	0.00	133.00	C
223	105125	541.50	266.00	0.00	130.00	0.00	677.50	C
223	105147	665.00	341.50	0.00	130.00	96.50	780.00	C
223	105166	288.50	106.00	0.00	130.00	0.00	264.50	C
223	105175	173.00	104.50	0.00	110.00	0.00	167.50	C
223	105188	32.50	0.00	0.00	0.00	0.00	32.50	N
223	105209	88.00	110.50	0.00	110.00	0.00	88.50	C
223	105243	321.00	108.00	0.00	110.00	0.00	319.00	C
223	105265	660.00	162.00	0.00	110.00	52.00	660.00	C
223	105280	130.00	100.50	0.00	130.00	0.00	100.50	C
223	105286	359.50	103.00	0.00	110.00	0.00	352.50	C
223	105304	108.00	166.00	0.00	130.00	0.00	144.00	C
223	105327	113.50	133.00	0.00	130.00	0.00	116.50	C
223	105352	645.50	140.00	112.00	130.00	0.00	767.50	C
223	105372	702.50	150.00	0.00	130.00	0.00	722.50	C
223	105393	480.00	128.00	0.00	120.00	8.00	480.00	C
223	105420	472.00	94.00	0.00	110.00	0.00	456.00	C
223	105438	637.00	122.00	0.00	110.00	0.00	649.00	C
223	105458	454.50	129.50	0.00	110.00	0.00	474.00	C
223	105476	64.50	108.00	0.00	120.00	0.00	52.50	C
223	105509	152.50	116.00	0.00	110.00	0.00	158.50	C
223	105533	276.50	123.50	0.00	130.00	0.00	270.00	C
223	105544	443.00	133.00	0.00	130.00	0.00	446.00	C
223	105566	750.00	181.50	0.00	130.00	21.50	780.00	C
223	105604	453.50	130.00	0.00	110.00	0.00	473.50	C
223	105615	37.50	152.50	0.00	110.00	0.00	80.00	C
223	105644	750.00	162.00	0.00	130.00	2.00	780.00	C
223	105660	119.00	0.00	0.00	0.00	0.00	119.00	N
223	105685	180.00	134.00	0.00	110.00	0.00	204.00	C
223	105707	391.50	110.50	0.00	130.00	0.00	372.00	C
223	105747	22.00	0.00	0.00	0.00	0.00	22.00	N
223	105776	625.50	136.00	0.00	110.00	0.00	651.50	C
223	105814	183.00	125.00	0.00	130.00	0.00	178.00	C
223	105834	273.50	0.00	0.00	120.00	0.00	153.50	C
223	105859	750.00	196.00	0.00	130.00	36.00	780.00	C
223	105886	85.50	0.00	0.00	0.00	0.00	85.50	N
223	105923	232.00	0.00	0.00	110.00	0.00	122.00	C
223	105939	246.00	110.00	0.00	130.00	0.00	226.00	C
223	105949	660.00	130.00	0.00	110.00	20.00	660.00	C
223	105989	519.00	124.00	0.00	130.00	0.00	513.00	C
223	106028	594.50	110.00	0.00	110.00	0.00	594.50	C
223	106046	750.00	184.50	0.00	130.00	24.50	780.00	C
223	106083	699.00	114.00	0.00	130.00	0.00	683.00	C
223	106105	478.00	133.50	0.00	110.00	0.00	501.50	C
223	106123	625.00	304.00	0.00	130.00	19.00	780.00	C
223	106145	47.00	93.00	0.00	130.00	0.00	10.00	C
223	106166	750.00	170.00	0.00	130.00	10.00	780.00	C
223	106192	342.00	100.00	0.00	110.00	0.00	332.00	C
223	106223	303.50	84.00	0.00	110.00	0.00	277.50	C
223	106244	750.00	172.00	0.00	130.00	12.00	780.00	C
223	106262	413.00	125.50	0.00	110.00	0.00	428.50	C
223	106283	480.00	80.00	0.00	120.00	0.00	440.00	C
223	106289	594.50	122.50	0.00	130.00	0.00	587.00	C
223	106294	658.00	124.50	0.00	130.00	0.00	652.50	C
223	106298	660.00	174.00	0.00	110.00	64.00	660.00	C
223	106313	480.00	119.00	0.00	120.00	0.00	479.00	C
223	106323	750.00	118.00	38.00	130.00	0.00	776.00	C
223	106362	750.00	157.00	-8.00	130.00	0.00	769.00	C
223	106378	500.50	146.00	0.00	110.00	0.00	536.50	C
223	106411	309.00	144.00	0.00	130.00	0.00	323.00	C
223	106428	750.00	133.50	0.00	130.00	0.00	753.50	C
223	106431	366.00	128.00	0.00	110.00	0.00	384.00	C
223	106456	750.00	176.00	0.00	130.00	16.00	780.00	C
223	106488	480.00	178.00	0.00	120.00	58.00	480.00	C
223	106507	524.00	150.00	0.00	130.00	0.00	544.00	C
223	106516	116.50	0.00	0.00	0.00	0.00	116.50	N
223	106538	657.50	128.00	0.00	110.00	15.50	660.00	C
223	106552	655.00	134.00	0.00	130.00	0.00	659.00	C
223	106578	539.00	118.00	0.00	130.00	0.00	527.00	C
223	106587	3.50	0.00	0.00	0.00	0.00	3.50	N
223	106591	248.50	0.00	0.00	110.00	0.00	138.50	C
223	106608	742.50	122.00	0.00	130.00	0.00	734.50	C
223	106629	191.50	0.00	0.00	130.00	0.00	61.50	C
223	106659	425.50	146.00	0.00	110.00	0.00	461.50	C
223	106667	238.50	124.00	0.00	130.00	0.00	232.50	C
223	106672	211.50	100.00	0.00	130.00	0.00	181.50	C
223	106683	638.00	128.00	0.00	130.00	0.00	636.00	C
223	106715	219.50	143.00	0.00	130.00	0.00	232.50	C
223	106726	660.00	132.00	0.00	110.00	22.00	660.00	C
223	106738	344.00	64.50	0.00	110.00	0.00	298.50	C
223	106750	480.00	0.00	0.00	120.00	0.00	360.00	C
223	106775	301.00	114.00	0.00	130.00	0.00	285.00	C
223	106806	660.00	198.00	0.00	110.00	88.00	660.00	C
223	106834	660.00	140.50	0.00	110.00	30.50	660.00	C
223	106875	606.50	128.00	0.00	110.00	0.00	624.50	C
223	106886	367.50	104.00	0.00	130.00	0.00	341.50	C
223	106919	750.00	185.00	0.00	130.00	25.00	780.00	C
223	106953	625.00	369.50	0.00	130.00	84.50	780.00	C
223	106962	434.00	152.00	0.00	110.00	0.00	476.00	C
223	106990	117.00	0.00	0.00	0.00	0.00	117.00	N
223	107009	388.50	118.00	0.00	120.00	0.00	386.50	C
223	107037	530.00	138.00	0.00	130.00	0.00	538.00	C
223	107041	451.50	126.00	0.00	130.00	0.00	447.50	C
223	107050	7.00	0.00	0.00	0.00	0.00	7.00	N
223	107076	122.00	0.00	0.00	110.00	0.00	12.00	C
223	107086	750.00	166.00	0.00	130.00	6.00	780.00	C
223	107107	389.00	96.00	0.00	130.00	0.00	355.00	C
223	107135	25.50	0.00	0.00	0.00	0.00	25.50	N
223	107138	359.00	0.00	0.00	120.00	0.00	239.00	C
223	107153	31.00	38.00	0.00	0.00	0.00	69.00	N
223	107174	653.00	112.00	0.00	130.00	0.00	635.00	C
223	107206	388.50	115.50	0.00	130.00	0.00	374.00	C
223	107228	538.50	138.00	0.00	110.00	0.00	566.50	C
223	107267	64.50	26.00	0.00	0.00	0.00	90.50	N
223	107295	82.00	133.50	0.00	130.00	0.00	85.50	C
223	107314	439.00	102.00	0.00	130.00	0.00	411.00	C
223	107325	274.00	155.50	0.00	130.00	0.00	299.50	C
223	107363	660.00	108.00	0.00	110.00	0.00	658.00	C
223	107391	750.00	184.00	0.00	130.00	24.00	780.00	C
223	107419	483.00	96.00	0.00	130.00	0.00	449.00	C
223	107444	750.00	172.00	0.00	130.00	12.00	780.00	C
223	107463	750.00	185.00	0.00	130.00	25.00	780.00	C
223	107499	578.00	152.00	0.00	110.00	0.00	620.00	C
223	107536	14.00	108.00	0.00	0.00	0.00	122.00	N
223	107554	449.50	0.00	0.00	130.00	0.00	319.50	C
223	107589	64.00	0.00	0.00	0.00	0.00	64.00	N
223	107623	750.00	168.00	0.00	130.00	8.00	780.00	C
223	107661	655.50	117.00	0.00	110.00	2.50	660.00	C
223	107680	349.50	145.50	0.00	130.00	0.00	365.00	C
223	107709	660.00	182.00	0.00	110.00	72.00	660.00	C
223	107740	660.00	120.00	0.00	110.00	10.00	660.00	C
223	107757	277.00	99.50	0.00	130.00	0.00	246.50	C
223	107761	13.50	84.00	0.00	0.00	0.00	97.50	N
223	107799	354.50	124.00	0.00	130.00	0.00	348.50	C
223	107824	260.50	118.00	0.00	110.00	0.00	268.50	C
223	107838	344.50	144.00	0.00	130.00	0.00	358.50	C
223	107856	200.00	140.00	0.00	110.00	0.00	230.00	C
223	107869	349.00	0.00	0.00	130.00	0.00	219.00	C
223	107881	258.00	116.00	0.00	130.00	0.00	244.00	C
223	107893	248.50	168.00	0.00	110.00	0.00	306.50	C
223	107918	350.00	90.00	0.00	110.00	0.00	330.00	C
223	107938	255.00	86.00	0.00	130.00	0.00	211.00	C
223	107972	335.00	0.00	0.00	120.00	0.00	215.00	C
223	107977	518.50	157.50	0.00	130.00	0.00	546.00	C
223	108007	364.00	124.00	0.00	110.00	0.00	378.00	C
223	108044	469.00	176.00	0.00	130.00	0.00	515.00	C
223	108071	231.00	132.00	0.00	130.00	0.00	233.00	C
223	108085	352.00	0.00	0.00	120.00	0.00	232.00	C
223	108093	445.00	178.00	0.00	130.00	0.00	493.00	C
223	108121	96.50	0.00	0.00	0.00	0.00	96.50	N
223	108133	360.00	134.00	0.00	110.00	0.00	384.00	C
223	108164	333.50	125.50	0.00	110.00	0.00	349.00	C
223	108188	202.00	98.00	0.00	130.00	0.00	170.00	C
223	108206	321.50	140.00	0.00	130.00	0.00	331.50	C
223	108209	238.00	67.50	0.00	110.00	0.00	195.50	C
223	108244	177.00	140.00	0.00	130.00	0.00	187.00	C
223	108254	306.00	187.00	0.00	130.00	0.00	363.00	C
223	108287	243.00	136.00	0.00	130.00	0.00	249.00	C
223	108298	216.00	110.00	0.00	110.00	0.00	216.00	C
223	108331	281.00	138.00	0.00	130.00	0.00	289.00	C
223	108346	262.00	129.00	0.00	130.00	0.00	261.00	C
223	108367	218.00	150.00	0.00	110.00	0.00	258.00	C
223	108389	172.00	182.00	0.00	110.00	0.00	244.00	C
223	108405	244.00	126.00	0.00	130.00	0.00	240.00	C
223	108413	145.00	117.00	0.00	110.00	0.00	152.00	C
223	108438	76.00	149.00	0.00	0.00	0.00	225.00	N
223	108456	0.00	146.00	0.00	0.00	0.00	146.00	N
223	108480	134.00	172.00	0.00	130.00	0.00	176.00	C
223	108484	126.50	132.00	0.00	110.00	0.00	148.50	C
223	108512	100.00	140.00	0.00	0.00	0.00	240.00	N
223	108592	0.00	102.00	0.00	0.00	0.00	102.00	N
223	108613	0.00	86.00	0.00	0.00	0.00	86.00	N
224	100444	86.50	0.00	0.00	0.00	0.00	86.50	N
224	100466	606.50	0.00	0.00	130.00	0.00	476.50	C
224	100475	660.00	164.00	0.00	110.00	54.00	660.00	C
224	100478	660.00	158.00	0.00	110.00	48.00	660.00	C
224	100514	352.50	107.00	0.00	110.00	0.00	349.50	C
224	100546	275.50	120.00	16.00	130.00	0.00	281.50	C
224	100549	660.00	110.00	20.00	110.00	20.00	660.00	C
224	100572	612.00	92.00	0.00	130.00	0.00	574.00	C
224	100576	581.00	111.00	0.00	130.00	0.00	562.00	C
224	100604	318.00	120.00	0.00	110.00	0.00	328.00	C
224	100643	122.50	0.00	0.00	0.00	0.00	122.50	N
224	100668	79.00	125.50	0.00	130.00	0.00	74.50	C
224	100691	407.00	58.00	0.00	110.00	0.00	355.00	C
224	100698	373.00	114.50	0.00	130.00	0.00	357.50	C
224	100709	348.50	148.00	0.00	130.00	0.00	366.50	C
224	100748	620.00	114.00	0.00	130.00	0.00	604.00	C
224	100763	597.00	0.00	0.00	130.00	0.00	467.00	C
224	100786	121.50	86.00	0.00	130.00	0.00	77.50	C
224	100805	163.50	0.00	0.00	130.00	0.00	33.50	C
224	100844	321.50	0.00	0.00	130.00	0.00	191.50	C
224	100862	289.50	0.00	0.00	130.00	0.00	159.50	C
224	100897	448.00	112.00	0.00	110.00	0.00	450.00	C
224	100934	465.50	90.00	0.00	130.00	0.00	425.50	C
224	100953	81.00	81.00	0.00	110.00	0.00	52.00	C
224	100992	99.00	117.00	0.00	130.00	0.00	86.00	C
224	101015	136.50	84.00	0.00	110.00	0.00	110.50	C
224	101032	566.50	102.00	0.00	130.00	0.00	538.50	C
224	101073	475.50	116.00	0.00	130.00	0.00	461.50	C
224	101100	660.00	124.00	0.00	110.00	14.00	660.00	C
224	101131	595.00	126.50	0.00	110.00	0.00	611.50	C
224	101151	302.00	0.00	0.00	130.00	0.00	172.00	C
224	101173	704.50	90.00	0.00	130.00	0.00	664.50	C
224	101182	480.00	96.00	0.00	120.00	0.00	456.00	C
224	101218	466.00	174.00	0.00	130.00	0.00	510.00	C
224	101259	416.50	0.00	0.00	130.00	0.00	286.50	C
224	101285	660.00	96.00	0.00	110.00	0.00	646.00	C
224	101314	376.50	100.00	0.00	130.00	0.00	346.50	C
224	101346	780.00	150.00	0.00	130.00	20.00	780.00	C
224	101374	422.00	124.00	0.00	130.00	0.00	416.00	C
224	101387	264.50	96.00	40.00	130.00	0.00	270.50	C
224	101391	51.00	58.00	0.00	0.00	0.00	109.00	N
224	101423	611.00	98.50	0.00	110.00	0.00	599.50	C
224	101432	445.00	146.00	0.00	110.00	0.00	481.00	C
224	101446	756.00	61.00	0.00	130.00	0.00	687.00	C
224	101486	691.50	102.00	0.00	130.00	0.00	663.50	C
224	101490	736.00	119.00	0.00	130.00	0.00	725.00	C
224	101510	660.00	155.50	0.00	110.00	45.50	660.00	C
224	101528	338.50	93.00	0.00	130.00	0.00	301.50	C
224	101548	660.00	0.00	0.00	110.00	0.00	550.00	C
224	101557	472.00	106.00	0.00	120.00	0.00	458.00	C
224	101579	368.50	98.00	0.00	130.00	0.00	336.50	C
224	101603	404.50	102.00	0.00	110.00	0.00	396.50	C
224	101618	780.00	137.00	0.00	130.00	7.00	780.00	C
224	101653	752.00	94.00	0.00	130.00	0.00	716.00	C
224	101659	366.50	104.00	0.00	110.00	0.00	360.50	C
224	101663	144.00	106.00	0.00	110.00	0.00	140.00	C
224	101670	776.00	162.00	0.00	130.00	28.00	780.00	C
224	101685	50.50	0.00	0.00	0.00	0.00	50.50	N
224	101712	660.00	150.00	-4.00	110.00	36.00	660.00	C
224	101749	550.50	117.50	0.00	130.00	0.00	538.00	C
224	101780	780.00	150.50	0.00	130.00	20.50	780.00	C
224	101784	43.50	124.00	0.00	120.00	0.00	47.50	C
224	101796	409.00	108.00	0.00	130.00	0.00	387.00	C
224	101830	25.00	0.00	0.00	0.00	0.00	25.00	N
224	101838	552.00	122.00	0.00	110.00	0.00	564.00	C
224	101871	140.50	0.00	0.00	110.00	0.00	30.50	C
224	101883	41.00	0.00	0.00	0.00	0.00	41.00	N
224	101886	201.00	80.50	0.00	110.00	0.00	171.50	C
224	101897	559.50	0.00	0.00	130.00	0.00	429.50	C
224	101938	715.00	140.00	0.00	130.00	0.00	725.00	C
224	101971	391.00	98.00	0.00	130.00	0.00	359.00	C
224	102001	123.50	84.00	0.00	130.00	0.00	77.50	C
224	102026	509.50	102.00	0.00	110.00	0.00	501.50	C
224	102054	574.50	73.00	40.00	130.00	0.00	557.50	C
224	102082	223.50	132.00	0.00	130.00	0.00	225.50	C
224	102098	352.00	160.00	0.00	120.00	0.00	392.00	C
224	102133	593.50	122.00	0.00	110.00	0.00	605.50	C
224	102160	732.50	116.00	0.00	130.00	0.00	718.50	C
224	102192	780.00	144.00	0.00	130.00	14.00	780.00	C
224	102203	330.00	77.50	0.00	110.00	0.00	297.50	C
224	102216	521.00	110.00	0.00	130.00	0.00	501.00	C
224	102234	780.00	150.00	0.00	130.00	20.00	780.00	C
224	102261	22.00	0.00	0.00	0.00	0.00	22.00	N
224	102291	170.00	0.00	0.00	110.00	0.00	60.00	C
224	102312	176.00	124.00	0.00	130.00	0.00	170.00	C
224	102325	547.50	116.00	0.00	130.00	0.00	533.50	C
224	102362	652.00	110.00	0.00	130.00	0.00	632.00	C
224	102382	780.00	134.00	0.00	130.00	4.00	780.00	C
224	102402	318.00	121.00	0.00	130.00	0.00	309.00	C
224	102434	96.50	0.00	0.00	0.00	0.00	96.50	N
224	102441	165.00	103.50	0.00	110.00	0.00	158.50	C
224	102469	59.50	0.00	0.00	0.00	0.00	59.50	N
224	102500	358.50	0.00	0.00	130.00	0.00	228.50	C
224	102516	660.00	121.50	0.00	110.00	11.50	660.00	C
224	102536	325.00	124.00	0.00	130.00	0.00	319.00	C
224	102541	287.50	112.00	0.00	130.00	0.00	269.50	C
224	102577	169.00	105.50	0.00	130.00	0.00	144.50	C
224	102612	33.50	34.00	0.00	0.00	0.00	67.50	N
224	102642	186.00	114.50	0.00	130.00	0.00	170.50	C
224	102682	223.50	122.00	0.00	130.00	0.00	215.50	C
224	102706	72.50	110.00	0.00	110.00	0.00	72.50	C
224	102711	222.00	134.00	0.00	130.00	0.00	226.00	C
224	102749	545.50	118.00	0.00	130.00	0.00	533.50	C
224	102770	660.00	112.00	0.00	110.00	2.00	660.00	C
224	102800	112.00	192.00	0.00	130.00	0.00	174.00	C
224	102803	780.00	144.00	0.00	130.00	14.00	780.00	C
224	102837	507.50	98.00	0.00	110.00	0.00	495.50	C
224	102876	433.50	0.00	0.00	130.00	0.00	303.50	C
224	102909	198.50	90.00	0.00	130.00	0.00	158.50	C
224	102950	413.50	115.50	0.00	110.00	0.00	419.00	C
224	102953	187.50	0.00	0.00	130.00	0.00	57.50	C
224	102964	531.00	110.00	0.00	110.00	0.00	531.00	C
224	102991	660.00	138.00	0.00	110.00	28.00	660.00	C
224	103017	235.00	55.00	0.00	130.00	0.00	160.00	C
224	103038	111.50	122.00	0.00	110.00	0.00	123.50	C
224	103047	780.00	154.00	0.00	130.00	24.00	780.00	C
224	103084	125.00	124.00	0.00	130.00	0.00	119.00	C
224	103115	431.00	94.50	0.00	130.00	0.00	395.50	C
224	103122	723.00	100.00	0.00	130.00	0.00	693.00	C
224	103139	140.00	118.00	0.00	130.00	0.00	128.00	C
224	103147	660.00	116.00	0.00	110.00	6.00	660.00	C
224	103172	181.50	0.00	0.00	130.00	0.00	51.50	C
224	103180	529.50	118.00	0.00	110.00	0.00	537.50	C
224	103194	632.00	114.00	0.00	130.00	0.00	616.00	C
224	103218	706.00	104.00	0.00	130.00	0.00	680.00	C
224	103235	54.00	109.00	0.00	130.00	0.00	33.00	C
224	103272	0.00	0.00	0.00	0.00	0.00	0.00	N
224	103298	45.00	172.50	0.00	130.00	0.00	87.50	C
224	103314	780.00	154.00	0.00	130.00	24.00	780.00	C
224	103353	740.00	124.00	0.00	130.00	0.00	734.00	C
224	103382	370.00	102.00	0.00	110.00	0.00	362.00	C
224	103396	607.00	94.00	0.00	130.00	0.00	571.00	C
224	103404	660.00	110.00	0.00	110.00	0.00	660.00	C
224	103417	384.00	104.00	0.00	130.00	0.00	358.00	C
224	103443	591.50	112.00	0.00	130.00	0.00	573.50	C
224	103454	398.00	124.00	10.00	120.00	0.00	412.00	C
224	103470	523.50	0.00	0.00	130.00	0.00	393.50	C
224	103478	521.50	100.00	0.00	130.00	0.00	491.50	C
224	103503	660.00	96.50	12.00	110.00	0.00	658.50	C
224	103530	780.00	156.00	0.00	130.00	26.00	780.00	C
224	103555	471.00	86.50	0.00	110.00	0.00	447.50	C
224	103582	780.00	143.50	0.00	130.00	13.50	780.00	C
224	103605	480.00	155.00	0.00	120.00	35.00	480.00	C
224	103620	106.00	0.00	0.00	0.00	0.00	106.00	N
224	103643	143.50	90.00	0.00	130.00	0.00	103.50	C
224	103670	16.50	0.00	0.00	0.00	0.00	16.50	N
224	103707	151.00	0.00	0.00	110.00	0.00	41.00	C
224	103748	657.00	115.00	0.00	130.00	0.00	642.00	C
224	103773	480.00	114.00	0.00	120.00	0.00	474.00	C
224	103780	83.00	118.00	0.00	110.00	0.00	91.00	C
224	103810	290.50	106.00	0.00	130.00	0.00	266.50	C
224	103815	200.00	0.00	0.00	110.00	0.00	90.00	C
224	103841	770.00	0.00	0.00	130.00	0.00	640.00	C
224	103871	77.00	112.50	0.00	130.00	0.00	59.50	C
224	103881	406.50	105.00	0.00	130.00	0.00	381.50	C
224	103920	654.50	0.00	0.00	110.00	0.00	544.50	C
224	103940	38.00	92.00	0.00	110.00	0.00	20.00	C
224	103973	660.00	108.00	0.00	110.00	0.00	658.00	C
224	103984	48.50	0.00	0.00	0.00	0.00	48.50	N
224	104019	201.50	106.00	0.00	130.00	0.00	177.50	C
224	104034	314.50	130.00	0.00	110.00	0.00	334.50	C
224	104054	649.00	108.00	0.00	130.00	0.00	627.00	C
224	104070	660.00	134.00	0.00	110.00	24.00	660.00	C
224	104086	589.50	0.00	0.00	130.00	0.00	459.50	C
224	104091	510.00	123.00	0.00	110.00	0.00	523.00	C
224	104130	780.00	138.00	0.00	130.00	8.00	780.00	C
224	104157	107.50	94.00	0.00	130.00	0.00	71.50	C
224	104195	116.50	114.00	0.00	130.00	0.00	100.50	C
224	104230	88.50	120.00	0.00	130.00	0.00	78.50	C
224	104252	778.00	156.00	0.00	130.00	24.00	780.00	C
224	104274	547.50	97.00	0.00	110.00	0.00	534.50	C
224	104289	80.00	81.00	0.00	130.00	0.00	31.00	C
224	104320	418.50	110.00	-8.00	130.00	0.00	390.50	C
224	104336	592.00	116.00	0.00	110.00	0.00	598.00	C
224	104346	87.50	0.00	0.00	0.00	0.00	87.50	N
224	104383	660.00	122.00	0.00	110.00	12.00	660.00	C
224	104410	360.00	328.00	0.00	120.00	88.00	480.00	C
224	104438	676.00	110.50	0.00	130.00	0.00	656.50	C
224	104453	734.00	84.00	0.00	130.00	0.00	688.00	C
224	104474	414.00	68.00	0.00	130.00	0.00	352.00	C
224	104485	780.00	160.50	0.00	130.00	30.50	780.00	C
224	104499	40.00	77.00	0.00	0.00	0.00	117.00	N
224	104523	660.00	106.00	0.00	110.00	0.00	656.00	C
224	104558	525.50	0.00	0.00	130.00	0.00	395.50	C
224	104567	89.50	110.00	0.00	130.00	0.00	69.50	C
224	104584	78.50	0.00	0.00	0.00	0.00	78.50	N
224	104614	227.50	0.00	0.00	130.00	0.00	97.50	C
224	104643	660.00	144.50	0.00	110.00	34.50	660.00	C
224	104670	174.00	0.00	0.00	130.00	0.00	44.00	C
224	104683	770.00	102.00	0.00	130.00	0.00	742.00	C
224	104708	408.00	98.00	0.00	130.00	0.00	376.00	C
224	104714	624.50	96.00	0.00	130.00	0.00	590.50	C
224	104731	780.00	154.00	0.00	130.00	24.00	780.00	C
224	104749	69.00	0.00	0.00	0.00	0.00	69.00	N
224	104757	561.50	135.50	0.00	130.00	0.00	567.00	C
224	104789	49.00	0.00	0.00	0.00	0.00	49.00	N
224	104829	780.00	176.00	0.00	130.00	46.00	780.00	C
224	104832	41.00	96.00	0.00	130.00	0.00	7.00	C
224	104871	697.00	128.00	0.00	130.00	0.00	695.00	C
224	104882	263.50	124.00	0.00	110.00	0.00	277.50	C
224	104901	368.00	0.00	0.00	110.00	0.00	258.00	C
224	104920	96.50	139.50	0.00	110.00	0.00	126.00	C
224	104955	595.00	113.00	0.00	110.00	0.00	598.00	C
224	104975	250.00	98.00	0.00	130.00	0.00	218.00	C
224	104984	0.00	0.00	0.00	0.00	0.00	0.00	N
224	104995	505.00	119.00	0.00	110.00	0.00	514.00	C
224	105029	660.00	110.00	0.00	110.00	0.00	660.00	C
224	105045	111.50	0.00	0.00	0.00	0.00	111.50	N
224	105064	619.50	110.00	0.00	130.00	0.00	599.50	C
224	105088	133.00	84.50	0.00	120.00	0.00	97.50	C
224	105125	677.50	114.00	0.00	130.00	0.00	661.50	C
224	105147	780.00	159.50	0.00	130.00	29.50	780.00	C
224	105166	264.50	60.00	0.00	130.00	0.00	194.50	C
224	105175	167.50	100.00	0.00	110.00	0.00	157.50	C
224	105188	32.50	0.00	0.00	0.00	0.00	32.50	N
224	105209	88.50	94.50	0.00	110.00	0.00	73.00	C
224	105243	319.00	114.00	0.00	110.00	0.00	323.00	C
224	105265	660.00	148.00	0.00	110.00	38.00	660.00	C
224	105280	100.50	104.50	0.00	130.00	0.00	75.00	C
224	105286	352.50	116.00	0.00	110.00	0.00	358.50	C
224	105304	144.00	98.00	0.00	130.00	0.00	112.00	C
224	105327	116.50	0.00	0.00	0.00	0.00	116.50	N
224	105352	767.50	120.00	0.00	130.00	0.00	757.50	C
224	105372	722.50	108.00	0.00	130.00	0.00	700.50	C
224	105393	480.00	120.00	0.00	120.00	0.00	480.00	C
224	105420	456.00	112.00	0.00	110.00	0.00	458.00	C
224	105438	649.00	118.00	0.00	110.00	0.00	657.00	C
224	105458	474.00	120.00	0.00	110.00	0.00	484.00	C
224	105476	52.50	65.50	0.00	0.00	0.00	118.00	N
224	105509	158.50	82.00	0.00	110.00	0.00	130.50	C
224	105533	270.00	115.00	0.00	130.00	0.00	255.00	C
224	105544	446.00	116.00	0.00	130.00	0.00	432.00	C
224	105566	780.00	154.00	0.00	130.00	24.00	780.00	C
224	105604	473.50	102.00	0.00	110.00	0.00	465.50	C
224	105615	80.00	120.00	0.00	110.00	0.00	90.00	C
224	105644	780.00	0.00	0.00	130.00	0.00	650.00	C
224	105660	119.00	0.00	0.00	0.00	0.00	119.00	N
224	105685	204.00	54.00	0.00	110.00	0.00	148.00	C
224	105707	372.00	110.00	0.00	130.00	0.00	352.00	C
224	105747	22.00	90.00	0.00	110.00	0.00	2.00	C
224	105776	651.50	85.00	0.00	110.00	0.00	626.50	C
224	105814	178.00	96.00	0.00	130.00	0.00	144.00	C
224	105834	153.50	126.00	0.00	120.00	0.00	159.50	C
224	105859	780.00	85.00	0.00	130.00	0.00	735.00	C
224	105886	85.50	0.00	0.00	0.00	0.00	85.50	N
224	105923	122.00	0.00	0.00	110.00	0.00	12.00	C
224	105939	226.00	97.00	0.00	130.00	0.00	193.00	C
224	105949	660.00	94.00	0.00	110.00	0.00	644.00	C
224	105989	513.00	96.00	0.00	130.00	0.00	479.00	C
224	106028	594.50	103.00	0.00	110.00	0.00	587.50	C
224	106046	780.00	168.00	0.00	130.00	38.00	780.00	C
224	106083	683.00	0.00	0.00	130.00	0.00	553.00	C
224	106105	501.50	88.00	0.00	110.00	0.00	479.50	C
224	106123	780.00	102.50	0.00	130.00	0.00	752.50	C
224	106145	10.00	84.00	0.00	0.00	0.00	94.00	N
224	106166	780.00	0.00	0.00	130.00	0.00	650.00	C
224	106192	332.00	114.00	0.00	110.00	0.00	336.00	C
224	106223	277.50	86.00	0.00	110.00	0.00	253.50	C
224	106244	780.00	0.00	0.00	130.00	0.00	650.00	C
224	106262	428.50	118.50	0.00	110.00	0.00	437.00	C
224	106283	440.00	150.50	0.00	120.00	0.00	470.50	C
224	106289	587.00	98.00	0.00	130.00	0.00	555.00	C
224	106294	652.50	132.00	0.00	130.00	0.00	654.50	C
224	106298	660.00	134.00	0.00	110.00	24.00	660.00	C
224	106313	479.00	100.00	0.00	120.00	0.00	459.00	C
224	106323	776.00	88.00	0.00	130.00	0.00	734.00	C
224	106362	769.00	176.00	0.00	130.00	35.00	780.00	C
224	106378	536.50	110.00	0.00	110.00	0.00	536.50	C
224	106411	323.00	0.00	0.00	130.00	0.00	193.00	C
224	106428	753.50	98.50	0.00	130.00	0.00	722.00	C
224	106431	384.00	88.00	0.00	110.00	0.00	362.00	C
224	106456	780.00	146.00	0.00	130.00	16.00	780.00	C
224	106488	480.00	146.00	0.00	120.00	26.00	480.00	C
224	106507	544.00	115.50	0.00	130.00	0.00	529.50	C
224	106516	116.50	0.00	0.00	0.00	0.00	116.50	N
224	106538	660.00	81.00	0.00	110.00	0.00	631.00	C
224	106552	659.00	46.00	0.00	130.00	0.00	575.00	C
224	106578	527.00	112.00	0.00	130.00	0.00	509.00	C
224	106587	3.50	36.00	0.00	0.00	0.00	39.50	N
224	106591	138.50	34.50	0.00	110.00	0.00	63.00	C
224	106608	734.50	112.50	0.00	130.00	0.00	717.00	C
224	106629	61.50	105.00	0.00	130.00	0.00	36.50	C
224	106659	461.50	88.00	0.00	110.00	0.00	439.50	C
224	106667	232.50	18.00	0.00	130.00	0.00	120.50	C
224	106672	181.50	72.50	0.00	130.00	0.00	124.00	C
224	106683	636.00	94.00	40.00	130.00	0.00	640.00	C
224	106715	232.50	104.00	0.00	130.00	0.00	206.50	C
224	106726	660.00	110.00	0.00	110.00	0.00	660.00	C
224	106738	298.50	71.50	0.00	110.00	0.00	260.00	C
224	106750	360.00	234.00	0.00	120.00	0.00	474.00	C
224	106775	285.00	102.00	0.00	130.00	0.00	257.00	C
224	106806	660.00	147.00	0.00	110.00	37.00	660.00	C
224	106834	660.00	107.00	0.00	110.00	0.00	657.00	C
224	106875	624.50	102.00	0.00	110.00	0.00	616.50	C
224	106886	341.50	115.00	0.00	130.00	0.00	326.50	C
224	106919	780.00	152.00	0.00	130.00	22.00	780.00	C
224	106953	780.00	155.00	0.00	130.00	25.00	780.00	C
224	106962	476.00	118.50	0.00	110.00	0.00	484.50	C
224	106990	117.00	28.00	0.00	130.00	0.00	15.00	C
224	107009	386.50	122.50	0.00	120.00	0.00	389.00	C
224	107037	538.00	116.00	0.00	130.00	0.00	524.00	C
224	107041	447.50	104.00	0.00	130.00	0.00	421.50	C
224	107050	7.00	81.50	0.00	0.00	0.00	88.50	N
224	107076	12.00	86.00	0.00	0.00	0.00	98.00	N
224	107086	780.00	0.00	0.00	130.00	0.00	650.00	C
224	107107	355.00	98.00	0.00	130.00	0.00	323.00	C
224	107135	25.50	0.00	0.00	0.00	0.00	25.50	N
224	107138	239.00	230.50	0.00	120.00	0.00	349.50	C
224	107153	69.00	0.00	0.00	0.00	0.00	69.00	N
224	107174	635.00	0.00	0.00	130.00	0.00	505.00	C
224	107206	374.00	114.00	0.00	130.00	0.00	358.00	C
224	107228	566.50	118.00	0.00	110.00	0.00	574.50	C
224	107267	90.50	84.00	0.00	120.00	0.00	54.50	C
224	107295	85.50	0.00	0.00	0.00	0.00	85.50	N
224	107314	411.00	113.00	0.00	130.00	0.00	394.00	C
224	107325	299.50	95.00	0.00	130.00	0.00	264.50	C
224	107363	658.00	100.00	0.00	110.00	0.00	648.00	C
224	107391	780.00	152.50	0.00	130.00	22.50	780.00	C
224	107419	449.00	138.00	0.00	130.00	0.00	457.00	C
224	107444	780.00	162.00	0.00	130.00	32.00	780.00	C
224	107463	780.00	158.00	0.00	130.00	28.00	780.00	C
224	107499	620.00	131.00	0.00	110.00	0.00	641.00	C
224	107536	122.00	89.00	0.00	130.00	0.00	81.00	C
224	107554	319.50	0.00	0.00	130.00	0.00	189.50	C
224	107589	64.00	0.00	0.00	0.00	0.00	64.00	N
224	107623	780.00	167.00	0.00	130.00	37.00	780.00	C
224	107661	660.00	104.00	0.00	110.00	0.00	654.00	C
224	107680	365.00	0.00	0.00	130.00	0.00	235.00	C
224	107709	660.00	140.00	0.00	110.00	30.00	660.00	C
224	107740	660.00	116.00	0.00	110.00	6.00	660.00	C
224	107757	246.50	0.00	0.00	130.00	0.00	116.50	C
224	107761	97.50	112.50	0.00	110.00	0.00	100.00	C
224	107799	348.50	114.00	0.00	130.00	0.00	332.50	C
224	107824	268.50	150.00	0.00	110.00	0.00	308.50	C
224	107838	358.50	111.00	0.00	130.00	0.00	339.50	C
224	107856	230.00	82.50	0.00	110.00	0.00	202.50	C
224	107869	219.00	91.50	0.00	130.00	0.00	180.50	C
224	107881	244.00	124.00	0.00	130.00	0.00	238.00	C
224	107893	306.50	106.00	0.00	110.00	0.00	302.50	C
224	107918	330.00	92.00	0.00	110.00	0.00	312.00	C
224	107938	211.00	0.00	0.00	130.00	0.00	81.00	C
224	107972	215.00	192.50	0.00	120.00	0.00	287.50	C
224	107977	546.00	79.00	0.00	130.00	0.00	495.00	C
224	108007	378.00	74.00	0.00	110.00	0.00	342.00	C
224	108044	515.00	147.50	0.00	130.00	0.00	532.50	C
224	108071	233.00	98.50	0.00	130.00	0.00	201.50	C
224	108085	232.00	310.50	0.00	120.00	0.00	422.50	C
224	108093	493.00	0.00	0.00	130.00	0.00	363.00	C
224	108121	96.50	32.00	0.00	0.00	0.00	128.50	N
224	108133	384.00	116.00	0.00	110.00	0.00	390.00	C
224	108164	349.00	102.00	0.00	110.00	0.00	341.00	C
224	108188	170.00	113.50	0.00	130.00	0.00	153.50	C
224	108206	331.50	96.00	0.00	130.00	0.00	297.50	C
224	108209	195.50	0.00	0.00	110.00	0.00	85.50	C
224	108244	187.00	124.00	0.00	130.00	0.00	181.00	C
224	108254	363.00	162.00	0.00	130.00	0.00	395.00	C
224	108287	249.00	0.00	0.00	130.00	0.00	119.00	C
224	108298	216.00	122.00	0.00	110.00	0.00	228.00	C
224	108331	289.00	0.00	0.00	130.00	0.00	159.00	C
224	108346	261.00	124.00	0.00	130.00	0.00	255.00	C
224	108367	258.00	114.00	0.00	110.00	0.00	262.00	C
224	108389	244.00	146.00	0.00	110.00	0.00	280.00	C
224	108405	240.00	120.00	0.00	130.00	0.00	230.00	C
224	108413	152.00	130.00	0.00	110.00	0.00	172.00	C
224	108438	225.00	54.00	0.00	0.00	0.00	279.00	N
224	108456	146.00	0.00	0.00	0.00	0.00	146.00	N
224	108480	176.00	158.00	0.00	130.00	0.00	204.00	C
224	108484	148.50	95.00	0.00	110.00	0.00	133.50	C
224	108512	240.00	66.00	0.00	110.00	0.00	196.00	C
224	108592	102.00	94.00	0.00	0.00	0.00	196.00	N
224	108613	86.00	142.00	0.00	0.00	0.00	228.00	N
224	108635	0.00	127.50	0.00	0.00	0.00	127.50	N
224	108672	0.00	80.00	0.00	0.00	0.00	80.00	N
224	108689	0.00	86.00	0.00	0.00	0.00	86.00	N
224	108708	0.00	70.50	0.00	0.00	0.00	70.50	N
225	100444	86.50	44.00	0.00	110.00	0.00	20.50	C
225	100466	476.50	234.00	0.00	130.00	0.00	580.50	C
225	100475	660.00	150.00	0.00	110.00	40.00	660.00	C
225	100478	660.00	161.00	0.00	110.00	51.00	660.00	C
225	100514	349.50	120.00	0.00	110.00	0.00	359.50	C
225	100546	281.50	138.00	0.00	130.00	0.00	289.50	C
225	100549	660.00	130.00	0.00	110.00	20.00	660.00	C
225	100572	574.00	128.00	0.00	130.00	0.00	572.00	C
225	100576	562.00	110.00	0.00	130.00	0.00	542.00	C
225	100604	328.00	103.00	0.00	110.00	0.00	321.00	C
225	100643	122.50	237.00	0.00	130.00	0.00	229.50	C
225	100668	74.50	110.00	0.00	130.00	0.00	54.50	C
225	100691	355.00	59.50	0.00	110.00	0.00	304.50	C
225	100698	357.50	112.00	0.00	130.00	0.00	339.50	C
225	100709	366.50	120.00	0.00	130.00	0.00	356.50	C
225	100748	604.00	120.00	0.00	130.00	0.00	594.00	C
225	100763	467.00	211.00	0.00	130.00	0.00	548.00	C
225	100786	77.50	88.50	0.00	130.00	0.00	36.00	C
225	100805	33.50	188.50	0.00	130.00	0.00	92.00	C
225	100844	191.50	0.00	0.00	130.00	0.00	61.50	C
225	100862	159.50	246.00	0.00	130.00	0.00	275.50	C
225	100897	450.00	94.00	0.00	110.00	0.00	434.00	C
225	100934	425.50	0.00	0.00	130.00	0.00	295.50	C
225	100953	52.00	124.00	0.00	110.00	0.00	66.00	C
225	100992	86.00	52.00	0.00	130.00	0.00	8.00	C
225	101015	110.50	106.00	0.00	110.00	0.00	106.50	C
225	101032	538.50	100.00	0.00	130.00	0.00	508.50	C
225	101073	461.50	102.00	0.00	130.00	0.00	433.50	C
225	101100	660.00	100.00	0.00	110.00	0.00	650.00	C
225	101131	611.50	102.00	0.00	110.00	0.00	603.50	C
225	101151	172.00	175.50	0.00	130.00	0.00	217.50	C
225	101173	664.50	124.00	0.00	130.00	0.00	658.50	C
225	101182	456.00	0.00	0.00	120.00	0.00	336.00	C
225	101218	510.00	132.00	0.00	130.00	0.00	512.00	C
225	101259	286.50	76.00	0.00	130.00	0.00	232.50	C
225	101285	646.00	155.50	0.00	110.00	31.50	660.00	C
225	101314	346.50	97.50	0.00	130.00	0.00	314.00	C
225	101346	780.00	156.00	0.00	130.00	26.00	780.00	C
225	101374	416.00	110.00	0.00	130.00	0.00	396.00	C
225	101387	270.50	112.00	0.00	130.00	0.00	252.50	C
225	101391	109.00	0.00	0.00	0.00	0.00	109.00	N
225	101423	599.50	108.00	0.00	110.00	0.00	597.50	C
225	101432	481.00	116.00	0.00	110.00	0.00	487.00	C
225	101446	687.00	138.00	0.00	130.00	0.00	695.00	C
225	101486	663.50	110.00	0.00	130.00	0.00	643.50	C
225	101490	725.00	122.00	0.00	130.00	0.00	717.00	C
225	101510	660.00	137.50	0.00	110.00	27.50	660.00	C
225	101528	301.50	0.00	0.00	130.00	0.00	171.50	C
225	101548	550.00	62.00	0.00	110.00	0.00	502.00	C
225	101557	458.00	88.00	0.00	120.00	0.00	426.00	C
225	101579	336.50	116.00	0.00	130.00	0.00	322.50	C
225	101603	396.50	98.00	0.00	110.00	0.00	384.50	C
225	101618	780.00	156.00	0.00	130.00	26.00	780.00	C
225	101653	716.00	112.00	10.00	130.00	0.00	708.00	C
225	101659	360.50	0.00	0.00	110.00	0.00	250.50	C
225	101663	140.00	92.00	0.00	110.00	0.00	122.00	C
225	101670	780.00	164.50	0.00	130.00	34.50	780.00	C
225	101685	50.50	0.00	0.00	0.00	0.00	50.50	N
225	101712	660.00	163.00	0.00	110.00	53.00	660.00	C
225	101749	538.00	130.00	0.00	130.00	0.00	538.00	C
225	101780	780.00	156.00	0.00	130.00	26.00	780.00	C
225	101784	47.50	0.00	0.00	0.00	0.00	47.50	N
225	101796	387.00	110.00	0.00	130.00	0.00	367.00	C
225	101830	25.00	105.50	0.00	130.00	0.00	0.50	C
225	101838	564.00	108.50	0.00	110.00	0.00	562.50	C
225	101871	30.50	114.00	0.00	110.00	0.00	34.50	C
225	101883	41.00	106.00	0.00	130.00	0.00	17.00	C
225	101886	171.50	136.00	0.00	110.00	0.00	197.50	C
225	101897	429.50	200.00	0.00	130.00	0.00	499.50	C
225	101938	725.00	92.00	0.00	130.00	0.00	687.00	C
225	101971	359.00	104.00	0.00	130.00	0.00	333.00	C
225	102001	77.50	174.00	0.00	130.00	0.00	121.50	C
225	102026	501.50	107.50	0.00	110.00	0.00	499.00	C
225	102054	557.50	108.00	0.00	130.00	0.00	535.50	C
225	102082	225.50	100.00	0.00	130.00	0.00	195.50	C
225	102098	392.00	0.00	0.00	120.00	0.00	272.00	C
225	102133	605.50	89.50	0.00	110.00	0.00	585.00	C
225	102160	718.50	128.00	0.00	130.00	0.00	716.50	C
225	102192	780.00	168.00	0.00	130.00	38.00	780.00	C
225	102203	297.50	122.00	0.00	110.00	0.00	309.50	C
225	102216	501.00	108.00	0.00	130.00	0.00	479.00	C
225	102234	780.00	155.50	0.00	130.00	25.50	780.00	C
225	102261	22.00	0.00	0.00	0.00	0.00	22.00	N
225	102291	60.00	102.00	0.00	110.00	0.00	52.00	C
225	102312	170.00	0.00	0.00	130.00	0.00	40.00	C
225	102325	533.50	102.00	0.00	130.00	0.00	505.50	C
225	102362	632.00	104.00	0.00	130.00	0.00	606.00	C
225	102382	780.00	97.50	0.00	130.00	0.00	747.50	C
225	102402	309.00	117.50	0.00	130.00	0.00	296.50	C
225	102434	96.50	0.00	0.00	0.00	0.00	96.50	N
225	102441	158.50	122.00	0.00	110.00	0.00	170.50	C
225	102469	59.50	0.00	0.00	0.00	0.00	59.50	N
225	102500	228.50	210.00	0.00	130.00	0.00	308.50	C
225	102516	660.00	126.00	0.00	110.00	16.00	660.00	C
225	102536	319.00	106.00	0.00	130.00	0.00	295.00	C
225	102541	269.50	104.00	0.00	130.00	0.00	243.50	C
225	102577	144.50	106.00	-106.00	130.00	0.00	14.50	C
225	102612	67.50	48.50	0.00	0.00	0.00	116.00	N
225	102642	170.50	107.00	0.00	130.00	0.00	147.50	C
225	102682	215.50	116.00	0.00	130.00	0.00	201.50	C
225	102706	72.50	40.00	0.00	110.00	0.00	2.50	C
225	102711	226.00	128.00	0.00	130.00	0.00	224.00	C
225	102749	533.50	110.00	0.00	130.00	0.00	513.50	C
225	102770	660.00	99.00	0.00	110.00	0.00	649.00	C
225	102800	174.00	0.00	0.00	130.00	0.00	44.00	C
225	102803	780.00	162.00	0.00	130.00	32.00	780.00	C
225	102837	495.50	127.00	0.00	110.00	0.00	512.50	C
225	102876	303.50	0.00	0.00	130.00	0.00	173.50	C
225	102909	158.50	132.00	0.00	130.00	0.00	160.50	C
225	102950	419.00	76.00	0.00	110.00	0.00	385.00	C
225	102953	57.50	171.00	0.00	130.00	0.00	98.50	C
225	102964	531.00	106.00	0.00	110.00	0.00	527.00	C
225	102991	660.00	154.00	0.00	110.00	44.00	660.00	C
225	103017	160.00	135.50	0.00	130.00	0.00	165.50	C
225	103038	123.50	118.00	0.00	110.00	0.00	131.50	C
225	103047	780.00	146.00	0.00	130.00	16.00	780.00	C
225	103084	119.00	120.00	0.00	130.00	0.00	109.00	C
225	103115	395.50	120.00	0.00	130.00	0.00	385.50	C
225	103122	693.00	110.50	0.00	130.00	0.00	673.50	C
225	103139	128.00	0.00	0.00	0.00	0.00	128.00	N
225	103147	660.00	102.00	0.00	110.00	0.00	652.00	C
225	103172	51.50	0.00	0.00	0.00	0.00	51.50	N
225	103180	537.50	134.00	0.00	110.00	0.00	561.50	C
225	103194	616.00	110.00	0.00	130.00	0.00	596.00	C
225	103218	680.00	92.00	0.00	130.00	0.00	642.00	C
225	103235	33.00	0.00	48.00	0.00	0.00	81.00	N
225	103272	0.00	83.50	0.00	0.00	0.00	83.50	N
225	103298	87.50	118.00	0.00	130.00	0.00	75.50	C
225	103314	780.00	154.00	0.00	130.00	24.00	780.00	C
225	103353	734.00	101.00	0.00	130.00	0.00	705.00	C
225	103382	362.00	125.50	0.00	110.00	0.00	377.50	C
225	103396	571.00	92.00	0.00	130.00	0.00	533.00	C
225	103404	660.00	0.00	0.00	110.00	0.00	550.00	C
225	103417	358.00	86.00	0.00	130.00	0.00	314.00	C
225	103443	573.50	102.00	0.00	130.00	0.00	545.50	C
225	103454	412.00	124.00	0.00	120.00	0.00	416.00	C
225	103470	393.50	240.00	-4.00	130.00	0.00	499.50	C
225	103478	491.50	114.00	0.00	130.00	0.00	475.50	C
225	103503	658.50	122.00	0.00	110.00	10.50	660.00	C
225	103530	780.00	154.00	0.00	130.00	24.00	780.00	C
225	103555	447.50	102.50	0.00	110.00	0.00	440.00	C
225	103582	780.00	157.00	0.00	130.00	27.00	780.00	C
225	103605	480.00	166.00	0.00	120.00	46.00	480.00	C
225	103620	106.00	0.00	0.00	0.00	0.00	106.00	N
225	103643	103.50	63.00	0.00	130.00	0.00	36.50	C
225	103670	16.50	128.00	0.00	130.00	0.00	14.50	C
225	103707	41.00	0.00	0.00	0.00	0.00	41.00	N
225	103748	642.00	95.50	0.00	130.00	0.00	607.50	C
225	103773	474.00	112.50	0.00	120.00	0.00	466.50	C
225	103780	91.00	0.00	0.00	0.00	0.00	91.00	N
225	103810	266.50	0.00	0.00	130.00	0.00	136.50	C
225	103815	90.00	150.00	0.00	110.00	0.00	130.00	C
225	103841	640.00	130.00	0.00	130.00	0.00	640.00	C
225	103871	59.50	94.00	0.00	130.00	0.00	23.50	C
225	103881	381.50	34.00	0.00	130.00	0.00	285.50	C
225	103920	544.50	116.00	0.00	110.00	0.00	550.50	C
225	103940	20.00	86.00	0.00	0.00	0.00	106.00	N
225	103973	658.00	133.00	0.00	110.00	21.00	660.00	C
225	103984	48.50	111.00	0.00	120.00	0.00	39.50	C
225	104019	177.50	112.00	0.00	130.00	0.00	159.50	C
225	104034	334.50	115.50	0.00	110.00	0.00	340.00	C
225	104054	627.00	104.00	0.00	130.00	0.00	601.00	C
225	104070	660.00	116.00	0.00	110.00	6.00	660.00	C
225	104086	459.50	250.00	0.00	130.00	0.00	579.50	C
225	104091	523.00	0.00	0.00	110.00	0.00	413.00	C
225	104130	780.00	160.00	0.00	130.00	30.00	780.00	C
225	104157	71.50	84.00	0.00	130.00	0.00	25.50	C
225	104195	100.50	124.50	0.00	130.00	0.00	95.00	C
225	104230	78.50	138.50	0.00	130.00	0.00	87.00	C
225	104252	780.00	150.00	0.00	130.00	20.00	780.00	C
225	104274	534.50	114.00	0.00	110.00	0.00	538.50	C
225	104289	31.00	47.50	0.00	0.00	0.00	78.50	N
225	104320	390.50	118.00	0.00	130.00	0.00	378.50	C
225	104336	598.00	111.00	0.00	110.00	0.00	599.00	C
225	104346	87.50	86.50	0.00	130.00	0.00	44.00	C
225	104383	660.00	120.00	64.00	110.00	74.00	660.00	C
225	104410	480.00	170.00	0.00	120.00	50.00	480.00	C
225	104438	656.50	120.50	0.00	130.00	0.00	647.00	C
225	104453	688.00	118.00	0.00	130.00	0.00	676.00	C
225	104474	352.00	100.00	0.00	130.00	0.00	322.00	C
225	104485	780.00	140.00	0.00	130.00	10.00	780.00	C
225	104499	117.00	134.00	40.00	130.00	0.00	161.00	C
225	104523	656.00	117.00	0.00	110.00	3.00	660.00	C
225	104558	395.50	222.00	80.00	130.00	0.00	567.50	C
225	104567	69.50	76.50	0.00	130.00	0.00	16.00	C
225	104584	78.50	56.50	0.00	130.00	0.00	5.00	C
225	104614	97.50	0.00	0.00	0.00	0.00	97.50	N
225	104643	660.00	152.00	0.00	110.00	42.00	660.00	C
225	104670	44.00	228.00	0.00	130.00	0.00	142.00	C
225	104683	742.00	0.00	0.00	130.00	0.00	612.00	C
225	104708	376.00	100.00	0.00	130.00	0.00	346.00	C
225	104714	590.50	128.00	0.00	130.00	0.00	588.50	C
225	104731	780.00	142.00	0.00	130.00	12.00	780.00	C
225	104749	69.00	112.00	0.00	110.00	0.00	71.00	C
225	104757	567.00	114.50	0.00	130.00	0.00	551.50	C
225	104789	49.00	196.00	0.00	130.00	0.00	115.00	C
225	104829	780.00	168.00	0.00	130.00	38.00	780.00	C
225	104832	7.00	0.00	0.00	0.00	0.00	7.00	N
225	104871	695.00	98.00	0.00	130.00	0.00	663.00	C
225	104882	277.50	134.00	0.00	110.00	0.00	301.50	C
225	104901	258.00	0.00	0.00	110.00	0.00	148.00	C
225	104920	126.00	102.00	0.00	110.00	0.00	118.00	C
225	104955	598.00	148.00	0.00	110.00	0.00	636.00	C
225	104975	218.00	118.00	0.00	130.00	0.00	206.00	C
225	104984	0.00	0.00	0.00	0.00	0.00	0.00	N
225	104995	514.00	108.00	0.00	110.00	0.00	512.00	C
225	105029	660.00	134.50	0.00	110.00	24.50	660.00	C
225	105045	111.50	0.00	0.00	0.00	0.00	111.50	N
225	105064	599.50	114.00	0.00	130.00	0.00	583.50	C
225	105088	97.50	56.00	0.00	120.00	0.00	33.50	C
225	105125	661.50	112.00	0.00	130.00	0.00	643.50	C
225	105147	780.00	159.50	0.00	130.00	29.50	780.00	C
225	105166	194.50	104.50	0.00	130.00	0.00	169.00	C
225	105175	157.50	132.00	0.00	110.00	0.00	179.50	C
225	105188	32.50	70.00	0.00	0.00	0.00	102.50	N
225	105209	73.00	0.00	0.00	0.00	0.00	73.00	N
225	105243	323.00	108.00	0.00	110.00	0.00	321.00	C
225	105265	660.00	145.00	0.00	110.00	35.00	660.00	C
225	105280	75.00	114.50	0.00	130.00	0.00	59.50	C
225	105286	358.50	108.50	0.00	110.00	0.00	357.00	C
225	105304	112.00	106.00	0.00	130.00	0.00	88.00	C
225	105327	116.50	194.00	0.00	130.00	0.00	180.50	C
225	105352	757.50	102.00	0.00	130.00	0.00	729.50	C
225	105372	700.50	96.00	0.00	130.00	0.00	666.50	C
225	105393	480.00	112.00	0.00	120.00	0.00	472.00	C
225	105420	458.00	103.00	0.00	110.00	0.00	451.00	C
225	105438	657.00	108.00	0.00	110.00	0.00	655.00	C
225	105458	484.00	117.50	0.00	110.00	0.00	491.50	C
225	105476	118.00	123.00	0.00	120.00	0.00	121.00	C
225	105509	130.50	0.00	0.00	110.00	0.00	20.50	C
225	105533	255.00	117.50	0.00	130.00	0.00	242.50	C
225	105544	432.00	105.00	-105.00	130.00	0.00	302.00	C
225	105566	780.00	132.00	0.00	130.00	2.00	780.00	C
225	105604	465.50	116.00	0.00	110.00	0.00	471.50	C
225	105615	90.00	108.00	0.00	110.00	0.00	88.00	C
225	105644	650.00	208.00	0.00	130.00	0.00	728.00	C
225	105660	119.00	0.00	0.00	0.00	0.00	119.00	N
225	105685	148.00	94.00	0.00	110.00	0.00	132.00	C
225	105707	352.00	116.00	0.00	130.00	0.00	338.00	C
225	105747	2.00	0.00	0.00	0.00	0.00	2.00	N
225	105776	626.50	126.00	0.00	110.00	0.00	642.50	C
225	105814	144.00	128.00	0.00	130.00	0.00	142.00	C
225	105834	159.50	122.00	0.00	120.00	0.00	161.50	C
225	105859	735.00	243.00	0.00	130.00	68.00	780.00	C
225	105886	85.50	111.50	0.00	130.00	0.00	67.00	C
225	105923	12.00	70.00	0.00	0.00	0.00	82.00	N
225	105939	193.00	0.00	0.00	130.00	0.00	63.00	C
225	105949	644.00	110.00	0.00	110.00	0.00	644.00	C
225	105989	479.00	118.00	0.00	130.00	0.00	467.00	C
225	106028	587.50	0.00	0.00	110.00	0.00	477.50	C
225	106046	780.00	146.00	0.00	130.00	16.00	780.00	C
225	106083	553.00	231.50	0.00	130.00	0.00	654.50	C
225	106105	479.50	74.00	0.00	110.00	0.00	443.50	C
225	106123	752.50	132.00	0.00	130.00	0.00	754.50	C
225	106145	94.00	102.00	0.00	130.00	0.00	66.00	C
225	106166	650.00	306.50	0.00	130.00	46.50	780.00	C
225	106192	336.00	0.00	0.00	110.00	0.00	226.00	C
225	106223	253.50	85.00	0.00	110.00	0.00	228.50	C
225	106244	650.00	321.00	0.00	130.00	61.00	780.00	C
225	106262	437.00	0.00	0.00	110.00	0.00	327.00	C
225	106283	470.50	100.00	0.00	120.00	0.00	450.50	C
225	106289	555.00	136.00	0.00	130.00	0.00	561.00	C
225	106294	654.50	114.00	96.00	130.00	0.00	734.50	C
225	106298	660.00	136.00	0.00	110.00	26.00	660.00	C
225	106313	459.00	112.00	0.00	120.00	0.00	451.00	C
225	106323	734.00	80.00	0.00	130.00	0.00	684.00	C
225	106362	780.00	157.00	0.00	130.00	27.00	780.00	C
225	106378	536.50	103.00	0.00	110.00	0.00	529.50	C
225	106411	193.00	230.00	0.00	130.00	0.00	293.00	C
225	106428	722.00	112.00	0.00	130.00	0.00	704.00	C
225	106431	362.00	86.00	0.00	110.00	0.00	338.00	C
225	106456	780.00	144.00	0.00	130.00	14.00	780.00	C
225	106488	480.00	135.00	0.00	120.00	15.00	480.00	C
225	106507	529.50	106.00	0.00	130.00	0.00	505.50	C
225	106516	116.50	76.00	0.00	130.00	0.00	62.50	C
225	106538	631.00	116.00	0.00	110.00	0.00	637.00	C
225	106552	575.00	184.50	0.00	130.00	0.00	629.50	C
225	106578	509.00	120.00	0.00	130.00	0.00	499.00	C
225	106587	39.50	120.00	0.00	110.00	0.00	49.50	C
225	106591	63.00	26.00	0.00	0.00	0.00	89.00	N
225	106608	717.00	112.00	0.00	130.00	0.00	699.00	C
225	106629	36.50	114.00	0.00	130.00	0.00	20.50	C
225	106659	439.50	0.00	0.00	110.00	0.00	329.50	C
225	106667	120.50	176.00	0.00	130.00	0.00	166.50	C
225	106672	124.00	116.00	0.00	130.00	0.00	110.00	C
225	106683	640.00	102.00	0.00	130.00	0.00	612.00	C
225	106715	206.50	103.50	0.00	130.00	0.00	180.00	C
225	106726	660.00	98.00	0.00	110.00	0.00	648.00	C
225	106738	260.00	94.00	0.00	110.00	0.00	244.00	C
225	106750	474.00	106.00	0.00	120.00	0.00	460.00	C
225	106775	257.00	100.00	0.00	130.00	0.00	227.00	C
225	106806	660.00	150.00	0.00	110.00	40.00	660.00	C
225	106834	657.00	106.00	0.00	110.00	0.00	653.00	C
225	106875	616.50	111.50	0.00	110.00	0.00	618.00	C
225	106886	326.50	116.00	40.00	130.00	0.00	352.50	C
225	106919	780.00	148.00	0.00	130.00	18.00	780.00	C
225	106953	780.00	158.00	0.00	130.00	28.00	780.00	C
225	106962	484.50	114.00	0.00	110.00	0.00	488.50	C
225	106990	15.00	94.00	0.00	0.00	0.00	109.00	N
225	107009	389.00	118.50	0.00	120.00	0.00	387.50	C
225	107037	524.00	118.00	0.00	130.00	0.00	512.00	C
225	107041	421.50	108.00	0.00	130.00	0.00	399.50	C
225	107050	88.50	0.00	0.00	0.00	0.00	88.50	N
225	107076	98.00	110.00	0.00	110.00	0.00	98.00	C
225	107086	650.00	308.00	0.00	130.00	48.00	780.00	C
225	107107	323.00	118.00	0.00	130.00	0.00	311.00	C
225	107135	25.50	32.00	0.00	0.00	0.00	57.50	N
225	107138	349.50	124.50	0.00	120.00	0.00	354.00	C
225	107153	69.00	74.00	0.00	110.00	0.00	33.00	C
225	107174	505.00	220.50	0.00	130.00	0.00	595.50	C
225	107206	358.00	96.00	0.00	130.00	0.00	324.00	C
225	107228	574.50	130.00	0.00	110.00	0.00	594.50	C
225	107267	54.50	0.00	0.00	0.00	0.00	54.50	N
225	107295	85.50	175.50	0.00	130.00	0.00	131.00	C
225	107314	394.00	122.50	0.00	130.00	0.00	386.50	C
225	107325	264.50	0.00	0.00	130.00	0.00	134.50	C
225	107363	648.00	108.00	0.00	110.00	0.00	646.00	C
225	107391	780.00	0.00	0.00	130.00	0.00	650.00	C
225	107419	457.00	148.00	16.00	130.00	0.00	491.00	C
225	107444	780.00	174.00	0.00	130.00	44.00	780.00	C
225	107463	780.00	180.00	0.00	130.00	50.00	780.00	C
225	107499	641.00	120.00	0.00	110.00	0.00	651.00	C
225	107536	81.00	64.00	0.00	130.00	0.00	15.00	C
225	107554	189.50	222.00	0.00	130.00	0.00	281.50	C
225	107589	64.00	70.00	0.00	110.00	0.00	24.00	C
225	107623	780.00	146.00	0.00	130.00	16.00	780.00	C
225	107661	654.00	99.50	0.00	110.00	0.00	643.50	C
225	107680	235.00	110.00	0.00	130.00	0.00	215.00	C
225	107709	660.00	164.00	0.00	110.00	54.00	660.00	C
225	107740	660.00	120.00	0.00	110.00	10.00	660.00	C
225	107757	116.50	195.00	0.00	130.00	0.00	181.50	C
225	107761	100.00	0.00	0.00	0.00	0.00	100.00	N
225	107799	332.50	92.00	0.00	130.00	0.00	294.50	C
225	107824	308.50	108.00	0.00	110.00	0.00	306.50	C
225	107838	339.50	102.00	0.00	130.00	0.00	311.50	C
225	107856	202.50	120.00	0.00	110.00	0.00	212.50	C
225	107869	180.50	140.00	0.00	130.00	0.00	190.50	C
225	107881	238.00	106.00	0.00	130.00	0.00	214.00	C
225	107893	302.50	0.00	0.00	110.00	0.00	192.50	C
225	107918	312.00	100.00	0.00	110.00	0.00	302.00	C
225	107938	81.00	214.00	0.00	130.00	0.00	165.00	C
225	107972	287.50	112.00	0.00	120.00	0.00	279.50	C
225	107977	495.00	239.00	0.00	130.00	0.00	604.00	C
225	108007	342.00	92.00	0.00	110.00	0.00	324.00	C
225	108044	532.50	164.00	0.00	130.00	0.00	566.50	C
225	108071	201.50	0.00	0.00	130.00	0.00	71.50	C
225	108085	422.50	156.00	0.00	120.00	0.00	458.50	C
225	108093	363.00	281.50	0.00	130.00	0.00	514.50	C
225	108121	128.50	128.00	0.00	0.00	0.00	256.50	N
225	108133	390.00	124.00	0.00	110.00	0.00	404.00	C
225	108164	341.00	122.00	0.00	110.00	0.00	353.00	C
225	108188	153.50	88.00	0.00	130.00	0.00	111.50	C
225	108206	297.50	98.00	0.00	130.00	0.00	265.50	C
225	108209	85.50	0.00	0.00	0.00	0.00	85.50	N
225	108244	181.00	130.00	0.00	130.00	0.00	181.00	C
225	108254	395.00	148.50	0.00	130.00	0.00	413.50	C
225	108287	119.00	116.00	0.00	130.00	0.00	105.00	C
225	108298	228.00	116.00	0.00	110.00	0.00	234.00	C
225	108331	159.00	224.00	0.00	130.00	0.00	253.00	C
225	108346	255.00	114.50	0.00	130.00	0.00	239.50	C
225	108367	262.00	96.50	0.00	110.00	0.00	248.50	C
225	108389	280.00	170.00	0.00	110.00	0.00	340.00	C
225	108405	230.00	134.00	0.00	130.00	0.00	234.00	C
225	108413	172.00	104.00	0.00	110.00	0.00	166.00	C
225	108438	279.00	115.50	0.00	130.00	0.00	264.50	C
225	108456	146.00	0.00	0.00	0.00	0.00	146.00	N
225	108480	204.00	160.00	0.00	130.00	0.00	234.00	C
225	108484	133.50	109.00	0.00	110.00	0.00	132.50	C
225	108512	196.00	89.50	0.00	110.00	0.00	175.50	C
225	108534	0.00	48.00	0.00	0.00	0.00	48.00	N
225	108592	196.00	113.00	0.00	110.00	0.00	199.00	C
225	108613	228.00	94.00	0.00	130.00	0.00	192.00	C
225	108635	127.50	154.00	0.00	0.00	0.00	281.50	N
225	108672	80.00	110.00	0.00	0.00	0.00	190.00	N
225	108689	86.00	110.00	0.00	0.00	0.00	196.00	N
225	108708	70.50	108.00	0.00	0.00	0.00	178.50	N
225	108722	0.00	94.00	0.00	0.00	0.00	94.00	N
225	108759	0.00	93.00	0.00	0.00	0.00	93.00	N
225	108789	0.00	70.00	0.00	0.00	0.00	70.00	N
225	108822	0.00	106.00	0.00	0.00	0.00	106.00	N
226	100444	20.50	0.00	0.00	0.00	0.00	20.50	N
226	100466	580.50	110.00	0.00	130.00	0.00	560.50	C
226	100475	660.00	167.50	0.00	110.00	57.50	660.00	C
226	100478	660.00	158.00	0.00	110.00	48.00	660.00	C
226	100514	359.50	110.00	0.00	110.00	0.00	359.50	C
226	100546	289.50	170.00	0.00	130.00	0.00	329.50	C
226	100549	660.00	104.00	0.00	110.00	0.00	654.00	C
226	100572	572.00	106.50	0.00	130.00	0.00	548.50	C
226	100576	542.00	118.00	0.00	130.00	0.00	530.00	C
226	100604	321.00	94.00	0.00	110.00	0.00	305.00	C
226	100643	229.50	114.00	0.00	130.00	0.00	213.50	C
226	100668	54.50	92.00	0.00	130.00	0.00	16.50	C
226	100691	304.50	100.00	0.00	110.00	0.00	294.50	C
226	100698	339.50	132.00	0.00	130.00	0.00	341.50	C
226	100709	356.50	118.00	0.00	130.00	0.00	344.50	C
226	100748	594.00	124.00	0.00	130.00	0.00	588.00	C
226	100763	548.00	0.00	0.00	130.00	0.00	418.00	C
226	100786	36.00	60.00	0.00	0.00	0.00	96.00	N
226	100805	92.00	92.00	0.00	130.00	0.00	54.00	C
226	100844	61.50	0.00	0.00	0.00	0.00	61.50	N
226	100862	275.50	100.00	0.00	130.00	0.00	245.50	C
226	100897	434.00	111.00	0.00	110.00	0.00	435.00	C
226	100934	295.50	257.00	0.00	130.00	0.00	422.50	C
226	100953	66.00	0.00	0.00	0.00	0.00	66.00	N
226	100992	8.00	90.00	0.00	0.00	0.00	98.00	N
226	101015	106.50	134.00	0.00	110.00	0.00	130.50	C
226	101032	508.50	103.50	0.00	130.00	0.00	482.00	C
226	101073	433.50	132.00	0.00	130.00	0.00	435.50	C
226	101100	650.00	96.50	24.00	110.00	0.50	660.00	C
226	101131	603.50	118.00	0.00	110.00	0.00	611.50	C
226	101151	217.50	126.00	0.00	130.00	0.00	213.50	C
226	101173	658.50	106.00	0.00	130.00	0.00	634.50	C
226	101182	336.00	112.00	0.00	120.00	0.00	328.00	C
226	101218	512.00	92.00	0.00	130.00	0.00	474.00	C
226	101259	232.50	96.00	0.00	130.00	0.00	198.50	C
226	101285	660.00	120.00	0.00	110.00	10.00	660.00	C
226	101314	314.00	107.50	0.00	130.00	0.00	291.50	C
226	101346	780.00	170.00	0.00	130.00	40.00	780.00	C
226	101374	396.00	119.50	0.00	130.00	0.00	385.50	C
226	101387	252.50	118.00	0.00	130.00	0.00	240.50	C
226	101391	109.00	0.00	0.00	0.00	0.00	109.00	N
226	101423	597.50	102.00	0.00	110.00	0.00	589.50	C
226	101432	487.00	106.00	0.00	110.00	0.00	483.00	C
226	101446	695.00	118.00	0.00	130.00	0.00	683.00	C
226	101486	643.50	146.00	0.00	130.00	0.00	659.50	C
226	101490	717.00	136.00	0.00	130.00	0.00	723.00	C
226	101510	660.00	156.00	0.00	110.00	46.00	660.00	C
226	101528	171.50	0.00	0.00	130.00	0.00	41.50	C
226	101548	502.00	84.00	0.00	110.00	0.00	476.00	C
226	101557	426.00	113.50	0.00	120.00	0.00	419.50	C
226	101579	322.50	128.00	0.00	130.00	0.00	320.50	C
226	101603	384.50	124.50	0.00	110.00	0.00	399.00	C
226	101618	780.00	164.00	8.00	130.00	42.00	780.00	C
226	101653	708.00	111.50	0.00	130.00	0.00	689.50	C
226	101659	250.50	104.00	0.00	110.00	0.00	244.50	C
226	101663	122.00	0.00	0.00	110.00	0.00	12.00	C
226	101670	780.00	176.00	0.00	130.00	46.00	780.00	C
226	101685	50.50	0.00	0.00	0.00	0.00	50.50	N
226	101712	660.00	163.00	0.00	110.00	53.00	660.00	C
226	101749	538.00	120.00	0.00	130.00	0.00	528.00	C
226	101780	780.00	162.00	0.00	130.00	32.00	780.00	C
226	101784	47.50	0.00	0.00	0.00	0.00	47.50	N
226	101796	367.00	104.00	0.00	130.00	0.00	341.00	C
226	101830	0.50	92.00	0.00	0.00	0.00	92.50	N
226	101838	562.50	106.00	0.00	110.00	0.00	558.50	C
226	101871	34.50	68.00	0.00	0.00	0.00	102.50	N
226	101883	17.00	0.00	0.00	0.00	0.00	17.00	N
226	101886	197.50	0.00	0.00	110.00	0.00	87.50	C
226	101897	499.50	124.50	0.00	130.00	0.00	494.00	C
226	101938	687.00	108.00	0.00	130.00	0.00	665.00	C
226	101971	333.00	102.00	0.00	130.00	0.00	305.00	C
226	102001	121.50	132.00	0.00	130.00	0.00	123.50	C
226	102026	499.00	0.00	0.00	110.00	0.00	389.00	C
226	102054	535.50	82.00	0.00	130.00	0.00	487.50	C
226	102082	195.50	130.50	0.00	130.00	0.00	196.00	C
226	102098	272.00	134.00	0.00	120.00	0.00	286.00	C
226	102133	585.00	115.50	0.00	110.00	0.00	590.50	C
226	102160	716.50	100.00	0.00	130.00	0.00	686.50	C
226	102192	780.00	158.00	0.00	130.00	28.00	780.00	C
226	102203	309.50	179.00	0.00	110.00	0.00	378.50	C
226	102216	479.00	120.00	0.00	130.00	0.00	469.00	C
226	102234	780.00	154.00	0.00	130.00	24.00	780.00	C
226	102261	22.00	0.00	0.00	0.00	0.00	22.00	N
226	102291	52.00	73.00	0.00	110.00	0.00	15.00	C
226	102312	40.00	238.00	0.00	130.00	0.00	148.00	C
226	102325	505.50	86.50	0.00	130.00	0.00	462.00	C
226	102362	606.00	126.00	0.00	130.00	0.00	602.00	C
226	102382	747.50	135.50	0.00	130.00	0.00	753.00	C
226	102402	296.50	120.00	0.00	130.00	0.00	286.50	C
226	102434	96.50	0.00	0.00	0.00	0.00	96.50	N
226	102441	170.50	0.00	0.00	110.00	0.00	60.50	C
226	102469	59.50	30.00	0.00	0.00	0.00	89.50	N
226	102500	308.50	96.00	0.00	130.00	0.00	274.50	C
226	102516	660.00	118.00	0.00	110.00	8.00	660.00	C
226	102536	295.00	114.50	0.00	130.00	0.00	279.50	C
226	102541	243.50	136.00	0.00	130.00	0.00	249.50	C
226	102577	14.50	106.00	0.00	0.00	0.00	120.50	N
226	102612	116.00	74.00	0.00	130.00	0.00	60.00	C
226	102642	147.50	86.00	0.00	130.00	0.00	103.50	C
226	102682	201.50	93.00	0.00	130.00	0.00	164.50	C
226	102706	2.50	0.00	0.00	0.00	0.00	2.50	N
226	102711	224.00	88.00	40.00	130.00	0.00	222.00	C
226	102749	513.50	82.00	0.00	130.00	0.00	465.50	C
226	102770	649.00	94.00	0.00	110.00	0.00	633.00	C
226	102800	44.00	0.00	0.00	0.00	0.00	44.00	N
226	102803	780.00	156.00	0.00	130.00	26.00	780.00	C
226	102837	512.50	112.50	0.00	110.00	0.00	515.00	C
226	102876	173.50	0.00	0.00	130.00	0.00	43.50	C
226	102909	160.50	84.00	0.00	130.00	0.00	114.50	C
226	102950	385.00	102.00	0.00	110.00	0.00	377.00	C
226	102953	98.50	86.00	0.00	130.00	0.00	54.50	C
226	102964	527.00	119.00	0.00	110.00	0.00	536.00	C
226	102991	660.00	152.00	0.00	110.00	42.00	660.00	C
226	103017	165.50	134.00	0.00	130.00	0.00	169.50	C
226	103038	131.50	120.00	0.00	110.00	0.00	141.50	C
226	103047	780.00	152.50	0.00	130.00	22.50	780.00	C
226	103084	109.00	108.00	0.00	130.00	0.00	87.00	C
226	103115	385.50	104.00	0.00	130.00	0.00	359.50	C
226	103122	673.50	118.00	0.00	130.00	0.00	661.50	C
226	103139	128.00	204.00	0.00	130.00	0.00	202.00	C
226	103147	652.00	122.50	0.00	110.00	4.50	660.00	C
226	103172	51.50	0.00	0.00	0.00	0.00	51.50	N
226	103180	561.50	116.50	0.00	110.00	0.00	568.00	C
226	103194	596.00	120.00	0.00	130.00	0.00	586.00	C
226	103218	642.00	99.50	0.00	130.00	0.00	611.50	C
226	103235	81.00	312.00	0.00	130.00	0.00	263.00	C
226	103272	83.50	37.50	0.00	110.00	0.00	11.00	C
226	103298	75.50	120.00	0.00	130.00	0.00	65.50	C
226	103314	780.00	167.00	0.00	130.00	37.00	780.00	C
226	103353	705.00	120.50	0.00	130.00	0.00	695.50	C
226	103382	377.50	109.50	0.00	110.00	0.00	377.00	C
226	103396	533.00	124.00	0.00	130.00	0.00	527.00	C
226	103404	550.00	106.00	0.00	110.00	0.00	546.00	C
226	103417	314.00	108.00	0.00	130.00	0.00	292.00	C
226	103443	545.50	0.00	0.00	130.00	0.00	415.50	C
226	103454	416.00	117.50	0.00	120.00	0.00	413.50	C
226	103470	499.50	142.00	0.00	130.00	0.00	511.50	C
226	103478	475.50	80.00	0.00	130.00	0.00	425.50	C
226	103503	660.00	112.00	0.00	110.00	2.00	660.00	C
226	103530	780.00	144.00	0.00	130.00	14.00	780.00	C
226	103555	440.00	118.00	0.00	110.00	0.00	448.00	C
226	103582	780.00	180.00	0.00	130.00	50.00	780.00	C
226	103605	480.00	156.00	0.00	120.00	36.00	480.00	C
226	103620	106.00	0.00	0.00	0.00	0.00	106.00	N
226	103643	36.50	166.00	0.00	130.00	0.00	72.50	C
226	103670	14.50	0.00	0.00	0.00	0.00	14.50	N
226	103707	41.00	0.00	0.00	0.00	0.00	41.00	N
226	103748	607.50	106.00	0.00	130.00	0.00	583.50	C
226	103773	466.50	110.00	0.00	120.00	0.00	456.50	C
226	103780	91.00	106.00	0.00	110.00	0.00	87.00	C
226	103810	136.50	96.00	0.00	130.00	0.00	102.50	C
226	103815	130.00	126.00	0.00	110.00	0.00	146.00	C
226	103841	640.00	110.00	0.00	130.00	0.00	620.00	C
226	103871	23.50	78.00	0.00	0.00	0.00	101.50	N
226	103881	285.50	126.00	0.00	130.00	0.00	281.50	C
226	103920	550.50	100.00	0.00	110.00	0.00	540.50	C
226	103940	106.00	69.00	0.00	110.00	0.00	65.00	C
226	103973	660.00	112.00	0.00	110.00	2.00	660.00	C
226	103984	39.50	78.00	0.00	0.00	0.00	117.50	N
226	104019	159.50	93.50	0.00	130.00	0.00	123.00	C
226	104034	340.00	45.00	0.00	110.00	0.00	275.00	C
226	104054	601.00	132.00	0.00	130.00	0.00	603.00	C
226	104070	660.00	112.00	0.00	110.00	2.00	660.00	C
226	104086	579.50	119.50	0.00	130.00	0.00	569.00	C
226	104091	413.00	123.50	0.00	110.00	0.00	426.50	C
226	104130	780.00	150.00	0.00	130.00	20.00	780.00	C
226	104157	25.50	174.00	0.00	130.00	0.00	69.50	C
226	104195	95.00	131.00	0.00	130.00	0.00	96.00	C
226	104230	87.00	114.00	0.00	130.00	0.00	71.00	C
226	104252	780.00	172.50	0.00	130.00	42.50	780.00	C
226	104274	538.50	118.00	0.00	110.00	0.00	546.50	C
226	104289	78.50	90.00	0.00	130.00	0.00	38.50	C
226	104320	378.50	136.00	0.00	130.00	0.00	384.50	C
226	104336	599.00	118.00	0.00	110.00	0.00	607.00	C
226	104346	44.00	0.00	0.00	0.00	0.00	44.00	N
226	104383	660.00	104.00	0.00	110.00	0.00	654.00	C
226	104410	480.00	169.00	0.00	120.00	49.00	480.00	C
226	104438	647.00	124.00	0.00	130.00	0.00	641.00	C
226	104453	676.00	124.00	0.00	130.00	0.00	670.00	C
226	104474	322.00	94.00	0.00	130.00	0.00	286.00	C
226	104485	780.00	158.00	0.00	130.00	28.00	780.00	C
226	104499	161.00	130.00	0.00	130.00	0.00	161.00	C
226	104523	660.00	110.00	0.00	110.00	0.00	660.00	C
226	104558	567.50	116.00	0.00	130.00	0.00	553.50	C
226	104567	16.00	101.50	0.00	0.00	0.00	117.50	N
226	104584	5.00	136.00	0.00	130.00	0.00	11.00	C
226	104614	97.50	0.00	0.00	0.00	0.00	97.50	N
226	104643	660.00	0.00	0.00	110.00	0.00	550.00	C
226	104670	142.00	96.00	0.00	130.00	0.00	108.00	C
226	104683	612.00	107.50	0.00	130.00	0.00	589.50	C
226	104708	346.00	86.00	0.00	130.00	0.00	302.00	C
226	104714	588.50	118.00	0.00	130.00	0.00	576.50	C
226	104731	780.00	159.50	0.00	130.00	29.50	780.00	C
226	104749	71.00	0.00	0.00	0.00	0.00	71.00	N
226	104757	551.50	131.00	0.00	130.00	0.00	552.50	C
226	104789	115.00	104.00	0.00	130.00	0.00	89.00	C
226	104829	780.00	160.00	0.00	130.00	30.00	780.00	C
226	104832	7.00	174.50	0.00	130.00	0.00	51.50	C
226	104871	663.00	128.00	0.00	130.00	0.00	661.00	C
226	104882	301.50	0.00	0.00	110.00	0.00	191.50	C
226	104901	148.00	0.00	0.00	110.00	0.00	38.00	C
226	104920	118.00	0.00	0.00	110.00	0.00	8.00	C
226	104955	636.00	95.00	0.00	110.00	0.00	621.00	C
226	104975	206.00	0.00	0.00	130.00	0.00	76.00	C
226	104984	0.00	27.50	0.00	0.00	0.00	27.50	N
226	104995	512.00	110.00	0.00	110.00	0.00	512.00	C
226	105029	660.00	136.00	0.00	110.00	26.00	660.00	C
226	105045	111.50	0.00	0.00	0.00	0.00	111.50	N
226	105064	583.50	120.00	0.00	130.00	0.00	573.50	C
226	105088	33.50	85.00	0.00	0.00	0.00	118.50	N
226	105125	643.50	119.00	0.00	130.00	0.00	632.50	C
226	105147	780.00	168.00	0.00	130.00	38.00	780.00	C
226	105166	169.00	92.00	0.00	130.00	0.00	131.00	C
226	105175	179.50	104.00	0.00	110.00	0.00	173.50	C
226	105188	102.50	0.00	0.00	0.00	0.00	102.50	N
226	105209	73.00	38.00	0.00	110.00	0.00	1.00	C
226	105243	321.00	56.00	0.00	110.00	0.00	267.00	C
226	105265	660.00	70.00	0.00	110.00	0.00	620.00	C
226	105280	59.50	92.00	0.00	130.00	0.00	21.50	C
226	105286	357.00	112.00	0.00	110.00	0.00	359.00	C
226	105304	88.00	110.00	0.00	130.00	0.00	68.00	C
226	105327	180.50	102.00	0.00	130.00	0.00	152.50	C
226	105352	729.50	120.00	0.00	130.00	0.00	719.50	C
226	105372	666.50	116.00	0.00	130.00	0.00	652.50	C
226	105393	472.00	114.50	0.00	120.00	0.00	466.50	C
226	105420	451.00	0.00	0.00	110.00	0.00	341.00	C
226	105438	655.00	104.00	0.00	110.00	0.00	649.00	C
226	105458	491.50	131.00	0.00	110.00	0.00	512.50	C
226	105476	121.00	105.00	0.00	120.00	0.00	106.00	C
226	105509	20.50	126.00	0.00	110.00	0.00	36.50	C
226	105533	242.50	112.00	0.00	130.00	0.00	224.50	C
226	105544	302.00	134.00	0.00	130.00	0.00	306.00	C
226	105566	780.00	162.00	60.00	130.00	92.00	780.00	C
226	105604	471.50	125.00	0.00	110.00	0.00	486.50	C
226	105615	88.00	90.00	0.00	110.00	0.00	68.00	C
226	105644	728.00	247.00	0.00	130.00	65.00	780.00	C
226	105660	119.00	0.00	0.00	0.00	0.00	119.00	N
226	105685	132.00	119.00	0.00	110.00	0.00	141.00	C
226	105707	338.00	100.00	0.00	130.00	0.00	308.00	C
226	105747	2.00	0.00	0.00	0.00	0.00	2.00	N
226	105776	642.50	111.00	0.00	110.00	0.00	643.50	C
226	105814	142.00	86.00	0.00	130.00	0.00	98.00	C
226	105834	161.50	136.00	0.00	120.00	0.00	177.50	C
226	105859	780.00	166.00	0.00	130.00	36.00	780.00	C
226	105886	67.00	102.00	0.00	130.00	0.00	39.00	C
226	105923	82.00	153.50	0.00	110.00	0.00	125.50	C
226	105939	63.00	0.00	0.00	0.00	0.00	63.00	N
226	105949	644.00	105.00	0.00	110.00	0.00	639.00	C
226	105989	467.00	122.00	0.00	130.00	0.00	459.00	C
226	106028	477.50	150.00	0.00	110.00	0.00	517.50	C
226	106046	780.00	170.00	0.00	130.00	40.00	780.00	C
226	106083	654.50	112.50	0.00	130.00	0.00	637.00	C
226	106105	443.50	72.00	0.00	110.00	0.00	405.50	C
226	106123	754.50	136.00	0.00	130.00	0.00	760.50	C
226	106145	66.00	156.00	0.00	130.00	0.00	92.00	C
226	106166	780.00	138.50	0.00	130.00	8.50	780.00	C
226	106192	226.00	129.50	0.00	110.00	0.00	245.50	C
226	106223	228.50	116.00	0.00	110.00	0.00	234.50	C
226	106244	780.00	145.00	0.00	130.00	15.00	780.00	C
226	106262	327.00	120.50	0.00	110.00	0.00	337.50	C
226	106283	450.50	124.50	0.00	120.00	0.00	455.00	C
226	106289	561.00	110.00	0.00	130.00	0.00	541.00	C
226	106294	734.50	103.00	0.00	130.00	0.00	707.50	C
226	106298	660.00	146.00	0.00	110.00	36.00	660.00	C
226	106313	451.00	104.00	0.00	120.00	0.00	435.00	C
226	106323	684.00	111.50	0.00	130.00	0.00	665.50	C
226	106362	780.00	160.00	10.00	130.00	40.00	780.00	C
226	106378	529.50	125.50	0.00	110.00	0.00	545.00	C
226	106411	293.00	108.00	0.00	130.00	0.00	271.00	C
226	106428	704.00	128.00	0.00	130.00	0.00	702.00	C
226	106431	338.00	98.00	0.00	110.00	0.00	326.00	C
226	106456	780.00	142.50	0.00	130.00	12.50	780.00	C
226	106488	480.00	154.00	0.00	120.00	34.00	480.00	C
226	106507	505.50	108.00	0.00	130.00	0.00	483.50	C
226	106516	62.50	0.00	0.00	0.00	0.00	62.50	N
226	106538	637.00	0.00	0.00	110.00	0.00	527.00	C
226	106552	629.50	127.50	0.00	130.00	0.00	627.00	C
226	106578	499.00	117.50	0.00	130.00	0.00	486.50	C
226	106587	49.50	50.00	0.00	0.00	0.00	99.50	N
226	106591	89.00	126.00	0.00	110.00	0.00	105.00	C
226	106608	699.00	120.00	0.00	130.00	0.00	689.00	C
226	106629	20.50	151.00	0.00	130.00	0.00	41.50	C
226	106659	329.50	124.50	0.00	110.00	0.00	344.00	C
226	106667	166.50	126.00	0.00	130.00	0.00	162.50	C
226	106672	110.00	108.00	0.00	130.00	0.00	88.00	C
226	106683	612.00	118.00	0.00	130.00	0.00	600.00	C
226	106715	180.00	146.00	0.00	130.00	0.00	196.00	C
226	106726	648.00	114.00	0.00	110.00	0.00	652.00	C
226	106738	244.00	104.00	0.00	110.00	0.00	238.00	C
226	106750	460.00	114.00	0.00	120.00	0.00	454.00	C
226	106775	227.00	130.00	0.00	130.00	0.00	227.00	C
226	106806	660.00	157.50	0.00	110.00	47.50	660.00	C
226	106834	653.00	112.00	0.00	110.00	0.00	655.00	C
226	106875	618.00	128.00	0.00	110.00	0.00	636.00	C
226	106886	352.50	120.00	0.00	130.00	0.00	342.50	C
226	106919	780.00	170.00	0.00	130.00	40.00	780.00	C
226	106953	780.00	150.00	0.00	130.00	20.00	780.00	C
226	106962	488.50	112.00	0.00	110.00	0.00	490.50	C
226	106990	109.00	44.00	40.00	130.00	0.00	63.00	C
226	107009	387.50	108.00	0.00	120.00	0.00	375.50	C
226	107037	512.00	122.00	0.00	130.00	0.00	504.00	C
226	107041	399.50	114.00	0.00	130.00	0.00	383.50	C
226	107050	88.50	44.50	0.00	110.00	0.00	23.00	C
226	107076	98.00	0.00	0.00	0.00	0.00	98.00	N
226	107086	780.00	158.00	0.00	130.00	28.00	780.00	C
226	107107	311.00	102.00	0.00	130.00	0.00	283.00	C
226	107135	57.50	0.00	0.00	0.00	0.00	57.50	N
226	107138	354.00	124.00	0.00	120.00	0.00	358.00	C
226	107153	33.00	24.00	0.00	0.00	0.00	57.00	N
226	107174	595.50	114.00	0.00	130.00	0.00	579.50	C
226	107206	324.00	0.00	0.00	130.00	0.00	194.00	C
226	107228	594.50	117.00	0.00	110.00	0.00	601.50	C
226	107267	54.50	0.00	0.00	0.00	0.00	54.50	N
226	107295	131.00	72.00	0.00	130.00	0.00	73.00	C
226	107314	386.50	110.00	0.00	130.00	0.00	366.50	C
226	107325	134.50	136.00	0.00	130.00	0.00	140.50	C
226	107363	646.00	118.50	0.00	110.00	0.00	654.50	C
226	107391	650.00	333.00	0.00	130.00	73.00	780.00	C
226	107419	491.00	0.00	0.00	130.00	0.00	361.00	C
226	107444	780.00	160.00	0.00	130.00	30.00	780.00	C
226	107463	780.00	168.00	0.00	130.00	38.00	780.00	C
226	107499	651.00	124.00	0.00	110.00	5.00	660.00	C
226	107536	15.00	96.00	0.00	0.00	0.00	111.00	N
226	107554	281.50	118.00	0.00	130.00	0.00	269.50	C
226	107589	24.00	120.00	0.00	110.00	0.00	34.00	C
226	107623	780.00	170.50	0.00	130.00	40.50	780.00	C
226	107661	643.50	0.00	0.00	110.00	0.00	533.50	C
226	107680	215.00	92.00	0.00	130.00	0.00	177.00	C
226	107709	660.00	164.00	0.00	110.00	54.00	660.00	C
226	107740	660.00	0.00	0.00	110.00	0.00	550.00	C
226	107757	181.50	101.00	0.00	130.00	0.00	152.50	C
226	107761	100.00	0.00	0.00	0.00	0.00	100.00	N
226	107799	294.50	111.50	0.00	130.00	0.00	276.00	C
226	107824	306.50	112.00	0.00	110.00	0.00	308.50	C
226	107838	311.50	107.00	0.00	130.00	0.00	288.50	C
226	107856	212.50	82.50	0.00	110.00	0.00	185.00	C
226	107869	190.50	134.00	0.00	130.00	0.00	194.50	C
226	107881	214.00	86.50	0.00	130.00	0.00	170.50	C
226	107893	192.50	84.00	0.00	110.00	0.00	166.50	C
226	107918	302.00	90.00	0.00	110.00	0.00	282.00	C
226	107938	165.00	112.00	0.00	130.00	0.00	147.00	C
226	107972	279.50	113.00	0.00	120.00	0.00	272.50	C
226	107977	604.00	160.00	0.00	130.00	0.00	634.00	C
226	108007	324.00	117.50	0.00	110.00	0.00	331.50	C
226	108044	566.50	160.50	0.00	130.00	0.00	597.00	C
226	108071	71.50	151.50	0.00	130.00	0.00	93.00	C
226	108085	458.50	170.00	0.00	120.00	28.50	480.00	C
226	108093	514.50	164.00	0.00	130.00	0.00	548.50	C
226	108121	256.50	128.00	0.00	130.00	0.00	254.50	C
226	108133	404.00	43.00	0.00	110.00	0.00	337.00	C
226	108164	353.00	117.50	0.00	110.00	0.00	360.50	C
226	108188	111.50	52.50	60.00	130.00	0.00	94.00	C
226	108206	265.50	124.00	0.00	130.00	0.00	259.50	C
226	108209	85.50	34.00	0.00	110.00	0.00	9.50	C
226	108244	181.00	88.00	0.00	130.00	0.00	139.00	C
226	108254	413.50	150.00	0.00	130.00	0.00	433.50	C
226	108287	105.00	124.00	0.00	130.00	0.00	99.00	C
226	108298	234.00	58.00	0.00	110.00	0.00	182.00	C
226	108331	253.00	136.00	0.00	130.00	0.00	259.00	C
226	108346	239.50	98.00	0.00	130.00	0.00	207.50	C
226	108367	248.50	106.00	0.00	110.00	0.00	244.50	C
226	108389	340.00	146.00	0.00	110.00	0.00	376.00	C
226	108405	234.00	116.00	0.00	130.00	0.00	220.00	C
226	108413	166.00	0.00	0.00	110.00	0.00	56.00	C
226	108438	264.50	110.00	0.00	130.00	0.00	244.50	C
226	108456	146.00	90.00	0.00	0.00	0.00	236.00	N
226	108480	234.00	164.00	0.00	130.00	0.00	268.00	C
226	108484	132.50	102.00	0.00	110.00	0.00	124.50	C
226	108512	175.50	106.00	0.00	110.00	0.00	171.50	C
226	108534	48.00	75.50	0.00	0.00	0.00	123.50	N
226	108592	199.00	108.00	0.00	110.00	0.00	197.00	C
226	108613	192.00	119.50	0.00	130.00	0.00	181.50	C
226	108635	281.50	172.00	0.00	130.00	0.00	323.50	C
226	108672	190.00	128.00	0.00	120.00	0.00	198.00	C
226	108689	196.00	121.50	0.00	110.00	0.00	207.50	C
226	108708	178.50	105.50	0.00	0.00	0.00	284.00	N
226	108722	94.00	125.00	0.00	0.00	0.00	219.00	N
226	108759	93.00	130.50	0.00	0.00	0.00	223.50	N
226	108789	70.00	134.00	0.00	0.00	0.00	204.00	N
226	108822	106.00	156.00	0.00	0.00	0.00	262.00	N
226	108854	0.00	51.00	0.00	0.00	0.00	51.00	N
226	108868	0.00	102.00	0.00	0.00	0.00	102.00	N
226	108875	0.00	80.00	0.00	0.00	0.00	80.00	N
226	108888	0.00	107.00	0.00	0.00	0.00	107.00	N
227	100444	20.50	0.00	0.00	0.00	0.00	20.50	N
227	100466	560.50	121.50	0.00	130.00	0.00	552.00	C
227	100475	660.00	166.00	0.00	110.00	56.00	660.00	C
227	100478	660.00	172.00	0.00	110.00	62.00	660.00	C
227	100514	359.50	146.00	0.00	110.00	0.00	395.50	C
227	100546	329.50	144.00	0.00	130.00	0.00	343.50	C
227	100549	654.00	150.00	0.00	110.00	34.00	660.00	C
227	100572	548.50	124.00	0.00	130.00	0.00	542.50	C
227	100576	530.00	142.50	0.00	130.00	0.00	542.50	C
227	100604	305.00	106.00	0.00	110.00	0.00	301.00	C
227	100643	213.50	122.00	0.00	130.00	0.00	205.50	C
227	100668	16.50	132.00	0.00	130.00	0.00	18.50	C
227	100691	294.50	130.00	0.00	110.00	0.00	314.50	C
227	100698	341.50	134.00	0.00	130.00	0.00	345.50	C
227	100709	344.50	130.00	0.00	130.00	0.00	344.50	C
227	100748	588.00	122.00	0.00	130.00	0.00	580.00	C
227	100763	418.00	0.00	72.00	130.00	0.00	360.00	C
227	100786	96.00	68.00	0.00	130.00	0.00	34.00	C
227	100805	54.00	80.50	0.00	130.00	0.00	4.50	C
227	100844	61.50	0.00	0.00	0.00	0.00	61.50	N
227	100862	245.50	124.00	0.00	130.00	0.00	239.50	C
227	100897	435.00	111.50	0.00	110.00	0.00	436.50	C
227	100934	422.50	134.00	0.00	130.00	0.00	426.50	C
227	100953	66.00	156.00	0.00	110.00	0.00	112.00	C
227	100992	98.00	125.00	0.00	130.00	0.00	93.00	C
227	101015	130.50	138.00	0.00	110.00	0.00	158.50	C
227	101032	482.00	129.50	0.00	130.00	0.00	481.50	C
227	101073	435.50	130.00	0.00	130.00	0.00	435.50	C
227	101100	660.00	157.00	0.00	110.00	47.00	660.00	C
227	101131	611.50	125.50	0.00	110.00	0.00	627.00	C
227	101151	213.50	123.00	0.00	130.00	0.00	206.50	C
227	101173	634.50	122.00	0.00	130.00	0.00	626.50	C
227	101182	328.00	130.00	0.00	120.00	0.00	338.00	C
227	101218	474.00	32.00	0.00	130.00	0.00	376.00	C
227	101259	198.50	114.00	0.00	130.00	0.00	182.50	C
227	101285	660.00	169.50	0.00	110.00	59.50	660.00	C
227	101314	291.50	96.00	0.00	130.00	0.00	257.50	C
227	101346	780.00	166.00	0.00	130.00	36.00	780.00	C
227	101374	385.50	139.00	0.00	130.00	0.00	394.50	C
227	101387	240.50	176.00	0.00	130.00	0.00	286.50	C
227	101391	109.00	0.00	0.00	0.00	0.00	109.00	N
227	101423	589.50	134.00	0.00	110.00	0.00	613.50	C
227	101432	483.00	127.00	0.00	110.00	0.00	500.00	C
227	101446	683.00	0.00	0.00	130.00	0.00	553.00	C
227	101486	659.50	120.50	0.00	130.00	0.00	650.00	C
227	101490	723.00	138.00	0.00	130.00	0.00	731.00	C
227	101510	660.00	172.00	0.00	110.00	62.00	660.00	C
227	101528	41.50	0.00	0.00	0.00	0.00	41.50	N
227	101548	476.00	182.00	40.00	110.00	0.00	588.00	C
227	101557	419.50	140.00	0.00	120.00	0.00	439.50	C
227	101579	320.50	114.50	0.00	130.00	0.00	305.00	C
227	101603	399.00	118.50	0.00	110.00	0.00	407.50	C
227	101618	780.00	200.00	0.00	130.00	70.00	780.00	C
227	101653	689.50	151.00	0.00	130.00	0.00	710.50	C
227	101659	244.50	90.50	0.00	110.00	0.00	225.00	C
227	101663	12.00	267.50	0.00	110.00	0.00	169.50	C
227	101670	780.00	182.00	0.00	130.00	52.00	780.00	C
227	101685	50.50	0.00	0.00	0.00	0.00	50.50	N
227	101712	660.00	170.00	0.00	110.00	60.00	660.00	C
227	101749	528.00	114.00	0.00	130.00	0.00	512.00	C
227	101780	780.00	168.00	0.00	130.00	38.00	780.00	C
227	101784	47.50	26.00	0.00	0.00	0.00	73.50	N
227	101796	341.00	126.00	0.00	130.00	0.00	337.00	C
227	101830	92.50	68.00	0.00	130.00	0.00	30.50	C
227	101838	558.50	0.00	0.00	110.00	0.00	448.50	C
227	101871	102.50	93.50	0.00	110.00	0.00	86.00	C
227	101883	17.00	94.00	0.00	0.00	0.00	111.00	N
227	101886	87.50	108.00	0.00	110.00	0.00	85.50	C
227	101897	494.00	140.00	0.00	130.00	0.00	504.00	C
227	101938	665.00	127.50	0.00	130.00	0.00	662.50	C
227	101971	305.00	126.00	0.00	130.00	0.00	301.00	C
227	102001	123.50	133.00	0.00	130.00	0.00	126.50	C
227	102026	389.00	126.00	0.00	110.00	0.00	405.00	C
227	102054	487.50	132.00	0.00	130.00	0.00	489.50	C
227	102082	196.00	0.00	0.00	130.00	0.00	66.00	C
227	102098	286.00	130.00	0.00	120.00	0.00	296.00	C
227	102133	590.50	164.00	0.00	110.00	0.00	644.50	C
227	102160	686.50	133.50	0.00	130.00	0.00	690.00	C
227	102192	780.00	161.50	0.00	130.00	31.50	780.00	C
227	102203	378.50	134.00	0.00	110.00	0.00	402.50	C
227	102216	469.00	104.00	0.00	130.00	0.00	443.00	C
227	102234	780.00	188.00	0.00	130.00	58.00	780.00	C
227	102261	22.00	0.00	0.00	0.00	0.00	22.00	N
227	102291	15.00	191.00	0.00	110.00	0.00	96.00	C
227	102312	148.00	146.00	12.00	130.00	0.00	176.00	C
227	102325	462.00	122.00	0.00	130.00	0.00	454.00	C
227	102362	602.00	126.00	0.00	130.00	0.00	598.00	C
227	102382	753.00	120.00	0.00	130.00	0.00	743.00	C
227	102402	286.50	115.50	0.00	130.00	0.00	272.00	C
227	102434	96.50	0.00	0.00	0.00	0.00	96.50	N
227	102441	60.50	229.50	0.00	110.00	0.00	180.00	C
227	102469	89.50	0.00	0.00	0.00	0.00	89.50	N
227	102500	274.50	136.00	0.00	130.00	0.00	280.50	C
227	102516	660.00	132.00	0.00	110.00	22.00	660.00	C
227	102536	279.50	138.50	0.00	130.00	0.00	288.00	C
227	102541	249.50	120.00	0.00	130.00	0.00	239.50	C
227	102577	120.50	138.00	0.00	130.00	0.00	128.50	C
227	102612	60.00	0.00	0.00	0.00	0.00	60.00	N
227	102642	103.50	144.00	0.00	130.00	0.00	117.50	C
227	102682	164.50	102.00	0.00	130.00	0.00	136.50	C
227	102706	2.50	0.00	0.00	0.00	0.00	2.50	N
227	102711	222.00	170.00	0.00	130.00	0.00	262.00	C
227	102749	465.50	118.00	0.00	130.00	0.00	453.50	C
227	102770	633.00	140.00	0.00	110.00	3.00	660.00	C
227	102800	44.00	0.00	0.00	0.00	0.00	44.00	N
227	102803	780.00	170.00	0.00	130.00	40.00	780.00	C
227	102837	515.00	148.00	0.00	110.00	0.00	553.00	C
227	102876	43.50	0.00	0.00	0.00	0.00	43.50	N
227	102909	114.50	100.50	0.00	130.00	0.00	85.00	C
227	102950	377.00	135.00	0.00	110.00	0.00	402.00	C
227	102953	54.50	142.00	0.00	130.00	0.00	66.50	C
227	102964	536.00	138.00	0.00	110.00	0.00	564.00	C
227	102991	660.00	188.00	0.00	110.00	78.00	660.00	C
227	103017	169.50	112.00	0.00	130.00	0.00	151.50	C
227	103038	141.50	134.00	0.00	110.00	0.00	165.50	C
227	103047	780.00	191.50	0.00	130.00	61.50	780.00	C
227	103084	87.00	116.00	0.00	130.00	0.00	73.00	C
227	103115	359.50	142.00	0.00	130.00	0.00	371.50	C
227	103122	661.50	136.00	0.00	130.00	0.00	667.50	C
227	103139	202.00	0.00	0.00	130.00	0.00	72.00	C
227	103147	660.00	138.00	0.00	110.00	28.00	660.00	C
227	103172	51.50	0.00	0.00	0.00	0.00	51.50	N
227	103180	568.00	134.00	0.00	110.00	0.00	592.00	C
227	103194	586.00	120.00	0.00	130.00	0.00	576.00	C
227	103218	611.50	116.00	0.00	130.00	0.00	597.50	C
227	103235	263.00	104.00	0.00	130.00	0.00	237.00	C
227	103272	11.00	0.00	0.00	0.00	0.00	11.00	N
227	103298	65.50	94.00	0.00	130.00	0.00	29.50	C
227	103314	780.00	0.00	0.00	130.00	0.00	650.00	C
227	103353	695.50	146.00	0.00	130.00	0.00	711.50	C
227	103382	377.00	130.00	0.00	110.00	0.00	397.00	C
227	103396	527.00	36.00	0.00	130.00	0.00	433.00	C
227	103404	546.00	147.50	0.00	110.00	0.00	583.50	C
227	103417	292.00	128.00	0.00	130.00	0.00	290.00	C
227	103454	413.50	146.00	0.00	120.00	0.00	439.50	C
227	103470	511.50	131.50	0.00	130.00	0.00	513.00	C
227	103478	425.50	136.00	0.00	130.00	0.00	431.50	C
227	103503	660.00	145.00	0.00	110.00	35.00	660.00	C
227	103530	780.00	202.00	0.00	130.00	72.00	780.00	C
227	103555	448.00	124.00	0.00	110.00	0.00	462.00	C
227	103582	780.00	168.00	0.00	130.00	38.00	780.00	C
227	103605	480.00	182.00	0.00	120.00	62.00	480.00	C
227	103620	106.00	0.00	0.00	0.00	0.00	106.00	N
227	103643	72.50	98.00	0.00	130.00	0.00	40.50	C
227	103670	14.50	0.00	0.00	0.00	0.00	14.50	N
227	103707	41.00	0.00	0.00	0.00	0.00	41.00	N
227	103748	583.50	130.00	0.00	130.00	0.00	583.50	C
227	103773	456.50	146.00	0.00	120.00	2.50	480.00	C
227	103780	87.00	91.00	60.00	110.00	0.00	128.00	C
227	103810	102.50	98.00	0.00	130.00	0.00	70.50	C
227	103815	146.00	0.00	0.00	110.00	0.00	36.00	C
227	103841	620.00	120.00	0.00	130.00	0.00	610.00	C
227	103871	101.50	104.50	0.00	130.00	0.00	76.00	C
227	103881	281.50	112.00	0.00	130.00	0.00	263.50	C
227	103920	540.50	170.50	0.00	110.00	0.00	601.00	C
227	103940	65.00	0.00	0.00	0.00	0.00	65.00	N
227	103973	660.00	144.50	0.00	110.00	34.50	660.00	C
227	103984	117.50	104.00	0.00	120.00	0.00	101.50	C
227	104019	123.00	130.00	20.00	130.00	0.00	143.00	C
227	104034	275.00	143.00	0.00	110.00	0.00	308.00	C
227	104054	603.00	138.50	0.00	130.00	0.00	611.50	C
227	104070	660.00	130.00	0.00	110.00	20.00	660.00	C
227	104086	569.00	134.00	0.00	130.00	0.00	573.00	C
227	104091	426.50	98.00	0.00	110.00	0.00	414.50	C
227	104130	780.00	178.00	0.00	130.00	48.00	780.00	C
227	104157	69.50	119.50	0.00	130.00	0.00	59.00	C
227	104195	96.00	28.00	0.00	0.00	0.00	124.00	N
227	104230	71.00	138.00	0.00	130.00	0.00	79.00	C
227	104252	780.00	178.00	0.00	130.00	48.00	780.00	C
227	104274	546.50	144.00	0.00	110.00	0.00	580.50	C
227	104289	38.50	0.00	0.00	0.00	0.00	38.50	N
227	104320	384.50	142.00	0.00	130.00	0.00	396.50	C
227	104336	607.00	105.50	0.00	110.00	0.00	602.50	C
227	104346	44.00	125.50	0.00	130.00	0.00	39.50	C
227	104383	654.00	131.50	40.00	110.00	55.50	660.00	C
227	104410	480.00	162.00	0.00	120.00	42.00	480.00	C
227	104438	641.00	126.00	0.00	130.00	0.00	637.00	C
227	104453	670.00	120.00	0.00	130.00	0.00	660.00	C
227	104474	286.00	134.00	0.00	130.00	0.00	290.00	C
227	104485	780.00	184.00	0.00	130.00	54.00	780.00	C
227	104499	161.00	102.00	40.00	130.00	0.00	173.00	C
227	104523	660.00	100.00	0.00	110.00	0.00	650.00	C
227	104558	553.50	154.00	0.00	130.00	0.00	577.50	C
227	104567	117.50	148.00	0.00	130.00	0.00	135.50	C
227	104584	11.00	92.00	0.00	0.00	0.00	103.00	N
227	104614	97.50	0.00	0.00	0.00	0.00	97.50	N
227	104643	550.00	336.00	0.00	110.00	116.00	660.00	C
227	104670	108.00	124.00	0.00	130.00	0.00	102.00	C
227	104683	589.50	126.00	0.00	130.00	0.00	585.50	C
227	104708	302.00	133.50	0.00	130.00	0.00	305.50	C
227	104714	576.50	126.00	0.00	130.00	0.00	572.50	C
227	104731	780.00	190.00	0.00	130.00	60.00	780.00	C
227	104749	71.00	0.00	0.00	0.00	0.00	71.00	N
227	104757	552.50	106.00	0.00	130.00	0.00	528.50	C
227	104789	89.00	84.00	0.00	130.00	0.00	43.00	C
227	104829	780.00	174.00	0.00	130.00	44.00	780.00	C
227	104832	51.50	144.00	0.00	130.00	0.00	65.50	C
227	104871	661.00	130.00	0.00	130.00	0.00	661.00	C
227	104882	191.50	142.00	0.00	110.00	0.00	223.50	C
227	104901	38.00	0.00	0.00	0.00	0.00	38.00	N
227	104920	8.00	26.50	0.00	0.00	0.00	34.50	N
227	104955	621.00	100.00	0.00	110.00	0.00	611.00	C
227	104975	76.00	92.00	0.00	130.00	0.00	38.00	C
227	104984	27.50	0.00	0.00	0.00	0.00	27.50	N
227	104995	512.00	128.00	0.00	110.00	0.00	530.00	C
227	105029	660.00	111.50	0.00	110.00	1.50	660.00	C
227	105045	111.50	0.00	0.00	0.00	0.00	111.50	N
227	105064	573.50	104.00	0.00	130.00	0.00	547.50	C
227	105088	118.50	124.00	0.00	120.00	0.00	122.50	C
227	105125	632.50	132.00	0.00	130.00	0.00	634.50	C
227	105147	780.00	164.00	0.00	130.00	34.00	780.00	C
227	105166	131.00	172.00	0.00	130.00	0.00	173.00	C
227	105175	173.50	135.00	0.00	110.00	0.00	198.50	C
227	105188	102.50	0.00	0.00	0.00	0.00	102.50	N
227	105209	1.00	69.50	0.00	0.00	0.00	70.50	N
227	105243	267.00	80.50	0.00	110.00	0.00	237.50	C
227	105265	620.00	245.00	0.00	110.00	95.00	660.00	C
227	105280	21.50	0.00	0.00	0.00	0.00	21.50	N
227	105286	359.00	148.00	0.00	110.00	0.00	397.00	C
227	105304	68.00	105.50	0.00	130.00	0.00	43.50	C
227	105327	152.50	200.50	0.00	130.00	0.00	223.00	C
227	105352	719.50	128.50	0.00	130.00	0.00	718.00	C
227	105372	652.50	122.00	0.00	130.00	0.00	644.50	C
227	105393	466.50	112.00	0.00	120.00	0.00	458.50	C
227	105420	341.00	229.00	0.00	110.00	0.00	460.00	C
227	105438	649.00	142.00	0.00	110.00	21.00	660.00	C
227	105458	512.50	130.50	0.00	110.00	0.00	533.00	C
227	105476	106.00	94.00	0.00	120.00	0.00	80.00	C
227	105509	36.50	50.00	0.00	0.00	0.00	86.50	N
227	105533	224.50	122.50	0.00	130.00	0.00	217.00	C
227	105544	306.00	99.00	0.00	130.00	0.00	275.00	C
227	105566	780.00	168.00	0.00	130.00	38.00	780.00	C
227	105604	486.50	135.50	0.00	110.00	0.00	512.00	C
227	105615	68.00	132.00	0.00	110.00	0.00	90.00	C
227	105644	780.00	182.00	0.00	130.00	52.00	780.00	C
227	105660	119.00	0.00	0.00	0.00	0.00	119.00	N
227	105685	141.00	0.00	0.00	110.00	0.00	31.00	C
227	105707	308.00	150.00	0.00	130.00	0.00	328.00	C
227	105747	2.00	78.00	0.00	0.00	0.00	80.00	N
227	105776	643.50	104.00	0.00	110.00	0.00	637.50	C
227	105814	98.00	128.00	0.00	130.00	0.00	96.00	C
227	105834	177.50	122.50	0.00	120.00	0.00	180.00	C
227	105859	780.00	178.50	0.00	130.00	48.50	780.00	C
227	105886	39.00	110.00	0.00	130.00	0.00	19.00	C
227	105923	125.50	136.00	0.00	110.00	0.00	151.50	C
227	105939	63.00	111.00	0.00	130.00	0.00	44.00	C
227	105949	639.00	134.00	0.00	110.00	3.00	660.00	C
227	105989	459.00	134.00	0.00	130.00	0.00	463.00	C
227	106028	517.50	112.00	0.00	110.00	0.00	519.50	C
227	106046	780.00	172.00	0.00	130.00	42.00	780.00	C
227	106083	637.00	69.00	0.00	130.00	0.00	576.00	C
227	106105	405.50	81.50	0.00	110.00	0.00	377.00	C
227	106123	760.50	122.00	0.00	130.00	0.00	752.50	C
227	106145	92.00	102.00	0.00	130.00	0.00	64.00	C
227	106166	780.00	184.00	0.00	130.00	54.00	780.00	C
227	106192	245.50	169.00	0.00	110.00	0.00	304.50	C
227	106223	234.50	171.50	0.00	110.00	0.00	296.00	C
227	106244	780.00	176.00	0.00	130.00	46.00	780.00	C
227	106262	337.50	142.00	0.00	110.00	0.00	369.50	C
227	106283	455.00	110.00	0.00	120.00	0.00	445.00	C
227	106289	541.00	140.00	0.00	130.00	0.00	551.00	C
227	106294	707.50	136.00	0.00	130.00	0.00	713.50	C
227	106298	660.00	182.00	0.00	110.00	72.00	660.00	C
227	106313	435.00	140.00	0.00	120.00	0.00	455.00	C
227	106323	665.50	126.00	0.00	130.00	0.00	661.50	C
227	106362	780.00	186.00	0.00	130.00	56.00	780.00	C
227	106378	545.00	122.00	12.00	110.00	0.00	569.00	C
227	106411	271.00	112.00	0.00	130.00	0.00	253.00	C
227	106428	702.00	118.00	0.00	130.00	0.00	690.00	C
227	106431	326.00	160.00	-4.00	110.00	0.00	372.00	C
227	106456	780.00	182.00	0.00	130.00	52.00	780.00	C
227	106488	480.00	172.00	0.00	120.00	52.00	480.00	C
227	106507	483.50	159.50	0.00	130.00	0.00	513.00	C
227	106516	62.50	113.00	0.00	130.00	0.00	45.50	C
227	106538	527.00	110.00	0.00	110.00	0.00	527.00	C
227	106552	627.00	144.00	0.00	130.00	0.00	641.00	C
227	106578	486.50	118.00	0.00	130.00	0.00	474.50	C
227	106587	99.50	64.00	0.00	110.00	0.00	53.50	C
227	106591	105.00	34.00	0.00	110.00	0.00	29.00	C
227	106608	689.00	132.00	0.00	130.00	0.00	691.00	C
227	106629	41.50	127.50	0.00	130.00	0.00	39.00	C
227	106659	344.00	94.50	0.00	110.00	0.00	328.50	C
227	106667	162.50	156.00	0.00	130.00	0.00	188.50	C
227	106672	88.00	126.00	0.00	130.00	0.00	84.00	C
227	106683	600.00	144.00	0.00	130.00	0.00	614.00	C
227	106715	196.00	116.00	0.00	130.00	0.00	182.00	C
227	106726	652.00	136.00	0.00	110.00	18.00	660.00	C
227	106738	238.00	116.00	0.00	110.00	0.00	244.00	C
227	106750	454.00	134.00	0.00	120.00	0.00	468.00	C
227	106775	227.00	135.00	0.00	130.00	0.00	232.00	C
227	106806	660.00	192.00	0.00	110.00	82.00	660.00	C
227	106834	655.00	128.00	0.00	110.00	13.00	660.00	C
227	106875	636.00	142.00	0.00	110.00	8.00	660.00	C
227	106886	342.50	87.00	0.00	130.00	0.00	299.50	C
227	106919	780.00	172.00	0.00	130.00	42.00	780.00	C
227	106953	780.00	174.00	0.00	130.00	44.00	780.00	C
227	106962	490.50	136.00	0.00	110.00	0.00	516.50	C
227	106990	63.00	40.00	0.00	0.00	0.00	103.00	N
227	107009	375.50	130.00	0.00	120.00	0.00	385.50	C
227	107037	504.00	136.00	0.00	130.00	0.00	510.00	C
227	107041	383.50	134.00	0.00	130.00	0.00	387.50	C
227	107050	23.00	106.00	0.00	110.00	0.00	19.00	C
227	107076	98.00	160.00	0.00	110.00	0.00	148.00	C
227	107086	780.00	190.00	0.00	130.00	60.00	780.00	C
227	107107	283.00	124.00	0.00	130.00	0.00	277.00	C
227	107135	57.50	80.50	0.00	110.00	0.00	28.00	C
227	107138	358.00	114.00	0.00	120.00	0.00	352.00	C
227	107153	57.00	0.00	0.00	0.00	0.00	57.00	N
227	107174	579.50	129.50	0.00	130.00	0.00	579.00	C
227	107206	194.00	125.00	0.00	130.00	0.00	189.00	C
227	107228	601.50	138.00	0.00	110.00	0.00	629.50	C
227	107267	54.50	0.00	0.00	0.00	0.00	54.50	N
227	107295	73.00	129.50	0.00	130.00	0.00	72.50	C
227	107314	366.50	116.00	0.00	130.00	0.00	352.50	C
227	107325	140.50	112.00	0.00	130.00	0.00	122.50	C
227	107363	654.50	136.00	0.00	110.00	20.50	660.00	C
227	107391	780.00	180.00	0.00	130.00	50.00	780.00	C
227	107419	361.00	112.00	0.00	130.00	0.00	343.00	C
227	107444	780.00	184.00	0.00	130.00	54.00	780.00	C
227	107463	780.00	107.00	0.00	130.00	0.00	757.00	C
227	107499	660.00	164.00	0.00	110.00	54.00	660.00	C
227	107536	111.00	138.00	0.00	130.00	0.00	119.00	C
227	107554	269.50	117.50	0.00	130.00	0.00	257.00	C
227	107589	34.00	96.00	0.00	110.00	0.00	20.00	C
227	107623	780.00	168.00	0.00	130.00	38.00	780.00	C
227	107661	533.50	238.00	0.00	110.00	1.50	660.00	C
227	107680	177.00	128.50	0.00	130.00	0.00	175.50	C
227	107709	660.00	176.00	0.00	110.00	66.00	660.00	C
227	107740	550.00	240.00	0.00	110.00	20.00	660.00	C
227	107757	152.50	148.00	0.00	130.00	0.00	170.50	C
227	107761	100.00	0.00	0.00	0.00	0.00	100.00	N
227	107799	276.00	136.00	0.00	130.00	0.00	282.00	C
227	107824	308.50	120.00	0.00	110.00	0.00	318.50	C
227	107838	288.50	116.00	0.00	130.00	0.00	274.50	C
227	107856	185.00	84.00	0.00	110.00	0.00	159.00	C
227	107869	194.50	118.00	0.00	130.00	0.00	182.50	C
227	107881	170.50	92.00	0.00	130.00	0.00	132.50	C
227	107893	166.50	0.00	0.00	110.00	0.00	56.50	C
227	107918	282.00	116.00	0.00	110.00	0.00	288.00	C
227	107938	147.00	118.00	0.00	130.00	0.00	135.00	C
227	107972	272.50	153.00	0.00	120.00	0.00	305.50	C
227	107977	634.00	187.00	0.00	130.00	0.00	691.00	C
227	108007	331.50	110.00	0.00	110.00	0.00	331.50	C
227	108044	597.00	184.00	0.00	130.00	0.00	651.00	C
227	108071	93.00	82.00	0.00	130.00	0.00	45.00	C
227	108085	480.00	178.00	0.00	120.00	58.00	480.00	C
227	108093	548.50	174.00	0.00	130.00	0.00	592.50	C
227	108121	254.50	0.00	0.00	130.00	0.00	124.50	C
227	108133	337.00	215.00	0.00	110.00	0.00	442.00	C
227	108164	360.50	132.50	0.00	110.00	0.00	383.00	C
227	108188	94.00	145.50	0.00	130.00	0.00	109.50	C
227	108206	259.50	140.00	0.00	130.00	0.00	269.50	C
227	108209	9.50	0.00	0.00	0.00	0.00	9.50	N
227	108244	139.00	62.00	0.00	130.00	0.00	71.00	C
227	108254	433.50	188.00	0.00	130.00	0.00	491.50	C
227	108287	99.00	128.00	0.00	130.00	0.00	97.00	C
227	108298	182.00	174.00	0.00	110.00	0.00	246.00	C
227	108331	259.00	126.00	0.00	130.00	0.00	255.00	C
227	108346	207.50	142.00	0.00	130.00	0.00	219.50	C
227	108367	244.50	136.00	0.00	110.00	0.00	270.50	C
227	108389	376.00	162.00	0.00	110.00	0.00	428.00	C
227	108405	220.00	138.00	0.00	130.00	0.00	228.00	C
227	108413	56.00	226.00	0.00	110.00	0.00	172.00	C
227	108438	244.50	106.00	0.00	130.00	0.00	220.50	C
227	108456	236.00	120.00	0.00	110.00	0.00	246.00	C
227	108480	268.00	186.00	0.00	130.00	0.00	324.00	C
227	108484	124.50	130.00	0.00	110.00	0.00	144.50	C
227	108512	171.50	112.00	0.00	110.00	0.00	173.50	C
227	108534	123.50	134.00	0.00	0.00	0.00	257.50	N
227	108592	197.00	122.00	0.00	110.00	0.00	209.00	C
227	108613	181.50	140.00	0.00	130.00	0.00	191.50	C
227	108635	323.50	182.00	0.00	130.00	0.00	375.50	C
227	108672	198.00	147.50	0.00	120.00	0.00	225.50	C
227	108689	207.50	146.00	0.00	110.00	0.00	243.50	C
227	108708	284.00	124.00	0.00	130.00	0.00	278.00	C
227	108722	219.00	128.00	0.00	110.00	0.00	237.00	C
227	108759	223.50	148.00	0.00	130.00	0.00	241.50	C
227	108789	204.00	124.00	0.00	130.00	0.00	198.00	C
227	108822	262.00	162.00	0.00	130.00	0.00	294.00	C
227	108854	51.00	124.00	0.00	0.00	0.00	175.00	N
227	108868	102.00	190.00	0.00	110.00	0.00	182.00	C
227	108875	80.00	96.00	0.00	0.00	0.00	176.00	N
227	108888	107.00	96.00	0.00	0.00	0.00	203.00	N
227	108924	0.00	88.50	0.00	0.00	0.00	88.50	N
227	108936	0.00	101.50	0.00	0.00	0.00	101.50	N
228	100444	20.50	0.00	0.00	0.00	0.00	20.50	N
228	100466	552.00	0.00	0.00	130.00	0.00	422.00	C
228	100475	660.00	168.00	0.00	110.00	168.00	550.00	C
228	100478	660.00	155.50	0.00	110.00	155.50	550.00	C
228	100514	395.50	150.00	0.00	110.00	0.00	435.50	C
228	100546	343.50	120.00	0.00	130.00	0.00	333.50	C
228	100549	660.00	124.00	0.00	110.00	124.00	550.00	C
228	100572	542.50	140.00	0.00	130.00	0.00	552.50	C
228	100576	542.50	166.00	0.00	130.00	0.00	578.50	C
228	100604	301.00	114.00	0.00	110.00	0.00	305.00	C
228	100643	205.50	147.00	0.00	130.00	0.00	222.50	C
228	100668	18.50	0.00	0.00	0.00	0.00	18.50	N
228	100691	314.50	144.00	0.00	110.00	0.00	348.50	C
228	100698	345.50	140.00	0.00	130.00	0.00	355.50	C
228	100709	344.50	117.00	0.00	130.00	0.00	331.50	C
228	100748	580.00	134.00	0.00	130.00	0.00	584.00	C
228	100763	360.00	0.00	0.00	130.00	0.00	230.00	C
228	100786	34.00	91.50	0.00	0.00	0.00	125.50	N
228	100805	4.50	162.00	0.00	130.00	0.00	36.50	C
228	100844	61.50	0.00	0.00	0.00	0.00	61.50	N
228	100862	239.50	111.00	0.00	130.00	0.00	220.50	C
228	100897	436.50	129.00	0.00	110.00	0.00	455.50	C
228	100934	426.50	118.00	0.00	130.00	0.00	414.50	C
228	100953	112.00	172.00	0.00	110.00	0.00	174.00	C
228	100992	93.00	150.00	0.00	130.00	0.00	113.00	C
228	101015	158.50	130.00	0.00	110.00	0.00	178.50	C
228	101032	481.50	98.50	0.00	130.00	0.00	450.00	C
228	101073	435.50	134.00	0.00	130.00	0.00	439.50	C
228	101100	660.00	146.00	0.00	110.00	146.00	550.00	C
228	101131	627.00	134.00	0.00	110.00	101.00	550.00	C
228	101151	206.50	82.00	0.00	130.00	0.00	158.50	C
228	101173	626.50	136.00	0.00	130.00	0.00	632.50	C
228	101182	338.00	161.00	0.00	120.00	19.00	360.00	C
228	101218	376.00	240.00	0.00	130.00	0.00	486.00	C
228	101259	182.50	108.00	0.00	130.00	0.00	160.50	C
228	101285	660.00	164.00	0.00	110.00	164.00	550.00	C
228	101314	257.50	149.00	0.00	130.00	0.00	276.50	C
228	101346	780.00	188.00	0.00	130.00	188.00	650.00	C
228	101374	394.50	142.00	0.00	130.00	0.00	406.50	C
228	101387	286.50	164.00	10.00	130.00	0.00	330.50	C
228	101391	109.00	0.00	0.00	0.00	0.00	109.00	N
228	101423	613.50	146.00	0.00	110.00	99.50	550.00	C
228	101432	500.00	176.00	0.00	110.00	16.00	550.00	C
228	101446	553.00	135.50	0.00	130.00	0.00	558.50	C
228	101486	650.00	150.00	0.00	130.00	20.00	650.00	C
228	101490	731.00	179.50	0.00	130.00	130.50	650.00	C
228	101510	660.00	172.00	0.00	110.00	172.00	550.00	C
228	101528	41.50	0.00	0.00	0.00	0.00	41.50	N
228	101548	588.00	208.00	0.00	110.00	136.00	550.00	C
228	101557	439.50	138.00	0.00	120.00	97.50	360.00	C
228	101579	305.00	146.00	0.00	130.00	0.00	321.00	C
228	101603	407.50	135.50	0.00	110.00	0.00	433.00	C
228	101618	780.00	0.00	0.00	130.00	0.00	650.00	C
228	101653	710.50	134.00	0.00	130.00	64.50	650.00	C
228	101659	225.00	136.00	0.00	110.00	0.00	251.00	C
228	101663	169.50	0.00	0.00	110.00	0.00	59.50	C
228	101670	780.00	184.00	0.00	130.00	184.00	650.00	C
228	101685	50.50	121.50	0.00	130.00	0.00	42.00	C
228	101712	660.00	190.50	0.00	110.00	190.50	550.00	C
228	101749	512.00	188.50	0.00	130.00	0.00	570.50	C
228	101780	780.00	166.00	0.00	130.00	166.00	650.00	C
228	101784	73.50	42.00	0.00	0.00	0.00	115.50	N
228	101796	337.00	134.00	0.00	130.00	0.00	341.00	C
228	101830	30.50	32.00	0.00	0.00	0.00	62.50	N
228	101838	448.50	0.00	0.00	110.00	0.00	338.50	C
228	101871	86.00	148.00	0.00	110.00	0.00	124.00	C
228	101883	111.00	0.00	0.00	0.00	0.00	111.00	N
228	101886	85.50	0.00	0.00	0.00	0.00	85.50	N
228	101897	504.00	162.50	0.00	130.00	0.00	536.50	C
228	101938	662.50	141.50	0.00	130.00	24.00	650.00	C
228	101971	301.00	0.00	0.00	130.00	0.00	171.00	C
228	102001	126.50	0.00	0.00	0.00	0.00	126.50	N
228	102026	405.00	0.00	60.00	110.00	0.00	355.00	C
228	102054	489.50	0.00	0.00	130.00	0.00	359.50	C
228	102082	66.00	186.00	0.00	130.00	0.00	122.00	C
228	102098	296.00	168.00	0.00	120.00	0.00	344.00	C
228	102133	644.50	136.00	0.00	110.00	120.50	550.00	C
228	102160	690.00	156.50	0.00	130.00	66.50	650.00	C
228	102192	780.00	188.00	0.00	130.00	188.00	650.00	C
228	102203	402.50	104.00	0.00	110.00	0.00	396.50	C
228	102216	443.00	96.00	0.00	130.00	0.00	409.00	C
228	102234	780.00	196.00	0.00	130.00	196.00	650.00	C
228	102261	22.00	0.00	0.00	0.00	0.00	22.00	N
228	102291	96.00	142.00	0.00	110.00	0.00	128.00	C
228	102312	176.00	162.00	0.00	130.00	0.00	208.00	C
228	102325	454.00	170.00	0.00	130.00	0.00	494.00	C
228	102362	598.00	0.00	0.00	130.00	0.00	468.00	C
228	102382	743.00	125.00	0.00	130.00	88.00	650.00	C
228	102402	272.00	0.00	0.00	130.00	0.00	142.00	C
228	102434	96.50	0.00	0.00	0.00	0.00	96.50	N
228	102441	180.00	72.00	0.00	110.00	0.00	142.00	C
228	102469	89.50	0.00	0.00	0.00	0.00	89.50	N
228	102500	280.50	131.50	0.00	130.00	0.00	282.00	C
228	102516	660.00	138.00	0.00	110.00	138.00	550.00	C
228	102536	288.00	149.00	0.00	130.00	0.00	307.00	C
228	102541	239.50	116.00	0.00	130.00	0.00	225.50	C
228	102577	128.50	0.00	0.00	0.00	0.00	128.50	N
228	102612	60.00	0.00	0.00	0.00	0.00	60.00	N
228	102642	117.50	107.00	0.00	130.00	0.00	94.50	C
228	102682	136.50	114.50	0.00	130.00	0.00	121.00	C
228	102706	2.50	0.00	0.00	0.00	0.00	2.50	N
228	102711	262.00	111.00	241.00	130.00	0.00	484.00	C
228	102749	453.50	133.50	0.00	130.00	0.00	457.00	C
228	102770	660.00	128.00	0.00	110.00	128.00	550.00	C
228	102800	44.00	0.00	0.00	0.00	0.00	44.00	N
228	102803	780.00	172.00	0.00	130.00	172.00	650.00	C
228	102837	553.00	98.00	0.00	110.00	0.00	541.00	C
228	102876	43.50	0.00	0.00	0.00	0.00	43.50	N
228	102909	85.00	100.00	0.00	130.00	0.00	55.00	C
228	102950	402.00	122.00	0.00	110.00	0.00	414.00	C
228	102953	66.50	152.00	0.00	130.00	0.00	88.50	C
228	102964	564.00	161.50	0.00	110.00	65.50	550.00	C
228	102991	660.00	196.00	0.00	110.00	196.00	550.00	C
228	103017	151.50	130.00	0.00	130.00	0.00	151.50	C
228	103038	165.50	93.00	0.00	110.00	0.00	148.50	C
228	103047	780.00	182.00	0.00	130.00	182.00	650.00	C
228	103084	73.00	0.00	0.00	0.00	0.00	73.00	N
228	103115	371.50	124.00	0.00	130.00	0.00	365.50	C
228	103122	667.50	134.50	0.00	130.00	22.00	650.00	C
228	103139	72.00	183.50	0.00	130.00	0.00	125.50	C
228	103147	660.00	126.00	0.00	110.00	126.00	550.00	C
228	103172	51.50	0.00	0.00	0.00	0.00	51.50	N
228	103180	592.00	140.00	0.00	110.00	72.00	550.00	C
228	103194	576.00	131.00	0.00	130.00	0.00	577.00	C
228	103218	597.50	0.00	0.00	130.00	0.00	467.50	C
228	103235	237.00	108.00	0.00	130.00	0.00	215.00	C
228	103272	11.00	50.00	0.00	0.00	0.00	61.00	N
228	103298	29.50	0.00	0.00	0.00	0.00	29.50	N
228	103314	650.00	362.00	0.00	130.00	232.00	650.00	C
228	103353	711.50	170.00	0.00	130.00	101.50	650.00	C
228	103382	397.00	148.00	0.00	110.00	0.00	435.00	C
228	103396	433.00	220.00	0.00	130.00	0.00	523.00	C
228	103404	583.50	152.00	0.00	110.00	75.50	550.00	C
228	103417	290.00	163.00	0.00	130.00	0.00	323.00	C
228	103454	439.50	156.00	20.00	120.00	135.50	360.00	C
228	103470	513.00	144.00	0.00	130.00	0.00	527.00	C
228	103478	431.50	128.00	0.00	130.00	0.00	429.50	C
228	103503	660.00	138.00	0.00	110.00	138.00	550.00	C
228	103530	780.00	178.00	0.00	130.00	178.00	650.00	C
228	103555	462.00	158.00	0.00	110.00	0.00	510.00	C
228	103582	780.00	168.00	0.00	130.00	168.00	650.00	C
228	103605	480.00	172.00	0.00	120.00	172.00	360.00	C
228	103620	106.00	0.00	0.00	0.00	0.00	106.00	N
228	103643	40.50	117.00	0.00	130.00	0.00	27.50	C
228	103670	14.50	0.00	72.00	0.00	0.00	86.50	N
228	103707	41.00	0.00	0.00	0.00	0.00	41.00	N
228	103748	583.50	130.00	0.00	130.00	0.00	583.50	C
228	103773	480.00	162.00	0.00	120.00	162.00	360.00	C
228	103780	128.00	0.00	0.00	110.00	0.00	18.00	C
228	103810	70.50	0.00	0.00	0.00	0.00	70.50	N
228	103815	36.00	0.00	0.00	0.00	0.00	36.00	N
228	103841	610.00	164.00	0.00	130.00	0.00	644.00	C
228	103871	76.00	135.50	0.00	130.00	0.00	81.50	C
228	103881	263.50	114.50	0.00	130.00	0.00	248.00	C
228	103920	601.00	160.50	0.00	110.00	101.50	550.00	C
228	103940	65.00	120.00	0.00	110.00	0.00	75.00	C
228	103973	660.00	140.00	0.00	110.00	140.00	550.00	C
228	103984	101.50	0.00	0.00	0.00	0.00	101.50	N
228	104019	143.00	190.00	0.00	130.00	0.00	203.00	C
228	104034	308.00	0.00	70.00	110.00	0.00	268.00	C
228	104054	611.50	141.00	0.00	130.00	0.00	622.50	C
228	104070	660.00	146.00	0.00	110.00	146.00	550.00	C
228	104086	573.00	113.00	0.00	130.00	0.00	556.00	C
228	104091	414.50	128.00	0.00	110.00	0.00	432.50	C
228	104130	780.00	172.00	0.00	130.00	172.00	650.00	C
228	104157	59.00	154.50	0.00	130.00	0.00	83.50	C
228	104195	124.00	0.00	0.00	0.00	0.00	124.00	N
228	104230	79.00	128.00	0.00	130.00	0.00	77.00	C
228	104252	780.00	151.00	0.00	130.00	151.00	650.00	C
228	104274	580.50	154.00	0.00	110.00	74.50	550.00	C
228	104289	38.50	0.00	0.00	0.00	0.00	38.50	N
228	104320	396.50	0.00	0.00	130.00	0.00	266.50	C
228	104336	602.50	138.00	0.00	110.00	80.50	550.00	C
228	104346	39.50	80.00	0.00	0.00	0.00	119.50	N
228	104383	660.00	0.00	0.00	110.00	0.00	550.00	C
228	104410	480.00	183.50	0.00	120.00	183.50	360.00	C
228	104438	637.00	154.00	0.00	130.00	11.00	650.00	C
228	104453	660.00	158.00	0.00	130.00	38.00	650.00	C
228	104474	290.00	90.00	0.00	130.00	0.00	250.00	C
228	104485	780.00	0.00	0.00	130.00	0.00	650.00	C
228	104499	173.00	120.50	20.00	130.00	0.00	183.50	C
228	104523	650.00	144.00	0.00	110.00	134.00	550.00	C
228	104558	577.50	126.00	0.00	130.00	0.00	573.50	C
228	104567	135.50	0.00	0.00	130.00	0.00	5.50	C
228	104584	103.00	0.00	0.00	0.00	0.00	103.00	N
228	104614	97.50	0.00	0.00	0.00	0.00	97.50	N
228	104643	660.00	0.00	0.00	110.00	0.00	550.00	C
228	104670	102.00	122.00	0.00	130.00	0.00	94.00	C
228	104683	585.50	148.00	0.00	130.00	0.00	603.50	C
228	104708	305.50	144.00	0.00	130.00	0.00	319.50	C
228	104714	572.50	0.00	0.00	130.00	0.00	442.50	C
228	104731	780.00	0.00	0.00	130.00	0.00	650.00	C
228	104749	71.00	0.00	0.00	0.00	0.00	71.00	N
228	104757	528.50	108.00	0.00	130.00	0.00	506.50	C
228	104789	43.00	125.50	0.00	130.00	0.00	38.50	C
228	104829	780.00	184.50	0.00	130.00	184.50	650.00	C
228	104832	65.50	144.00	0.00	130.00	0.00	79.50	C
228	104871	661.00	120.00	0.00	130.00	1.00	650.00	C
228	104882	223.50	104.00	0.00	110.00	0.00	217.50	C
228	104901	38.00	0.00	0.00	0.00	0.00	38.00	N
228	104920	34.50	0.00	0.00	0.00	0.00	34.50	N
228	104955	611.00	118.50	0.00	110.00	69.50	550.00	C
228	104975	38.00	0.00	0.00	0.00	0.00	38.00	N
228	104984	27.50	0.00	0.00	0.00	0.00	27.50	N
228	104995	530.00	130.00	0.00	110.00	0.00	550.00	C
228	105029	660.00	128.00	0.00	110.00	128.00	550.00	C
228	105045	111.50	0.00	0.00	0.00	0.00	111.50	N
228	105064	547.50	148.00	0.00	130.00	0.00	565.50	C
228	105088	122.50	0.00	0.00	120.00	0.00	2.50	C
228	105125	634.50	164.00	160.00	130.00	178.50	650.00	C
228	105147	780.00	202.00	0.00	130.00	202.00	650.00	C
228	105166	173.00	141.50	0.00	130.00	0.00	184.50	C
228	105175	198.50	196.00	0.00	110.00	0.00	284.50	C
228	105188	102.50	0.00	0.00	0.00	0.00	102.50	N
228	105209	70.50	0.00	0.00	0.00	0.00	70.50	N
228	105243	237.50	128.00	0.00	110.00	0.00	255.50	C
228	105265	660.00	203.00	0.00	110.00	203.00	550.00	C
228	105280	21.50	68.00	96.00	130.00	0.00	55.50	C
228	105286	397.00	80.00	0.00	110.00	0.00	367.00	C
228	105304	43.50	98.00	0.00	130.00	0.00	11.50	C
228	105327	223.00	137.00	0.00	130.00	0.00	230.00	C
228	105352	718.00	136.00	0.00	130.00	74.00	650.00	C
228	105372	644.50	0.00	0.00	130.00	0.00	514.50	C
228	105393	458.50	126.00	0.00	120.00	104.50	360.00	C
228	105420	460.00	0.00	0.00	110.00	0.00	350.00	C
228	105438	660.00	136.00	0.00	110.00	136.00	550.00	C
228	105458	533.00	170.00	0.00	110.00	43.00	550.00	C
228	105476	80.00	0.00	0.00	0.00	0.00	80.00	N
228	105509	86.50	136.00	0.00	110.00	0.00	112.50	C
228	105533	217.00	0.00	96.00	130.00	0.00	183.00	C
228	105544	275.00	134.00	-134.00	130.00	0.00	145.00	C
228	105566	780.00	169.00	80.00	130.00	249.00	650.00	C
228	105604	512.00	156.00	0.00	110.00	8.00	550.00	C
228	105615	90.00	148.00	0.00	110.00	0.00	128.00	C
228	105644	780.00	194.00	0.00	130.00	194.00	650.00	C
228	105660	119.00	0.00	0.00	0.00	0.00	119.00	N
228	105685	31.00	144.50	0.00	110.00	0.00	65.50	C
228	105707	328.00	136.00	0.00	130.00	0.00	334.00	C
228	105747	80.00	0.00	0.00	0.00	0.00	80.00	N
228	105776	637.50	148.00	0.00	110.00	125.50	550.00	C
228	105814	96.00	84.00	0.00	130.00	0.00	50.00	C
228	105834	180.00	134.50	0.00	120.00	0.00	194.50	C
228	105859	780.00	178.00	0.00	130.00	178.00	650.00	C
228	105886	19.00	104.00	0.00	0.00	0.00	123.00	N
228	105923	151.50	170.00	0.00	110.00	0.00	211.50	C
228	105939	44.00	121.50	0.00	130.00	0.00	35.50	C
228	105949	660.00	152.00	0.00	110.00	152.00	550.00	C
228	105989	463.00	130.00	0.00	130.00	0.00	463.00	C
228	106028	519.50	140.00	-16.00	110.00	0.00	533.50	C
228	106046	780.00	196.00	0.00	130.00	196.00	650.00	C
228	106083	576.00	170.50	0.00	130.00	0.00	616.50	C
228	106105	377.00	139.50	0.00	110.00	0.00	406.50	C
228	106123	752.50	176.00	60.00	130.00	208.50	650.00	C
228	106145	64.00	99.50	0.00	130.00	0.00	33.50	C
228	106166	780.00	182.00	0.00	130.00	182.00	650.00	C
228	106192	304.50	94.00	0.00	110.00	0.00	288.50	C
228	106223	296.00	116.00	0.00	110.00	0.00	302.00	C
228	106244	780.00	172.00	0.00	130.00	172.00	650.00	C
228	106262	369.50	136.00	0.00	110.00	0.00	395.50	C
228	106283	445.00	144.00	0.00	120.00	109.00	360.00	C
228	106289	551.00	0.00	0.00	130.00	0.00	421.00	C
228	106294	713.50	170.00	0.00	130.00	103.50	650.00	C
228	106298	660.00	176.00	0.00	110.00	176.00	550.00	C
228	106313	455.00	147.50	0.00	120.00	122.50	360.00	C
228	106323	661.50	158.00	0.00	130.00	39.50	650.00	C
228	106362	780.00	186.00	0.00	130.00	186.00	650.00	C
228	106378	569.00	140.00	0.00	110.00	49.00	550.00	C
228	106411	253.00	160.00	0.00	130.00	0.00	283.00	C
228	106428	690.00	132.00	0.00	130.00	42.00	650.00	C
228	106431	372.00	153.50	0.00	110.00	0.00	415.50	C
228	106456	780.00	190.00	0.00	130.00	190.00	650.00	C
228	106488	480.00	214.00	0.00	120.00	214.00	360.00	C
228	106507	513.00	140.00	0.00	130.00	0.00	523.00	C
228	106516	45.50	62.00	0.00	0.00	0.00	107.50	N
228	106538	527.00	150.00	0.00	110.00	17.00	550.00	C
228	106552	641.00	122.00	0.00	130.00	0.00	633.00	C
228	106578	474.50	164.00	0.00	130.00	0.00	508.50	C
228	106587	53.50	0.00	0.00	0.00	0.00	53.50	N
228	106591	29.00	26.00	0.00	0.00	0.00	55.00	N
228	106608	691.00	116.00	132.00	130.00	159.00	650.00	C
228	106629	39.00	128.00	-8.00	130.00	0.00	29.00	C
228	106659	328.50	120.50	0.00	110.00	0.00	339.00	C
228	106667	188.50	140.00	0.00	130.00	0.00	198.50	C
228	106672	84.00	92.00	0.00	130.00	0.00	46.00	C
228	106683	614.00	0.00	0.00	130.00	0.00	484.00	C
228	106715	182.00	140.00	0.00	130.00	0.00	192.00	C
228	106726	660.00	136.00	0.00	110.00	136.00	550.00	C
228	106738	244.00	122.00	0.00	110.00	0.00	256.00	C
228	106750	468.00	118.50	0.00	120.00	106.50	360.00	C
228	106775	232.00	134.50	0.00	130.00	0.00	236.50	C
228	106806	660.00	162.00	0.00	110.00	162.00	550.00	C
228	106834	660.00	149.50	0.00	110.00	149.50	550.00	C
228	106875	660.00	134.00	0.00	110.00	134.00	550.00	C
228	106886	299.50	207.00	0.00	130.00	0.00	376.50	C
228	106919	780.00	0.00	0.00	130.00	0.00	650.00	C
228	106953	780.00	202.00	0.00	130.00	202.00	650.00	C
228	106962	516.50	124.00	0.00	110.00	0.00	530.50	C
228	106990	103.00	54.00	0.00	130.00	0.00	27.00	C
228	107009	385.50	146.50	0.00	120.00	52.00	360.00	C
228	107037	510.00	140.00	0.00	130.00	0.00	520.00	C
228	107041	387.50	179.00	0.00	130.00	0.00	436.50	C
228	107050	19.00	32.00	0.00	0.00	0.00	51.00	N
228	107076	148.00	112.00	0.00	110.00	0.00	150.00	C
228	107086	780.00	180.00	0.00	130.00	180.00	650.00	C
228	107107	277.00	148.00	0.00	130.00	0.00	295.00	C
228	107135	28.00	0.00	0.00	0.00	0.00	28.00	N
228	107138	352.00	158.00	0.00	120.00	30.00	360.00	C
228	107153	57.00	134.00	0.00	110.00	0.00	81.00	C
228	107174	579.00	130.00	0.00	130.00	0.00	579.00	C
228	107206	189.00	116.00	0.00	130.00	0.00	175.00	C
228	107228	629.50	152.00	0.00	110.00	121.50	550.00	C
228	107267	54.50	0.00	0.00	0.00	0.00	54.50	N
228	107295	72.50	117.50	0.00	130.00	0.00	60.00	C
228	107314	352.50	116.00	0.00	130.00	0.00	338.50	C
228	107325	122.50	137.00	0.00	130.00	0.00	129.50	C
228	107363	660.00	132.00	0.00	110.00	132.00	550.00	C
228	107391	780.00	184.00	0.00	130.00	184.00	650.00	C
228	107419	343.00	108.00	0.00	130.00	0.00	321.00	C
228	107444	780.00	178.00	0.00	130.00	178.00	650.00	C
228	107463	757.00	237.00	0.00	130.00	214.00	650.00	C
228	107499	660.00	127.00	0.00	110.00	127.00	550.00	C
228	107536	119.00	0.00	0.00	0.00	0.00	119.00	N
228	107554	257.00	150.00	0.00	130.00	0.00	277.00	C
228	107589	20.00	124.00	0.00	110.00	0.00	34.00	C
228	107623	780.00	172.00	0.00	130.00	172.00	650.00	C
228	107661	660.00	0.00	0.00	110.00	0.00	550.00	C
228	107680	175.50	157.00	0.00	130.00	0.00	202.50	C
228	107709	660.00	203.50	0.00	110.00	203.50	550.00	C
228	107740	660.00	0.00	60.00	110.00	60.00	550.00	C
228	107757	170.50	136.00	0.00	130.00	0.00	176.50	C
228	107761	100.00	0.00	0.00	0.00	0.00	100.00	N
228	107799	282.00	160.50	0.00	130.00	0.00	312.50	C
228	107824	318.50	320.00	64.00	110.00	42.50	550.00	C
228	107838	274.50	150.00	0.00	130.00	0.00	294.50	C
228	107856	159.00	152.00	0.00	110.00	0.00	201.00	C
228	107869	182.50	136.00	0.00	130.00	0.00	188.50	C
228	107881	132.50	0.00	112.00	130.00	0.00	114.50	C
228	107893	56.50	124.00	0.00	110.00	0.00	70.50	C
228	107918	288.00	114.00	0.00	110.00	0.00	292.00	C
228	107938	135.00	118.50	0.00	130.00	0.00	123.50	C
228	107972	305.50	138.00	0.00	120.00	0.00	323.50	C
228	107977	691.00	182.00	0.00	130.00	93.00	650.00	C
228	108007	331.50	191.50	0.00	110.00	0.00	413.00	C
228	108044	651.00	166.00	0.00	130.00	37.00	650.00	C
228	108071	45.00	160.00	0.00	130.00	0.00	75.00	C
228	108085	480.00	185.00	0.00	120.00	185.00	360.00	C
228	108093	592.50	187.00	0.00	130.00	0.00	649.50	C
228	108121	124.50	0.00	0.00	0.00	0.00	124.50	N
228	108133	442.00	38.00	0.00	110.00	0.00	370.00	C
228	108164	383.00	150.00	0.00	110.00	0.00	423.00	C
228	108188	109.50	178.00	0.00	130.00	0.00	157.50	C
228	108206	269.50	0.00	0.00	130.00	0.00	139.50	C
228	108209	9.50	34.00	144.00	110.00	0.00	77.50	C
228	108244	71.00	0.00	0.00	0.00	0.00	71.00	N
228	108254	491.50	182.00	0.00	130.00	0.00	543.50	C
228	108287	97.00	0.00	0.00	0.00	0.00	97.00	N
228	108298	246.00	100.00	0.00	110.00	0.00	236.00	C
228	108331	255.00	166.00	0.00	130.00	0.00	291.00	C
228	108346	219.50	169.50	0.00	130.00	0.00	259.00	C
228	108367	270.50	118.00	0.00	110.00	0.00	278.50	C
228	108389	428.00	178.00	0.00	110.00	0.00	496.00	C
228	108405	228.00	152.00	0.00	130.00	0.00	250.00	C
228	108413	172.00	0.00	0.00	110.00	0.00	62.00	C
228	108438	220.50	0.00	0.00	130.00	0.00	90.50	C
228	108456	246.00	96.00	0.00	110.00	0.00	232.00	C
228	108480	324.00	182.00	0.00	130.00	0.00	376.00	C
228	108484	144.50	148.00	0.00	110.00	0.00	182.50	C
228	108512	173.50	116.00	0.00	110.00	0.00	179.50	C
228	108534	257.50	0.00	0.00	0.00	0.00	257.50	N
228	108592	209.00	158.00	0.00	110.00	0.00	257.00	C
228	108613	191.50	122.00	0.00	130.00	0.00	183.50	C
228	108635	375.50	182.00	120.50	130.00	0.00	548.00	C
228	108672	225.50	135.00	0.00	120.00	0.00	240.50	C
228	108689	243.50	156.00	0.00	110.00	0.00	289.50	C
228	108708	278.00	179.00	0.00	130.00	0.00	327.00	C
228	108722	237.00	140.00	0.00	110.00	0.00	267.00	C
228	108759	241.50	124.00	0.00	130.00	0.00	235.50	C
228	108789	198.00	108.00	0.00	130.00	0.00	176.00	C
228	108822	294.00	174.00	0.00	130.00	0.00	338.00	C
228	108854	175.00	146.00	0.00	130.00	0.00	191.00	C
228	108868	182.00	194.00	0.00	110.00	0.00	266.00	C
228	108875	176.00	29.00	0.00	0.00	0.00	205.00	N
228	108888	203.00	147.50	0.00	110.00	0.00	240.50	C
228	108924	88.50	0.00	40.00	0.00	0.00	128.50	N
228	108936	101.50	198.00	0.00	110.00	0.00	189.50	C
229	100444	20.50	104.00	0.00	110.00	0.00	14.50	C
229	100466	422.00	0.00	0.00	130.00	0.00	292.00	C
229	100475	550.00	182.00	0.00	110.00	72.00	550.00	C
229	100478	550.00	184.00	0.00	110.00	74.00	550.00	C
229	100514	435.50	134.00	0.00	110.00	0.00	459.50	C
229	100546	333.50	144.00	0.00	130.00	0.00	347.50	C
229	100549	550.00	160.50	0.00	110.00	50.50	550.00	C
229	100572	552.50	142.00	0.00	130.00	0.00	564.50	C
229	100576	578.50	150.50	0.00	130.00	0.00	599.00	C
229	100604	305.00	146.00	0.00	110.00	0.00	341.00	C
229	100643	222.50	146.00	0.00	130.00	0.00	238.50	C
229	100668	18.50	146.00	-4.00	130.00	0.00	30.50	C
229	100691	348.50	0.00	0.00	110.00	0.00	238.50	C
229	100698	355.50	154.50	0.00	130.00	0.00	380.00	C
229	100709	331.50	129.00	0.00	130.00	0.00	330.50	C
229	100748	584.00	142.00	0.00	130.00	0.00	596.00	C
229	100763	230.00	0.00	0.00	130.00	0.00	100.00	C
229	100786	125.50	108.00	0.00	130.00	0.00	103.50	C
229	100805	36.50	0.00	0.00	0.00	0.00	36.50	N
229	100844	61.50	0.00	0.00	0.00	0.00	61.50	N
229	100862	220.50	61.50	0.00	130.00	0.00	152.00	C
229	100897	455.50	142.00	20.00	110.00	0.00	507.50	C
229	100934	414.50	128.00	0.00	130.00	0.00	412.50	C
229	100953	174.00	94.00	0.00	110.00	0.00	158.00	C
229	100992	113.00	170.00	0.00	130.00	0.00	153.00	C
229	101015	178.50	152.00	0.00	110.00	0.00	220.50	C
229	101032	450.00	136.00	0.00	130.00	0.00	456.00	C
229	101073	439.50	149.50	0.00	130.00	0.00	459.00	C
229	101100	550.00	142.00	0.00	110.00	32.00	550.00	C
229	101131	550.00	138.00	0.00	110.00	28.00	550.00	C
229	101151	158.50	150.00	0.00	130.00	0.00	178.50	C
229	101173	632.50	138.00	192.00	130.00	182.50	650.00	C
229	101182	360.00	161.00	0.00	120.00	41.00	360.00	C
229	101218	486.00	0.00	0.00	130.00	0.00	356.00	C
229	101259	160.50	118.00	0.00	130.00	0.00	148.50	C
229	101285	550.00	128.00	0.00	110.00	18.00	550.00	C
229	101314	276.50	166.00	0.00	130.00	0.00	312.50	C
229	101346	650.00	194.00	0.00	130.00	64.00	650.00	C
229	101374	406.50	126.00	40.00	130.00	0.00	442.50	C
229	101387	330.50	118.00	0.00	130.00	0.00	318.50	C
229	101391	109.00	56.00	0.00	110.00	0.00	55.00	C
229	101423	550.00	158.00	0.00	110.00	48.00	550.00	C
229	101432	550.00	150.00	0.00	110.00	40.00	550.00	C
229	101446	558.50	140.00	0.00	130.00	0.00	568.50	C
229	101486	650.00	152.00	0.00	130.00	22.00	650.00	C
229	101490	650.00	130.00	0.00	130.00	0.00	650.00	C
229	101510	550.00	185.00	0.00	110.00	75.00	550.00	C
229	101528	41.50	0.00	0.00	0.00	0.00	41.50	N
229	101548	550.00	126.00	0.00	110.00	16.00	550.00	C
229	101557	360.00	140.00	0.00	120.00	20.00	360.00	C
229	101579	321.00	142.00	0.00	130.00	0.00	333.00	C
229	101603	433.00	138.00	40.00	110.00	0.00	501.00	C
229	101618	650.00	396.00	0.00	130.00	266.00	650.00	C
229	101653	650.00	124.00	0.00	130.00	0.00	644.00	C
229	101659	251.00	113.50	0.00	110.00	0.00	254.50	C
229	101663	59.50	246.00	0.00	110.00	0.00	195.50	C
229	101670	650.00	172.00	0.00	130.00	42.00	650.00	C
229	101685	42.00	0.00	0.00	0.00	0.00	42.00	N
229	101712	550.00	166.00	0.00	110.00	56.00	550.00	C
229	101749	570.50	163.00	0.00	130.00	0.00	603.50	C
229	101780	650.00	160.00	0.00	130.00	30.00	650.00	C
229	101784	115.50	0.00	0.00	0.00	0.00	115.50	N
229	101796	341.00	134.50	0.00	130.00	0.00	345.50	C
229	101830	62.50	0.00	0.00	0.00	0.00	62.50	N
229	101871	124.00	0.00	0.00	110.00	0.00	14.00	C
229	101883	111.00	64.00	0.00	130.00	0.00	45.00	C
229	101886	85.50	150.50	0.00	110.00	0.00	126.00	C
229	101897	536.50	156.00	0.00	130.00	0.00	562.50	C
229	101938	650.00	142.00	0.00	130.00	12.00	650.00	C
229	101971	171.00	266.50	0.00	130.00	0.00	307.50	C
229	102001	126.50	290.00	0.00	130.00	0.00	286.50	C
229	102026	355.00	296.00	0.00	110.00	0.00	541.00	C
229	102054	359.50	254.00	0.00	130.00	0.00	483.50	C
229	102082	122.00	152.50	0.00	130.00	0.00	144.50	C
229	102098	344.00	162.00	0.00	120.00	26.00	360.00	C
229	102133	550.00	162.00	0.00	110.00	52.00	550.00	C
229	102160	650.00	105.50	0.00	130.00	0.00	625.50	C
229	102192	650.00	195.00	0.00	130.00	65.00	650.00	C
229	102203	396.50	94.00	0.00	110.00	0.00	380.50	C
229	102216	409.00	124.00	0.00	130.00	0.00	403.00	C
229	102234	650.00	164.00	0.00	130.00	34.00	650.00	C
229	102261	22.00	0.00	0.00	0.00	0.00	22.00	N
229	102291	128.00	182.00	0.00	110.00	0.00	200.00	C
229	102312	208.00	168.00	0.00	130.00	0.00	246.00	C
229	102325	494.00	127.00	0.00	130.00	0.00	491.00	C
229	102362	468.00	152.00	0.00	130.00	0.00	490.00	C
229	102382	650.00	108.50	0.00	130.00	0.00	628.50	C
229	102402	142.00	314.00	0.00	130.00	0.00	326.00	C
229	102434	96.50	0.00	0.00	0.00	0.00	96.50	N
229	102441	142.00	211.00	0.00	110.00	0.00	243.00	C
229	102469	89.50	0.00	0.00	0.00	0.00	89.50	N
229	102500	282.00	164.00	0.00	130.00	0.00	316.00	C
229	102516	550.00	0.00	0.00	110.00	0.00	440.00	C
229	102536	307.00	132.00	0.00	130.00	0.00	309.00	C
229	102541	225.50	0.00	0.00	130.00	0.00	95.50	C
229	102577	128.50	296.50	-293.00	130.00	0.00	2.00	C
229	102612	60.00	138.00	0.00	130.00	0.00	68.00	C
229	102642	94.50	146.00	0.00	130.00	0.00	110.50	C
229	102682	121.00	106.00	0.00	130.00	0.00	97.00	C
229	102706	2.50	0.00	0.00	0.00	0.00	2.50	N
229	102711	484.00	194.00	0.00	130.00	0.00	548.00	C
229	102749	457.00	152.00	0.00	130.00	0.00	479.00	C
229	102770	550.00	132.50	0.00	110.00	22.50	550.00	C
229	102800	44.00	132.50	0.00	130.00	0.00	46.50	C
229	102803	650.00	176.00	0.00	130.00	46.00	650.00	C
229	102837	541.00	146.50	0.00	110.00	27.50	550.00	C
229	102876	43.50	0.00	-8.00	0.00	0.00	35.50	N
229	102909	55.00	88.50	0.00	130.00	0.00	13.50	C
229	102950	414.00	142.00	0.00	110.00	0.00	446.00	C
229	102953	88.50	116.00	0.00	130.00	0.00	74.50	C
229	102964	550.00	128.00	0.00	110.00	18.00	550.00	C
229	102991	550.00	172.00	0.00	110.00	62.00	550.00	C
229	103017	151.50	0.00	0.00	130.00	0.00	21.50	C
229	103038	148.50	0.00	0.00	110.00	0.00	38.50	C
229	103047	650.00	194.00	0.00	130.00	64.00	650.00	C
229	103084	73.00	326.00	0.00	130.00	0.00	269.00	C
229	103115	365.50	126.00	0.00	130.00	0.00	361.50	C
229	103122	650.00	139.50	0.00	130.00	9.50	650.00	C
229	103139	125.50	152.00	0.00	130.00	0.00	147.50	C
229	103147	550.00	138.00	0.00	110.00	28.00	550.00	C
229	103172	51.50	0.00	0.00	0.00	0.00	51.50	N
229	103180	550.00	0.00	0.00	110.00	0.00	440.00	C
229	103194	577.00	122.50	0.00	130.00	0.00	569.50	C
229	103218	467.50	116.00	0.00	130.00	0.00	453.50	C
229	103235	215.00	0.00	0.00	130.00	0.00	85.00	C
229	103272	61.00	0.00	0.00	0.00	0.00	61.00	N
229	103298	29.50	318.00	0.00	130.00	0.00	217.50	C
229	103314	650.00	0.00	0.00	130.00	0.00	520.00	C
229	103353	650.00	150.00	0.00	130.00	20.00	650.00	C
229	103382	435.00	137.50	0.00	110.00	0.00	462.50	C
229	103396	523.00	0.00	0.00	130.00	0.00	393.00	C
229	103404	550.00	148.00	0.00	110.00	38.00	550.00	C
229	103417	323.00	141.00	0.00	130.00	0.00	334.00	C
229	103454	360.00	148.00	0.00	120.00	28.00	360.00	C
229	103470	527.00	164.00	0.00	130.00	0.00	561.00	C
229	103478	429.50	152.00	0.00	130.00	0.00	451.50	C
229	103503	550.00	170.00	0.00	110.00	60.00	550.00	C
229	103530	650.00	186.00	0.00	130.00	56.00	650.00	C
229	103555	510.00	114.00	0.00	110.00	0.00	514.00	C
229	103582	650.00	182.00	0.00	130.00	52.00	650.00	C
229	103605	360.00	169.50	0.00	120.00	49.50	360.00	C
229	103620	106.00	0.00	0.00	0.00	0.00	106.00	N
229	103643	27.50	130.00	0.00	130.00	0.00	27.50	C
229	103670	86.50	0.00	0.00	0.00	0.00	86.50	N
229	103707	41.00	0.00	0.00	0.00	0.00	41.00	N
229	103748	583.50	136.00	0.00	130.00	0.00	589.50	C
229	103773	360.00	162.00	0.00	120.00	42.00	360.00	C
229	103780	18.00	0.00	0.00	0.00	0.00	18.00	N
229	103810	70.50	290.00	0.00	130.00	0.00	230.50	C
229	103815	36.00	138.00	0.00	110.00	0.00	64.00	C
229	103841	644.00	151.50	0.00	130.00	15.50	650.00	C
229	103871	81.50	79.00	0.00	130.00	0.00	30.50	C
229	103881	248.00	135.50	-4.00	130.00	0.00	249.50	C
229	103920	550.00	132.00	0.00	110.00	22.00	550.00	C
229	103940	75.00	174.00	0.00	110.00	0.00	139.00	C
229	103973	550.00	124.00	40.00	110.00	54.00	550.00	C
229	103984	101.50	116.00	12.00	120.00	0.00	109.50	C
229	104019	203.00	154.00	0.00	130.00	0.00	227.00	C
229	104034	268.00	82.00	0.00	110.00	0.00	240.00	C
229	104054	622.50	298.00	208.00	130.00	348.50	650.00	C
229	104070	550.00	140.00	0.00	110.00	30.00	550.00	C
229	104086	556.00	0.00	0.00	130.00	0.00	426.00	C
229	104091	432.50	156.00	0.00	110.00	0.00	478.50	C
229	104130	650.00	192.00	0.00	130.00	62.00	650.00	C
229	104157	83.50	156.50	0.00	130.00	0.00	110.00	C
229	104195	124.00	0.00	0.00	0.00	0.00	124.00	N
229	104230	77.00	110.00	0.00	130.00	0.00	57.00	C
229	104252	650.00	186.00	0.00	130.00	56.00	650.00	C
229	104274	550.00	140.00	0.00	110.00	30.00	550.00	C
229	104289	38.50	46.00	0.00	0.00	0.00	84.50	N
229	104320	266.50	314.00	0.00	130.00	0.00	450.50	C
229	104336	550.00	140.00	0.00	110.00	30.00	550.00	C
229	104346	119.50	0.00	0.00	0.00	0.00	119.50	N
229	104383	550.00	63.00	0.00	110.00	0.00	503.00	C
229	104410	360.00	352.00	70.00	120.00	302.00	360.00	C
229	104438	650.00	154.50	0.00	130.00	24.50	650.00	C
229	104453	650.00	160.50	0.00	130.00	30.50	650.00	C
229	104474	250.00	136.00	0.00	130.00	0.00	256.00	C
229	104485	650.00	337.50	0.00	130.00	207.50	650.00	C
229	104499	183.50	128.00	0.00	130.00	0.00	181.50	C
229	104523	550.00	0.00	0.00	110.00	0.00	440.00	C
229	104558	573.50	133.00	0.00	130.00	0.00	576.50	C
229	104567	5.50	288.00	0.00	130.00	0.00	163.50	C
229	104584	103.00	135.00	0.00	130.00	0.00	108.00	C
229	104614	97.50	0.00	0.00	0.00	0.00	97.50	N
229	104643	550.00	380.50	0.00	110.00	270.50	550.00	C
229	104670	94.00	59.00	0.00	130.00	0.00	23.00	C
229	104683	603.50	160.00	0.00	130.00	0.00	633.50	C
229	104708	319.50	127.50	0.00	130.00	0.00	317.00	C
229	104714	442.50	311.50	0.00	130.00	0.00	624.00	C
229	104731	650.00	406.50	0.00	130.00	276.50	650.00	C
229	104749	71.00	112.00	0.00	110.00	0.00	73.00	C
229	104757	506.50	176.00	0.00	130.00	0.00	552.50	C
229	104789	38.50	0.00	0.00	0.00	0.00	38.50	N
229	104829	650.00	184.00	0.00	130.00	54.00	650.00	C
229	104832	79.50	56.00	0.00	130.00	0.00	5.50	C
229	104871	650.00	134.00	0.00	130.00	4.00	650.00	C
229	104882	217.50	124.00	0.00	110.00	0.00	231.50	C
229	104901	38.00	0.00	96.00	110.00	0.00	24.00	C
229	104920	34.50	0.00	0.00	0.00	0.00	34.50	N
229	104955	550.00	0.00	0.00	110.00	0.00	440.00	C
229	104975	38.00	236.50	0.00	130.00	0.00	144.50	C
229	104984	27.50	82.00	0.00	0.00	0.00	109.50	N
229	104995	550.00	130.00	0.00	110.00	20.00	550.00	C
229	105029	550.00	0.00	0.00	110.00	0.00	440.00	C
229	105045	111.50	0.00	0.00	0.00	0.00	111.50	N
229	105064	565.50	160.00	0.00	130.00	0.00	595.50	C
229	105088	2.50	108.00	0.00	0.00	0.00	110.50	N
229	105125	650.00	154.00	10.00	130.00	34.00	650.00	C
229	105147	650.00	160.00	0.00	130.00	30.00	650.00	C
229	105166	184.50	111.50	0.00	130.00	0.00	166.00	C
229	105175	284.50	195.00	0.00	110.00	0.00	369.50	C
229	105188	102.50	48.00	0.00	120.00	0.00	30.50	C
229	105209	70.50	0.00	0.00	0.00	0.00	70.50	N
229	105243	255.50	151.50	0.00	110.00	0.00	297.00	C
229	105265	550.00	190.00	0.00	110.00	80.00	550.00	C
229	105280	55.50	116.00	0.00	130.00	0.00	41.50	C
229	105286	367.00	125.00	0.00	110.00	0.00	382.00	C
229	105304	11.50	212.00	0.00	130.00	0.00	93.50	C
229	105327	230.00	0.00	0.00	130.00	0.00	100.00	C
229	105352	650.00	146.00	0.00	130.00	16.00	650.00	C
229	105372	514.50	315.00	0.00	130.00	49.50	650.00	C
229	105393	360.00	118.00	0.00	120.00	0.00	358.00	C
229	105420	350.00	277.50	0.00	110.00	0.00	517.50	C
229	105438	550.00	186.00	0.00	110.00	76.00	550.00	C
229	105458	550.00	138.00	0.00	110.00	28.00	550.00	C
229	105476	80.00	146.00	0.00	120.00	0.00	106.00	C
229	105509	112.50	167.00	0.00	110.00	0.00	169.50	C
229	105533	183.00	0.00	0.00	130.00	0.00	53.00	C
229	105544	145.00	132.50	0.00	130.00	0.00	147.50	C
229	105566	650.00	204.00	0.00	130.00	74.00	650.00	C
229	105604	550.00	176.00	0.00	110.00	66.00	550.00	C
229	105615	128.00	110.00	0.00	110.00	0.00	128.00	C
229	105644	650.00	0.00	0.00	130.00	0.00	520.00	C
229	105660	119.00	0.00	0.00	0.00	0.00	119.00	N
229	105685	65.50	134.00	0.00	110.00	0.00	89.50	C
229	105707	334.00	134.00	0.00	130.00	0.00	338.00	C
229	105747	80.00	120.00	0.00	110.00	0.00	90.00	C
229	105776	550.00	166.00	0.00	110.00	56.00	550.00	C
229	105814	50.00	102.00	0.00	130.00	0.00	22.00	C
229	105834	194.50	138.50	0.00	120.00	0.00	213.00	C
229	105859	650.00	130.00	10.00	130.00	10.00	650.00	C
229	105886	123.00	0.00	0.00	0.00	0.00	123.00	N
229	105923	211.50	153.00	0.00	110.00	0.00	254.50	C
229	105939	35.50	126.00	0.00	130.00	0.00	31.50	C
229	105949	550.00	136.00	0.00	110.00	26.00	550.00	C
229	105989	463.00	146.00	0.00	130.00	0.00	479.00	C
229	106028	533.50	159.50	16.00	110.00	49.00	550.00	C
229	106046	650.00	175.00	0.00	130.00	45.00	650.00	C
229	106083	616.50	150.00	0.00	130.00	0.00	636.50	C
229	106105	406.50	148.00	0.00	110.00	0.00	444.50	C
229	106123	650.00	150.00	0.00	130.00	20.00	650.00	C
229	106145	33.50	124.00	0.00	130.00	0.00	27.50	C
229	106166	650.00	196.00	40.00	130.00	106.00	650.00	C
229	106192	288.50	124.00	0.00	110.00	0.00	302.50	C
229	106223	302.00	156.00	0.00	110.00	0.00	348.00	C
229	106244	650.00	184.00	0.00	130.00	54.00	650.00	C
229	106262	395.50	136.00	0.00	110.00	0.00	421.50	C
229	106283	360.00	132.00	0.00	120.00	12.00	360.00	C
229	106289	421.00	314.00	0.00	130.00	0.00	605.00	C
229	106294	650.00	102.00	0.00	130.00	0.00	622.00	C
229	106298	550.00	0.00	0.00	110.00	0.00	440.00	C
229	106313	360.00	158.00	0.00	120.00	38.00	360.00	C
229	106323	650.00	162.00	0.00	130.00	32.00	650.00	C
229	106362	650.00	164.00	0.00	130.00	34.00	650.00	C
229	106378	550.00	174.50	0.00	110.00	64.50	550.00	C
229	106411	283.00	169.00	0.00	130.00	0.00	322.00	C
229	106428	650.00	114.00	0.00	130.00	0.00	634.00	C
229	106431	415.50	146.00	0.00	110.00	0.00	451.50	C
229	106456	650.00	198.00	0.00	130.00	68.00	650.00	C
229	106488	360.00	193.50	0.00	120.00	73.50	360.00	C
229	106507	523.00	152.50	0.00	130.00	0.00	545.50	C
229	106516	107.50	120.00	0.00	130.00	0.00	97.50	C
229	106538	550.00	134.00	0.00	110.00	24.00	550.00	C
229	106552	633.00	0.00	0.00	130.00	0.00	503.00	C
229	106578	508.50	170.00	0.00	130.00	0.00	548.50	C
229	106587	53.50	118.00	0.00	110.00	0.00	61.50	C
229	106591	55.00	114.00	0.00	110.00	0.00	59.00	C
229	106608	650.00	234.00	0.00	130.00	104.00	650.00	C
229	106629	29.00	102.00	0.00	130.00	0.00	1.00	C
229	106659	339.00	0.00	0.00	110.00	0.00	229.00	C
229	106667	198.50	132.00	0.00	130.00	0.00	200.50	C
229	106672	46.00	134.00	0.00	130.00	0.00	50.00	C
229	106683	484.00	282.50	0.00	130.00	0.00	636.50	C
229	106715	192.00	152.50	0.00	130.00	0.00	214.50	C
229	106726	550.00	158.00	0.00	110.00	48.00	550.00	C
229	106738	256.00	0.00	0.00	110.00	0.00	146.00	C
229	106750	360.00	167.50	0.00	120.00	47.50	360.00	C
229	106775	236.50	126.00	0.00	130.00	0.00	232.50	C
229	106806	550.00	194.00	0.00	110.00	84.00	550.00	C
229	106834	550.00	0.00	0.00	110.00	0.00	440.00	C
229	106875	550.00	0.00	0.00	110.00	0.00	440.00	C
229	106886	376.50	0.00	0.00	130.00	0.00	246.50	C
229	106919	650.00	354.00	0.00	130.00	224.00	650.00	C
229	106953	650.00	170.00	0.00	130.00	40.00	650.00	C
229	106962	530.50	112.00	0.00	110.00	0.00	532.50	C
229	106990	27.00	0.00	0.00	0.00	0.00	27.00	N
229	107009	360.00	338.00	50.00	120.00	268.00	360.00	C
229	107037	520.00	144.00	0.00	130.00	0.00	534.00	C
229	107041	436.50	179.00	0.00	130.00	0.00	485.50	C
229	107050	51.00	0.00	0.00	0.00	0.00	51.00	N
229	107076	150.00	76.00	0.00	110.00	0.00	116.00	C
229	107086	650.00	0.00	0.00	130.00	0.00	520.00	C
229	107107	295.00	174.00	0.00	130.00	0.00	339.00	C
229	107135	28.00	0.00	0.00	0.00	0.00	28.00	N
229	107138	360.00	144.00	0.00	120.00	24.00	360.00	C
229	107153	81.00	39.00	0.00	110.00	0.00	10.00	C
229	107174	579.00	122.00	0.00	130.00	0.00	571.00	C
229	107206	175.00	149.00	0.00	130.00	0.00	194.00	C
229	107228	550.00	0.00	0.00	110.00	0.00	440.00	C
229	107267	54.50	0.00	40.00	0.00	0.00	94.50	N
229	107295	60.00	115.50	0.00	130.00	0.00	45.50	C
229	107314	338.50	142.00	16.00	130.00	0.00	366.50	C
229	107325	129.50	162.00	0.00	130.00	0.00	161.50	C
229	107363	550.00	162.00	0.00	110.00	52.00	550.00	C
229	107391	650.00	200.00	0.00	130.00	70.00	650.00	C
229	107419	321.00	0.00	0.00	130.00	0.00	191.00	C
229	107444	650.00	154.00	0.00	130.00	24.00	650.00	C
229	107463	650.00	166.00	0.00	130.00	36.00	650.00	C
229	107499	550.00	144.00	0.00	110.00	34.00	550.00	C
229	107536	119.00	314.00	0.00	130.00	0.00	303.00	C
229	107554	277.00	126.00	0.00	130.00	0.00	273.00	C
229	107589	34.00	86.00	0.00	110.00	0.00	10.00	C
229	107623	650.00	180.00	0.00	130.00	50.00	650.00	C
229	107661	550.00	349.50	0.00	110.00	239.50	550.00	C
229	107680	202.50	148.00	0.00	130.00	0.00	220.50	C
229	107709	550.00	192.00	72.00	110.00	154.00	550.00	C
229	107740	550.00	154.00	0.00	110.00	44.00	550.00	C
229	107757	176.50	0.00	0.00	130.00	0.00	46.50	C
229	107761	100.00	0.00	0.00	0.00	0.00	100.00	N
229	107799	312.50	153.00	0.00	130.00	0.00	335.50	C
229	107824	550.00	0.00	0.00	110.00	0.00	440.00	C
229	107838	294.50	140.00	60.00	130.00	0.00	364.50	C
229	107856	201.00	118.50	0.00	110.00	0.00	209.50	C
229	107869	188.50	138.00	0.00	130.00	0.00	196.50	C
229	107881	114.50	221.00	0.00	130.00	0.00	205.50	C
229	107893	70.50	104.00	0.00	110.00	0.00	64.50	C
229	107918	292.00	162.00	0.00	110.00	0.00	344.00	C
229	107938	123.50	0.00	0.00	0.00	0.00	123.50	N
229	107972	323.50	146.00	0.00	120.00	0.00	349.50	C
229	107977	650.00	0.00	0.00	130.00	0.00	520.00	C
229	108007	413.00	142.50	0.00	110.00	0.00	445.50	C
229	108044	650.00	182.00	0.00	130.00	52.00	650.00	C
229	108071	75.00	152.00	0.00	130.00	0.00	97.00	C
229	108085	360.00	170.00	0.00	120.00	50.00	360.00	C
229	108093	649.50	180.00	0.00	130.00	49.50	650.00	C
229	108121	124.50	0.00	0.00	0.00	0.00	124.50	N
229	108133	370.00	227.00	0.00	110.00	0.00	487.00	C
229	108164	423.00	136.50	0.00	110.00	0.00	449.50	C
229	108188	157.50	120.00	0.00	130.00	0.00	147.50	C
229	108206	139.50	250.00	0.00	130.00	0.00	259.50	C
229	108209	77.50	80.00	0.00	110.00	0.00	47.50	C
229	108244	71.00	115.50	0.00	130.00	0.00	56.50	C
229	108254	543.50	187.50	0.00	130.00	0.00	601.00	C
229	108287	97.00	300.00	0.00	130.00	0.00	267.00	C
229	108298	236.00	117.50	0.00	110.00	0.00	243.50	C
229	108331	291.00	172.00	0.00	130.00	0.00	333.00	C
229	108346	259.00	112.00	0.00	130.00	0.00	241.00	C
229	108367	278.50	166.00	0.00	110.00	0.00	334.50	C
229	108389	496.00	203.50	0.00	110.00	39.50	550.00	C
229	108405	250.00	148.00	0.00	130.00	0.00	268.00	C
229	108413	62.00	260.50	0.00	110.00	0.00	212.50	C
229	108438	90.50	301.00	0.00	130.00	0.00	261.50	C
229	108456	232.00	104.00	0.00	110.00	0.00	226.00	C
229	108480	376.00	202.00	0.00	130.00	0.00	448.00	C
229	108484	182.50	150.00	0.00	110.00	0.00	222.50	C
229	108512	179.50	0.00	0.00	110.00	0.00	69.50	C
229	108534	257.50	0.00	0.00	0.00	0.00	257.50	N
229	108592	257.00	0.00	0.00	110.00	0.00	147.00	C
229	108613	183.50	158.00	0.00	130.00	0.00	211.50	C
229	108635	548.00	190.00	0.00	130.00	0.00	608.00	C
229	108672	240.50	168.00	0.00	120.00	0.00	288.50	C
229	108689	289.50	136.00	0.00	110.00	0.00	315.50	C
229	108708	327.00	114.00	0.00	130.00	0.00	311.00	C
229	108722	267.00	146.00	0.00	110.00	0.00	303.00	C
229	108759	235.50	146.50	0.00	130.00	0.00	252.00	C
229	108789	176.00	150.00	0.00	130.00	0.00	196.00	C
229	108822	338.00	190.00	0.00	130.00	0.00	398.00	C
229	108854	191.00	142.50	0.00	130.00	0.00	203.50	C
229	108868	266.00	196.00	0.00	110.00	0.00	352.00	C
229	108875	205.00	0.00	0.00	0.00	0.00	205.00	N
229	108888	240.50	100.00	0.00	110.00	0.00	230.50	C
229	108924	128.50	283.50	0.00	130.00	0.00	282.00	C
229	108936	189.50	214.00	0.00	110.00	0.00	293.50	C
\.


--
-- Data for Name: member; Type: TABLE DATA; Schema: hb; Owner: -
--

COPY hb.member (member_id, last_name, first_name, birth_date, local_no, plan_code, added_on, closed_month) FROM stdin;
100444	Gunderson	Heather	1987-09-21	98	R	2020-07-17	\N
100466	Wickham	Felipe	1992-09-13	124	A	2015-02-15	\N
100475	Westby	Shane	1986-06-16	98	R	2024-03-06	\N
100478	Prather	Isaac	1985-04-13	98	R	2004-07-26	\N
100514	Ramsey	Dan	1964-08-28	98	R	2004-09-18	\N
100546	Trujillo	Ken	1975-03-18	86	A	2006-02-28	\N
100549	Albright	Phil	1978-02-26	98	R	2012-11-23	\N
100572	Ingram	Rafael	1980-07-11	44	A	2023-07-27	\N
100576	Anders	Ian	1971-08-23	44	A	2018-04-17	\N
100604	Wadsworth	Andre	1994-11-14	98	R	2013-05-24	\N
100643	Ellingson	Mitch	1963-10-27	44	A	2023-09-02	\N
100668	Mackey	Gary	1988-10-07	86	A	2016-05-01	\N
100691	Ellingson	Gary	1969-06-14	98	R	2021-08-25	\N
100698	Rollins	Jacob	1971-03-18	238	A	2013-04-28	\N
100709	Tanner	Russ	1981-01-14	86	A	2016-02-19	\N
100748	Salazar	Ian	1979-10-18	44	A	2004-02-14	\N
100763	Crandall	Antonio	1987-03-04	86	A	2021-05-18	\N
100786	Hansen	Roger	1963-01-01	124	A	2006-06-20	\N
100805	Odom	Colin	1988-12-16	86	A	2012-02-25	\N
100844	Oakes	Casey	1985-05-02	124	A	2023-10-26	\N
100862	Swenson	Casey	1986-02-09	124	A	2019-08-28	\N
100897	Eklund	Chris	1993-11-06	98	R	2023-05-05	\N
100934	Gallegos	Dennis	1981-10-26	86	A	2021-03-02	\N
100953	Whitlock	Jason	1989-07-18	98	R	2019-01-26	\N
100992	Voss	Mitch	1982-03-19	44	A	2011-08-01	\N
101015	Finch	Ted	1989-11-21	98	R	2021-10-24	\N
101032	Walden	Jesse	1993-11-12	124	A	2015-03-23	\N
101073	Zimmer	Ray	1999-09-19	44	A	2019-11-13	\N
101100	Vance	Larry	1963-09-03	98	R	2023-11-22	\N
101131	Zimmer	Caleb	1985-07-13	98	R	2023-09-14	\N
101151	Cutler	Jon	1961-04-17	124	A	2013-03-18	\N
101173	Gaines	Jerry	1982-08-26	44	A	2010-10-13	\N
101182	Gallegos	Jim	1997-12-01	370	M	2022-05-14	\N
101218	Prather	Leon	1989-06-10	86	A	2016-04-18	\N
101259	Abbott	Jill	1993-04-15	86	A	2018-10-22	\N
101285	Rigby	Gabe	1983-07-13	98	R	2011-11-21	\N
101314	Ibarra	Alicia	1986-05-28	124	A	2017-11-18	\N
101346	Jacobsen	Diego	1990-09-02	44	A	2009-09-23	\N
101374	Erwin	Casey	1980-04-17	124	A	2015-08-17	\N
101387	Schell	Bill	1982-05-12	86	A	2014-12-08	\N
101391	Hatch	Jake	1986-06-14	98	R	2022-12-05	\N
101423	Teague	Jenna	1969-12-15	98	R	2007-04-13	\N
101432	Keough	Ryan	1993-01-25	98	R	2014-11-27	\N
101446	Holt	Craig	1992-08-13	44	A	2018-12-09	\N
101486	Kimball	Sam	1966-01-01	86	A	2016-03-27	\N
101490	Voss	Diego	1998-09-02	238	A	2021-01-17	\N
101510	Davenport	Antonio	1973-01-16	98	R	2024-05-09	\N
101528	Vargas	Jake	1991-03-12	86	A	2010-12-18	\N
101548	Mosley	Brent	1965-05-06	98	R	2006-09-16	\N
101557	Prather	Luis	1992-01-15	370	M	2012-02-09	\N
101579	Kessler	Carl	1977-06-24	44	A	2011-09-18	\N
101603	Gallegos	Ken	1998-08-04	98	R	2020-09-01	\N
101618	Ibarra	Doug	1967-07-12	124	A	2014-06-09	\N
101653	Kessler	Steve	1981-12-11	124	A	2016-02-19	\N
101659	Bonner	Darren	1977-04-23	98	R	2023-06-18	\N
101663	Quintero	Dustin	1984-03-04	98	R	2012-12-04	\N
101670	Gallegos	Jeff	1966-02-26	44	A	2019-12-26	\N
101685	Huff	Heather	1976-07-15	44	A	2012-07-07	\N
101712	Aguilar	Terry	1986-10-17	98	R	2013-12-23	\N
101749	Vargas	Adam	1981-09-21	86	A	2017-10-21	\N
101780	Stanton	Josh	1986-03-18	86	A	2005-06-14	\N
101784	McKinnon	Jim	1961-07-09	370	M	2007-08-12	\N
101796	Driscoll	Mitch	1977-06-28	124	A	2017-12-09	\N
101830	Nash	Kevin	1986-12-14	44	A	2007-07-21	\N
101838	Fitch	Aaron	1964-09-07	98	R	2007-05-22	2026-07-01
101871	Horvath	Eric	1964-04-22	98	R	2016-02-20	\N
101883	Paulson	Cody	1973-03-17	44	A	2010-10-11	\N
101886	Petrov	Clint	1983-12-09	98	R	2012-12-08	\N
101897	Merrill	Derek	1988-10-02	124	A	2012-08-07	\N
101938	Poole	Luis	1999-03-24	86	A	2024-04-11	\N
101971	Trujillo	Ryan	1969-12-09	238	A	2022-04-17	\N
102001	Shively	Josh	1980-10-08	44	A	2020-07-01	\N
102026	Dahl	Ken	1970-11-19	98	R	2005-06-01	\N
102054	Callahan	Dave	1976-02-22	124	A	2024-12-27	\N
102082	Dalton	Jerry	1994-08-19	44	A	2023-09-04	\N
102098	Farrow	Jaime	1962-05-18	370	M	2024-09-12	\N
102133	Rudd	Trent	1980-08-22	98	R	2014-06-10	\N
102160	Ellingson	Don	1999-03-09	86	A	2024-03-13	\N
102192	Schroeder	Chris	1979-07-09	44	A	2004-01-27	\N
102203	Cordova	Wayne	1996-05-26	98	R	2023-04-04	\N
102216	Schroeder	Leon	1981-07-24	238	A	2016-06-10	\N
102234	Kovac	Pat	1964-06-22	86	A	2007-10-01	\N
102261	Paulson	Glen	1986-12-08	44	A	2015-08-21	\N
102291	Westby	Frank	1983-08-09	98	R	2009-08-25	\N
102312	Mackey	Scott	1994-02-09	238	A	2016-01-18	\N
102325	Halvorson	Neil	1976-02-25	124	A	2011-01-17	\N
102362	Flett	Sean	1990-02-19	124	A	2011-01-01	\N
102382	Jepsen	Rick	1969-09-23	86	A	2016-12-13	\N
102402	Gaines	Ryan	1987-05-28	44	A	2012-06-13	\N
102434	Horvath	Tyler	1977-04-07	238	A	2021-08-13	\N
102441	Fossum	Carl	1962-12-13	98	R	2011-07-05	\N
102469	Hutchins	Gary	1975-05-23	124	A	2023-10-04	\N
102500	Tibbetts	Luke	1981-03-26	44	A	2010-09-17	\N
102516	McBride	Curtis	1994-03-27	98	R	2016-11-16	\N
102536	Rudd	Jack	1989-09-17	238	A	2008-03-18	\N
102541	Albright	Rafael	1995-06-08	86	A	2023-09-07	\N
102577	Radke	Mario	1976-10-25	86	A	2008-05-16	\N
102612	Bickford	Walt	1980-07-03	238	A	2005-09-28	\N
102642	Paulson	Alex	1970-10-19	44	A	2016-09-26	\N
102682	Arneson	Vince	1961-02-11	238	A	2024-02-28	\N
102706	Roth	Pete	1961-03-11	98	R	2015-06-28	\N
102711	Hatch	Luis	1976-05-25	124	A	2012-07-03	\N
102749	Dalton	Jim	1974-02-09	86	A	2021-02-18	\N
102770	Juarez	Kurt	1989-06-26	98	R	2022-12-22	\N
102800	Underwood	Tara	1975-02-19	86	A	2014-10-24	\N
102803	Landry	Heather	1971-05-18	238	A	2010-04-15	\N
102837	Hutchins	Jake	1989-02-07	98	R	2015-01-16	\N
102876	Anders	Clint	1988-12-19	124	A	2023-10-22	\N
102909	Salazar	Scott	1989-10-16	238	A	2021-05-09	\N
102950	Jepsen	Alejandro	1990-06-08	98	R	2017-01-21	\N
102953	Cordova	Leon	1964-05-13	238	A	2006-06-04	\N
102964	Wickham	Brenda	1987-10-11	98	R	2022-11-12	\N
102991	Jacobsen	Jon	1990-02-07	98	R	2016-04-20	\N
103017	Eakin	Jorge	1980-08-16	86	A	2019-06-20	\N
103038	Cordova	Walt	1988-01-27	98	R	2012-07-12	\N
103047	Gunderson	Blake	1971-03-10	86	A	2004-02-02	\N
103084	Aguilar	Andrew	1989-01-18	238	A	2010-07-02	\N
103115	Haas	Trent	1968-01-19	238	A	2007-01-26	\N
103122	Juarez	Derek	1963-12-10	44	A	2005-04-02	\N
103139	Crandall	Carlos	1994-07-28	44	A	2023-07-28	\N
103147	Winslow	Mario	1992-06-06	98	R	2014-06-14	\N
103172	Odom	Logan	1993-01-12	124	A	2024-11-05	\N
103180	Deaver	Drew	1983-11-11	98	R	2007-03-22	\N
103194	Juarez	Brent	1963-12-07	124	A	2020-11-26	\N
103218	Whitlock	Luke	1985-01-09	124	A	2022-07-08	\N
103235	Leavitt	Bill	1961-04-04	238	A	2022-09-17	\N
103272	Roth	Zach	1989-10-17	98	R	2008-04-01	\N
103298	Erwin	Ross	1966-10-08	44	A	2022-12-27	\N
103314	Wickham	Alex	1963-01-28	86	A	2022-11-10	\N
103353	Tanner	Karl	1965-05-03	238	A	2012-05-28	\N
103382	Jasper	Ross	1994-05-02	98	R	2019-10-10	\N
103396	Teague	Jay	1986-06-17	86	A	2011-01-24	\N
103404	Vance	Jason	1993-08-19	98	R	2016-09-24	\N
103417	Schroeder	Phil	1984-06-15	238	A	2010-03-05	\N
103443	Nygaard	Ben	1972-10-16	124	A	2016-08-04	2026-05-01
103454	Juarez	Jenna	1972-12-20	370	M	2020-10-17	\N
103470	Jepsen	Wes	1961-06-04	86	A	2021-08-12	\N
103478	Gallegos	Blake	1985-03-15	124	A	2022-08-16	\N
103503	Mathison	John	1999-05-06	98	R	2018-06-15	\N
103530	Kirkland	Clint	1987-08-11	44	A	2019-09-05	\N
103555	Kaiser	Derek	1975-04-15	98	R	2021-06-09	\N
103582	McBride	Alejandro	1980-11-19	124	A	2007-09-04	\N
103605	Rosales	Karl	1997-09-21	370	M	2021-04-06	\N
103620	Haas	Tim	1964-06-20	98	R	2017-04-26	\N
103643	Hutchins	Ian	1991-03-01	86	A	2011-04-03	\N
103670	Thorsen	Karl	1967-07-01	124	A	2014-03-13	\N
103707	Navarro	Kelly	1980-05-07	98	R	2008-07-05	\N
103748	Kirkland	Karl	1972-04-08	124	A	2008-04-12	\N
103773	Dietz	Jill	1962-09-15	370	M	2005-05-27	\N
103780	Rasmussen	Felipe	1968-07-11	98	R	2015-11-12	\N
103810	Marlow	Mike	1974-04-03	86	A	2007-01-06	\N
103815	Ricketts	Adam	1987-03-28	98	R	2020-08-05	\N
103841	Yates	Steve	1976-11-21	86	A	2024-01-16	\N
103871	Briggs	Wayne	1993-02-05	124	A	2020-07-16	\N
103881	Kaiser	Pat	1984-02-04	44	A	2017-04-03	\N
103920	Thorsen	Brandon	1983-01-22	98	R	2014-08-15	\N
103940	Rollins	Brad	1989-08-10	98	R	2017-11-18	\N
103973	Swenson	Matt	1962-02-05	98	R	2021-05-05	\N
103984	Conley	Scott	1981-08-24	370	M	2006-08-10	\N
104019	Akers	Jeremy	1968-02-22	86	A	2019-09-11	\N
104034	Stroud	Ben	1963-02-18	98	R	2020-06-23	\N
104054	Sears	Oscar	1976-02-28	44	A	2017-07-27	\N
104070	Briggs	Ethan	1978-07-28	98	R	2005-06-03	\N
104086	Oakes	Keith	1994-07-04	86	A	2013-04-26	\N
104091	Davenport	Marcus	1995-01-05	98	R	2014-02-08	\N
104130	Hadley	Russ	1977-10-21	238	A	2008-07-05	\N
104157	Bowers	John	1973-10-09	238	A	2021-12-18	\N
104195	Hatch	Amber	1984-08-09	238	A	2008-09-13	\N
104230	Pickett	Jack	1987-10-03	124	A	2006-02-27	\N
104252	Jasper	Lee	1983-06-28	86	A	2011-11-25	\N
104274	Zimmer	Heath	1990-06-23	98	R	2011-03-03	\N
104289	Hatch	Megan	1989-02-11	86	A	2011-12-21	\N
104320	Ibarra	Shane	1975-02-17	86	A	2007-04-01	\N
104336	Hadley	Josh	1980-05-12	98	R	2010-02-11	\N
104346	Ochoa	Jose	1973-01-07	86	A	2021-04-27	\N
104383	Parrish	Eduardo	1969-02-01	98	R	2021-05-12	\N
104410	Hatch	Todd	1995-08-09	370	M	2020-01-28	\N
104438	Goff	Karl	1998-08-27	238	A	2021-05-19	\N
104453	Bickford	Heath	1980-09-01	44	A	2010-08-06	\N
104474	Blanchard	Mick	1963-12-19	44	A	2007-11-13	\N
104485	Gossett	Brenda	1993-11-12	124	A	2016-10-08	\N
104499	Mackey	Cody	1983-02-01	238	A	2011-08-12	\N
104523	Ramsey	Casey	1979-09-25	98	R	2011-08-24	\N
104558	Marlow	Andre	1962-10-03	44	A	2016-11-27	\N
104567	Ochoa	Rob	1984-01-02	238	A	2004-08-28	\N
104584	Kovac	Jacob	1964-01-15	124	A	2021-10-17	\N
104614	Erwin	Angela	1989-09-15	44	A	2014-10-01	\N
104643	Callahan	Rob	1995-09-25	98	R	2015-12-15	\N
104670	McBride	Travis	1987-12-23	44	A	2012-10-09	\N
104683	Pickett	Alex	1970-02-13	238	A	2012-01-17	\N
104708	Pacheco	Glen	1981-07-21	44	A	2017-10-09	\N
104714	Fitch	Diego	1985-02-21	44	A	2024-02-18	\N
104731	Gallegos	Roger	1975-12-06	44	A	2005-09-03	\N
104749	Arneson	Luis	1989-09-19	98	R	2008-09-24	\N
104757	Pacheco	Eric	1978-04-24	86	A	2021-07-28	\N
104789	Colvin	Matt	1981-03-22	238	A	2004-12-20	\N
104829	Neely	Karl	1986-12-25	44	A	2016-12-04	\N
104832	Sears	Alex	1999-07-25	124	A	2023-07-27	\N
104871	Voss	Dustin	1979-05-24	44	A	2009-08-13	\N
104882	Sorenson	Trent	1999-10-20	98	R	2024-05-13	\N
104901	Holt	Curtis	1973-02-15	98	R	2005-10-22	\N
104920	Crandall	Ben	1968-01-27	98	R	2009-06-27	\N
104955	Tanner	Matt	1971-06-17	98	R	2007-08-03	\N
104975	Abbott	Bill	2000-05-15	44	A	2020-12-01	\N
104984	Lindgren	Pete	1970-05-04	370	M	2011-12-27	\N
104995	Pena	Leon	1983-08-04	98	R	2011-07-12	\N
105029	Harker	Aaron	1991-02-17	98	R	2020-11-26	\N
105045	Gilchrist	Drew	1981-06-24	124	A	2014-01-27	\N
105064	Farrow	Gary	1988-12-12	124	A	2014-10-11	\N
105088	Yarbrough	Mike	1977-07-25	370	M	2023-08-12	\N
105097	Huff	Andre	1971-10-25	86	A	2008-12-19	2026-01-01
105125	Garrity	Rod	1976-03-23	44	A	2008-05-27	\N
105147	Voss	Shawn	1994-06-07	86	A	2013-05-26	\N
105166	Kirkland	Diego	1989-08-24	238	A	2020-12-10	\N
105175	Bergstrom	Mitch	1981-03-01	98	R	2014-01-21	\N
105188	Nygaard	Amber	1978-11-20	370	M	2021-11-22	\N
105209	Cordova	Marcus	1975-06-14	98	R	2024-03-25	\N
105243	Guzman	Stacy	1987-11-13	98	R	2018-12-14	\N
105265	Jasper	Chris	1977-09-07	98	R	2014-02-09	\N
105280	Erwin	Zach	2001-10-21	44	A	2020-07-25	\N
105286	Tibbetts	Eduardo	1985-07-07	98	R	2010-09-20	\N
105304	Harker	Mark	1970-12-21	124	A	2004-02-07	\N
105327	Holt	Dwayne	1963-10-08	86	A	2019-07-10	\N
105352	Lindgren	Mick	1978-05-16	44	A	2019-04-15	\N
105372	Jasper	Antonio	1992-10-16	44	A	2019-04-24	\N
105393	Nash	Marty	1971-12-11	370	M	2023-04-04	\N
105420	Grady	Roger	2000-02-23	98	R	2022-03-02	\N
105438	Prather	Gabe	1983-01-01	98	R	2006-12-06	\N
105458	Stroud	Nate	1973-03-20	98	R	2011-04-03	\N
105476	Wolfe	Diego	1970-09-09	370	M	2020-05-06	\N
105509	Weaver	Vern	1987-12-18	98	R	2011-08-22	\N
105533	Schroeder	Marty	1964-01-12	86	A	2019-09-10	\N
105544	Tackett	Glen	1979-02-21	86	A	2010-11-23	\N
105566	Blanchard	Juan	1979-06-14	44	A	2004-09-16	\N
105604	Petrov	Luis	2002-10-22	98	R	2024-04-21	\N
105615	Juarez	Angela	1989-03-05	98	R	2019-06-07	\N
105644	Beckwith	Ted	1973-03-08	124	A	2023-10-26	\N
105660	Quintero	Jacob	1987-01-25	124	A	2008-09-02	\N
105685	Dietz	Karl	1986-08-27	98	R	2024-01-04	\N
105707	Oakes	Mick	1992-04-24	86	A	2018-06-23	\N
105747	Beckwith	Jeremy	1965-12-21	98	R	2019-01-13	\N
105776	Cordova	Josh	1983-07-19	98	R	2008-06-03	\N
105814	Tackett	Jason	1969-07-05	238	A	2007-03-25	\N
105834	Barlow	Will	1970-12-27	370	M	2016-07-25	\N
105859	Leavitt	Pete	1978-01-10	124	A	2004-11-08	\N
105886	Davenport	Marty	2000-05-06	124	A	2021-04-07	\N
105923	Kimball	Troy	1966-07-19	98	R	2019-10-03	\N
105939	Odom	Omar	1977-06-13	124	A	2017-06-17	\N
105949	Poole	Lance	1980-07-22	98	R	2013-01-22	\N
105989	Cordova	Jeremy	2001-09-15	44	A	2020-05-24	\N
106028	Mackey	Carlos	1985-04-14	98	R	2010-04-01	\N
106046	Krause	Jacob	1987-09-14	86	A	2021-02-26	\N
106083	Arneson	Dennis	1969-02-09	86	A	2005-12-21	\N
106105	Juarez	Juan	1985-05-26	98	R	2017-02-07	\N
106123	Dahl	Alan	1974-06-07	44	A	2018-07-03	\N
106145	Bakke	Brian	1974-12-10	238	A	2018-04-08	\N
106166	Platt	Alejandro	1983-02-19	44	A	2009-12-22	\N
106192	Marlow	Neil	1993-12-06	98	R	2013-05-16	\N
106223	Deaver	Alicia	1998-06-14	98	R	2019-05-22	\N
106244	Trujillo	Mitch	1968-06-15	124	A	2014-04-05	\N
106262	Ellingson	Jay	1988-07-08	98	R	2013-10-13	\N
106283	Herrera	Alan	1988-05-24	370	M	2009-09-16	\N
106289	Nash	Colin	1963-05-26	44	A	2013-09-11	\N
106294	Schell	Carlos	1981-06-27	124	A	2022-01-14	\N
106298	Roth	Ray	1985-02-04	98	R	2005-07-16	\N
106313	Roth	Karl	1991-05-14	370	M	2017-03-12	\N
106323	Odom	Levi	1987-02-28	44	A	2013-09-19	\N
106362	Brandvold	Russ	1985-06-17	124	A	2004-03-10	\N
106378	Finch	Diego	1976-08-26	98	R	2021-11-17	\N
106411	Wolfe	Oscar	1988-04-13	238	A	2018-11-22	\N
106428	Bowers	Lance	2004-10-25	86	A	2023-07-22	\N
106431	Buckner	Brian	1966-03-18	98	R	2010-11-06	\N
106456	Mercer	Caleb	1982-09-04	86	A	2010-02-28	\N
106488	Wickham	Drew	1981-12-26	370	M	2004-10-11	\N
106507	Arneson	Derek	1981-10-16	124	A	2009-04-19	\N
106516	Tibbetts	Randy	1990-06-21	86	A	2013-03-10	\N
106538	Rollins	Craig	1974-08-13	98	R	2013-12-16	\N
106552	Pacheco	Luis	1996-04-17	124	A	2019-04-02	2026-08-01
106578	Hadley	Corey	1988-06-24	44	A	2018-06-02	\N
106587	Davenport	Stacy	1973-06-04	98	R	2013-05-22	\N
106591	Lund	Jack	1988-05-10	98	R	2016-08-15	\N
106608	Yarbrough	Colin	1976-03-07	86	A	2021-08-26	\N
106629	Sizemore	Lee	1982-06-01	44	A	2019-05-02	\N
106659	Pickett	Karl	1996-09-08	98	R	2017-07-19	\N
106667	Hansen	Dan	1978-10-28	238	A	2018-09-24	\N
106672	Platt	Stacy	1979-07-15	124	A	2013-05-11	\N
106683	Quintero	Andre	1967-03-10	124	A	2020-02-14	\N
106715	Lindgren	Diego	1979-08-18	124	A	2015-08-17	\N
106726	Driscoll	Eduardo	1983-11-24	98	R	2019-08-12	\N
106738	Kessler	Mike	1977-11-23	98	R	2019-03-15	\N
106750	Driscoll	Rod	1965-11-18	370	M	2023-01-28	\N
106775	Walden	Roger	1986-08-27	124	A	2007-06-05	\N
106806	Pacheco	Steve	1987-03-28	98	R	2006-04-01	\N
106834	Sorenson	Karl	1988-06-28	98	R	2013-04-24	\N
106875	Stroud	Cody	1977-06-04	98	R	2018-06-01	\N
106886	Ostrander	Jacob	1971-05-12	86	A	2012-11-22	\N
106919	Orozco	Ray	1975-06-02	86	A	2010-02-26	\N
106953	Herrera	Sam	1966-08-20	238	A	2017-02-24	\N
106962	Driscoll	Marcus	1974-03-01	98	R	2022-09-21	\N
106990	Lund	Mitch	1986-08-10	238	A	2007-06-09	\N
107009	Tuttle	Dennis	1971-12-22	370	M	2017-09-19	\N
107037	McKinnon	Curtis	1982-08-21	86	A	2008-03-19	\N
107041	Guzman	Gabe	1982-08-26	86	A	2012-10-01	\N
107050	Ricketts	Keith	1976-07-09	98	R	2006-12-12	\N
107076	Medina	Paul	1989-08-13	98	R	2015-02-23	\N
107086	Finch	Rod	1965-03-21	44	A	2018-09-18	\N
107107	Odom	Will	1991-03-07	44	A	2022-05-24	\N
107135	Fischer	Rafael	1983-10-12	98	R	2016-03-11	\N
107138	Kovac	Javier	1974-11-01	370	M	2024-02-24	\N
107153	Burdick	Diego	1988-03-06	98	R	2023-09-02	\N
107170	Ochoa	Russ	1986-05-27	98	R	2005-06-06	2025-11-01
107174	Bergstrom	Andrew	1979-08-24	86	A	2006-06-05	\N
107206	Leavitt	Frank	1998-02-08	86	A	2023-06-08	\N
107228	Schell	Jim	1971-12-14	98	R	2022-04-10	\N
107267	Harker	Shane	1968-02-22	370	M	2014-11-07	\N
107295	Tackett	Ben	1987-03-07	124	A	2019-09-25	\N
107314	Gentry	Jill	1981-04-11	124	A	2021-02-13	\N
107325	Bakke	Mario	1994-07-20	238	A	2019-08-13	\N
107363	Kaiser	Javier	1982-12-24	98	R	2012-02-14	\N
107391	Crandall	Roger	1982-02-08	124	A	2012-04-14	\N
107419	Dietz	Heather	1976-04-19	86	A	2020-06-28	\N
107444	Rosales	Levi	1975-06-25	44	A	2018-09-26	\N
107463	Montoya	Marco	1970-05-23	86	A	2015-12-15	\N
107499	Kimball	Pat	1976-12-04	98	R	2005-12-22	\N
107536	Fischer	Mark	1989-10-14	124	A	2010-07-18	\N
107554	Steele	Gary	1986-09-28	44	A	2011-12-07	\N
107589	Pena	Curtis	1997-09-03	98	R	2019-02-26	\N
107623	Bjork	Dennis	1991-05-01	124	A	2023-06-02	\N
107661	Gunderson	Todd	1985-01-05	98	R	2010-07-16	\N
107680	Brandvold	Marcus	2003-11-28	44	A	2024-10-03	\N
107709	Hadley	Brenda	1996-05-17	98	R	2021-01-16	\N
107740	Tuttle	Wayne	1989-05-27	98	R	2023-10-03	\N
107757	Gilchrist	Tony	1988-09-25	86	A	2025-01-26	\N
107761	Chavez	Carl	1982-04-24	98	R	2025-01-08	\N
107799	Rigby	Drew	1980-11-09	44	A	2025-02-09	\N
107824	Stroud	Kevin	1961-10-19	98	R	2025-02-25	\N
107838	Poole	Dan	1977-06-27	124	A	2025-02-28	\N
107856	Mercer	Felipe	1973-07-19	98	R	2025-03-04	\N
107869	Maddox	Ben	2001-04-04	238	A	2025-03-23	\N
107881	Bonner	John	1972-10-25	124	A	2025-03-21	\N
107893	Erwin	Shawn	1989-03-26	98	R	2025-04-04	\N
107918	Hutchins	Jeremy	1963-12-08	98	R	2025-04-05	\N
107938	Wadsworth	Heath	1988-12-23	124	A	2025-04-06	\N
107972	Guzman	Levi	1990-09-22	370	M	2025-05-28	\N
107977	Rigby	Justin	1988-02-18	86	A	2025-05-21	\N
108007	Buckner	Mitch	1967-04-02	98	R	2025-05-15	\N
108044	McAllister	Glen	1993-12-20	44	A	2025-05-19	\N
108071	Lund	Clint	1979-09-26	44	A	2025-06-05	\N
108085	Lockhart	Justin	1995-04-07	370	M	2025-06-25	\N
108093	Burdick	Isaac	1975-08-21	124	A	2025-06-20	\N
108121	Harker	Andrew	1987-04-02	86	A	2025-06-24	\N
108133	Hutchins	Jack	2003-12-18	98	R	2025-06-25	\N
108164	Thorsen	Wade	1981-05-08	98	R	2025-07-21	\N
108188	Odom	Marty	2004-02-22	86	A	2025-07-06	\N
108206	Tuttle	Darren	1993-08-25	44	A	2025-07-18	\N
108209	McKinnon	Javier	1981-02-07	98	R	2025-07-18	\N
108244	Garrity	Megan	1990-04-04	124	A	2025-08-22	\N
108254	Dietz	Marcus	1998-12-27	238	A	2025-08-25	\N
108287	Hadley	Rick	1961-06-02	238	A	2025-08-04	\N
108298	Sears	Randy	1973-10-02	98	R	2025-08-12	\N
108331	Kovac	Gabe	1992-09-24	124	A	2025-08-15	\N
108346	Bjork	Don	1965-03-21	44	A	2025-09-18	\N
108367	Arneson	Marco	1969-03-10	98	R	2025-09-06	\N
108389	Radke	Jack	1974-09-07	98	R	2025-09-15	\N
108405	Zimmer	Blake	1983-11-13	86	A	2025-09-06	\N
108413	Bickford	Matt	1980-03-02	98	R	2025-09-09	\N
108438	Orozco	Leon	1995-04-25	124	A	2025-10-09	\N
108456	Rudd	Darren	1976-05-10	98	R	2025-10-28	\N
108480	Rollins	Ray	1962-08-23	86	A	2025-10-22	\N
108484	Petrov	Dan	1996-12-13	98	R	2025-10-04	\N
108512	Flett	Wes	1976-11-16	98	R	2025-10-22	\N
108534	Leavitt	Paul	1994-06-06	238	A	2025-11-16	\N
108560	Deaver	Blake	2000-11-23	238	A	2025-11-10	\N
108592	Akers	Roger	1976-07-06	98	R	2025-11-22	\N
108613	Colvin	Jake	1974-07-22	124	A	2025-11-25	\N
108635	Platt	Jill	1978-06-26	86	A	2025-12-11	\N
108672	Jepsen	Wayne	1973-05-15	370	M	2025-12-08	\N
108689	Prather	Ted	1990-02-03	98	R	2025-12-19	\N
108708	Munson	Lee	2002-09-10	86	A	2025-12-07	\N
108722	Kovac	Megan	1981-03-20	98	R	2026-01-15	\N
108759	Erwin	Nick	1966-10-15	44	A	2026-01-20	\N
108789	Erwin	Wayne	1965-01-18	238	A	2026-01-25	\N
108822	Zimmer	Terry	1976-01-18	86	A	2026-01-19	\N
108854	Merrill	Victor	1982-09-12	238	A	2026-02-23	\N
108868	Shively	Andrew	2001-06-22	98	R	2026-02-07	\N
108875	Hansen	Jake	1993-01-10	44	A	2026-02-27	\N
108888	Paulson	Ron	1994-09-07	98	R	2026-02-23	\N
108924	Sizemore	Wade	1999-04-19	86	A	2026-03-21	\N
108936	Walden	Dwayne	2000-06-21	98	R	2026-03-25	\N
108950	Gaines	Rick	1964-01-03	370	M	2026-04-09	\N
108980	Mathison	Levi	1961-07-02	238	A	2026-04-20	\N
109008	Hadley	Brandon	1999-03-28	238	A	2026-04-13	\N
109017	Maddox	Steve	1961-08-08	98	R	2026-04-07	\N
109025	Medina	Troy	1985-01-12	98	R	2026-04-13	\N
109042	Ramsey	Jon	1984-01-27	238	A	2026-04-06	\N
109082	Mercer	Nick	1982-04-05	44	A	2026-04-23	\N
109105	Pickett	Mike	1984-06-12	98	R	2026-04-07	\N
109116	Callahan	Mario	1970-01-24	238	A	2026-04-22	\N
109121	Hendricks	Kevin	1981-04-25	44	A	2026-05-14	\N
109136	Ellingson	Paul	1998-03-15	98	R	2026-05-21	\N
109150	Arneson	Victor	1963-12-05	44	A	2026-05-18	\N
109185	Moffitt	John	1965-10-17	98	R	2026-05-22	\N
109215	Ramsey	Todd	1996-08-15	124	A	2026-05-27	\N
109223	Voss	Wade	1980-04-25	86	A	2026-05-22	\N
109233	Bickford	Jacob	1986-07-21	238	A	2026-05-13	\N
109250	Dalton	Tyler	1998-11-05	238	A	2026-06-18	\N
109277	Yarbrough	Corey	1999-08-21	98	R	2026-06-13	\N
109295	Petrov	Brandon	1993-10-16	238	A	2026-06-28	\N
109303	Briggs	Karl	1994-05-28	98	R	2026-06-20	\N
109340	Wilder	Dan	1966-03-17	124	A	2026-06-18	\N
\.


--
-- Data for Name: plan; Type: TABLE DATA; Schema: hb; Owner: -
--

COPY hb.plan (plan_code, plan_name) FROM stdin;
A	Commercial
R	Residential
M	Maintenance
\.


--
-- Data for Name: plan_rate; Type: TABLE DATA; Schema: hb; Owner: -
--

COPY hb.plan_rate (plan_code, effective_month, monthly_charge, max_bank, initial_hours) FROM stdin;
A	2025-01-01	125.00	750.00	300.00
A	2026-01-01	130.00	780.00	300.00
R	2025-01-01	110.00	660.00	250.00
R	2026-07-01	115.00	690.00	250.00
M	2025-01-01	120.00	480.00	240.00
\.


--
-- Data for Name: posting_run; Type: TABLE DATA; Schema: hb; Owner: -
--

COPY hb.posting_run (run_id, work_month, coverage_month, status, run_at, run_by, reversed_at, reversed_by, reverse_reason) FROM stdin;
212	2024-12-01	2025-02-01	P	2025-01-21 10:46:14	legacy	\N	\N	\N
213	2025-01-01	2025-03-01	P	2025-02-21 10:47:22	legacy	\N	\N	\N
214	2025-02-01	2025-04-01	P	2025-03-21 13:32:50	legacy	\N	\N	\N
215	2025-03-01	2025-05-01	P	2025-04-21 11:16:12	legacy	\N	\N	\N
216	2025-04-01	2025-06-01	P	2025-05-21 09:11:53	legacy	\N	\N	\N
217	2025-05-01	2025-07-01	P	2025-06-23 13:49:58	legacy	\N	\N	\N
218	2025-06-01	2025-08-01	P	2025-07-21 13:36:32	legacy	\N	\N	\N
219	2025-07-01	2025-09-01	P	2025-08-21 09:00:56	legacy	\N	\N	\N
220	2025-08-01	2025-10-01	P	2025-09-22 10:23:06	legacy	\N	\N	\N
221	2025-09-01	2025-11-01	P	2025-10-21 10:43:11	legacy	\N	\N	\N
222	2025-10-01	2025-12-01	P	2025-11-21 12:16:38	legacy	\N	\N	\N
223	2025-11-01	2026-01-01	P	2025-12-22 11:35:41	legacy	\N	\N	\N
224	2025-12-01	2026-02-01	P	2026-01-21 12:18:32	legacy	\N	\N	\N
225	2026-01-01	2026-03-01	P	2026-02-23 09:00:20	legacy	\N	\N	\N
226	2026-02-01	2026-04-01	P	2026-03-23 12:27:40	legacy	\N	\N	\N
227	2026-03-01	2026-05-01	P	2026-04-21 09:59:54	legacy	\N	\N	\N
228	2026-04-01	2026-06-01	P	2026-05-21 09:12:40	post_job	\N	\N	\N
229	2026-05-01	2026-07-01	P	2026-06-22 09:05:18	post_job	\N	\N	\N
\.


--
-- Data for Name: remittance; Type: TABLE DATA; Schema: hb; Owner: -
--

COPY hb.remittance (remit_id, employer_id, work_month, received_on, status, accepted_at, posted_run_id) FROM stdin;
20612	1125	2025-01-01	2025-02-03	A	2025-02-06 12:21:34	213
20613	1230	2025-01-01	2025-02-05	A	2025-02-10 13:32:54	213
20614	1104	2025-01-01	2025-02-06	A	2025-02-07 16:07:34	213
20615	1225	2025-01-01	2025-02-06	A	2025-02-06 13:58:24	213
20616	1112	2025-01-01	2025-02-07	A	2025-02-07 13:44:51	213
20617	1141	2025-01-01	2025-02-07	A	2025-02-07 14:57:21	213
20618	1146	2025-01-01	2025-02-07	A	2025-02-07 10:17:38	213
20619	1175	2025-01-01	2025-02-07	A	2025-02-12 13:59:01	213
20620	1188	2025-01-01	2025-02-07	A	2025-02-07 16:25:57	213
20621	1301	2025-01-01	2025-02-07	A	2025-02-07 09:04:32	213
20622	1314	2025-01-01	2025-02-07	A	2025-02-07 08:57:19	213
20623	1154	2025-01-01	2025-02-09	A	2025-02-10 09:05:14	213
20624	1272	2025-01-01	2025-02-09	A	2025-02-10 11:31:12	213
20625	1209	2025-01-01	2025-02-10	A	2025-02-10 14:01:26	213
20626	1196	2025-01-01	2025-02-11	A	2025-02-11 12:58:39	213
20627	1259	2025-01-01	2025-02-11	A	2025-02-11 09:18:27	213
20628	1167	2025-01-01	2025-02-12	A	2025-02-12 14:35:51	213
20629	1183	2025-01-01	2025-02-13	A	2025-02-13 16:59:35	213
20630	1204	2025-01-01	2025-02-14	A	2025-02-14 15:43:24	213
20631	1267	2025-01-01	2025-02-14	A	2025-02-14 09:11:33	213
20632	1280	2025-01-01	2025-02-14	A	2025-02-14 15:37:09	213
20633	1251	2025-01-01	2025-02-15	A	2025-02-20 21:26:53	213
20634	1288	2025-01-01	2025-02-15	A	2025-02-19 13:03:03	213
20635	1120	2025-01-01	2025-02-16	A	2025-02-20 09:08:36	213
20636	1217	2025-01-01	2025-02-17	A	2025-02-17 15:48:01	213
20637	1309	2025-01-01	2025-02-17	A	2025-02-20 10:46:03	213
20638	1133	2025-01-01	2025-02-19	A	2025-02-20 19:25:11	213
20639	1238	2025-01-01	2025-02-19	A	2025-02-19 10:06:44	213
20640	1162	2025-01-01	2025-02-20	A	2025-02-20 11:54:44	213
20641	1293	2025-01-01	2025-02-20	A	2025-02-21 10:36:48	214
20642	1246	2025-01-01	2025-02-27	A	2025-02-27 10:59:42	214
20643	1204	2025-02-01	2025-03-05	A	2025-03-06 11:32:49	214
20644	1183	2025-02-01	2025-03-06	A	2025-03-07 14:38:37	214
20645	1280	2025-02-01	2025-03-06	A	2025-03-06 12:49:50	214
20646	1125	2025-02-01	2025-03-07	A	2025-03-07 12:04:49	214
20647	1146	2025-02-01	2025-03-07	A	2025-03-07 16:08:35	214
20648	1120	2025-02-01	2025-03-08	A	2025-03-12 16:56:11	214
20649	1188	2025-02-01	2025-03-08	X	\N	\N
20650	1188	2025-02-01	2025-03-09	A	2025-03-14 11:02:20	214
20651	1238	2025-02-01	2025-03-09	A	2025-03-11 15:50:47	214
20652	1314	2025-02-01	2025-03-10	A	2025-03-14 08:06:45	214
20653	1288	2025-02-01	2025-03-11	A	2025-03-14 11:55:35	214
20654	1225	2025-02-01	2025-03-12	A	2025-03-12 15:30:32	214
20655	1267	2025-02-01	2025-03-13	A	2025-03-18 09:23:56	214
20656	1112	2025-02-01	2025-03-14	A	2025-03-14 10:24:49	214
20657	1141	2025-02-01	2025-03-14	A	2025-03-14 16:40:30	214
20658	1167	2025-02-01	2025-03-14	A	2025-03-14 10:24:00	214
20659	1196	2025-02-01	2025-03-14	A	2025-03-14 11:38:07	214
20660	1209	2025-02-01	2025-03-14	A	2025-03-14 11:02:27	214
20661	1217	2025-02-01	2025-03-14	A	2025-03-14 10:23:32	214
20662	1309	2025-02-01	2025-03-15	A	2025-03-17 16:19:22	214
20663	1272	2025-02-01	2025-03-16	A	2025-03-19 15:59:13	214
20664	1162	2025-02-01	2025-03-17	A	2025-03-17 15:43:27	214
20665	1175	2025-02-01	2025-03-17	X	\N	\N
20666	1251	2025-02-01	2025-03-17	A	2025-03-17 11:42:30	214
20667	1259	2025-02-01	2025-03-17	A	2025-03-18 08:41:09	214
20668	1293	2025-02-01	2025-03-17	A	2025-03-17 09:06:12	214
20669	1175	2025-02-01	2025-03-18	A	2025-03-18 12:21:05	214
20670	1133	2025-02-01	2025-03-19	A	2025-03-19 09:29:08	214
20671	1246	2025-02-01	2025-03-19	A	2025-03-19 16:24:57	214
20672	1301	2025-02-01	2025-03-19	A	2025-03-19 12:49:52	214
20673	1154	2025-02-01	2025-03-20	A	2025-03-20 13:02:37	214
20674	1230	2025-02-01	2025-03-21	A	2025-03-21 13:53:54	215
20675	1104	2025-02-01	2025-03-26	A	2025-03-26 08:37:48	215
20676	1162	2025-03-01	2025-04-04	A	2025-04-04 10:47:02	215
20677	1167	2025-03-01	2025-04-04	A	2025-04-04 08:37:28	215
20678	1196	2025-03-01	2025-04-04	A	2025-04-04 10:19:00	215
20679	1259	2025-03-01	2025-04-04	A	2025-04-04 08:19:00	215
20680	1314	2025-03-01	2025-04-04	A	2025-04-04 10:22:19	215
20681	1217	2025-03-01	2025-04-06	A	2025-04-07 10:28:25	215
20682	1154	2025-03-01	2025-04-07	A	2025-04-07 16:58:54	215
20683	1175	2025-03-01	2025-04-09	A	2025-04-11 10:50:58	215
20684	1272	2025-03-01	2025-04-10	A	2025-04-10 16:53:24	215
20685	1104	2025-03-01	2025-04-11	A	2025-04-11 14:22:31	215
20686	1141	2025-03-01	2025-04-11	A	2025-04-11 12:24:27	215
20687	1146	2025-03-01	2025-04-11	A	2025-04-11 13:43:22	215
20688	1309	2025-03-01	2025-04-11	A	2025-04-11 14:57:06	215
20689	1188	2025-03-01	2025-04-12	A	2025-04-14 10:13:58	215
20690	1112	2025-03-01	2025-04-14	A	2025-04-14 12:40:13	215
20691	1204	2025-03-01	2025-04-14	A	2025-04-18 16:36:45	215
20692	1225	2025-03-01	2025-04-14	A	2025-04-14 11:34:30	215
20693	1251	2025-03-01	2025-04-14	A	2025-04-18 12:28:08	215
20694	1120	2025-03-01	2025-04-15	A	2025-04-15 13:43:56	215
20695	1133	2025-03-01	2025-04-15	A	2025-04-15 11:21:41	215
20696	1183	2025-03-01	2025-04-15	A	2025-04-15 10:04:15	215
20697	1288	2025-03-01	2025-04-15	A	2025-04-15 15:19:58	215
20698	1230	2025-03-01	2025-04-16	A	2025-04-16 15:59:05	215
20699	1238	2025-03-01	2025-04-16	A	2025-04-16 12:39:23	215
20700	1267	2025-03-01	2025-04-16	A	2025-04-16 11:26:43	215
20701	1246	2025-03-01	2025-04-17	A	2025-04-18 13:27:52	215
20702	1280	2025-03-01	2025-04-17	A	2025-04-17 09:40:25	215
20703	1293	2025-03-01	2025-04-17	A	2025-04-17 15:31:16	215
20704	1209	2025-03-01	2025-04-18	A	2025-04-18 10:38:12	215
20705	1301	2025-03-01	2025-04-18	A	2025-04-18 14:37:48	215
20706	1125	2025-03-01	2025-04-27	A	2025-04-28 10:39:55	216
20707	1217	2025-04-01	2025-05-04	A	2025-05-08 14:51:57	216
20708	1246	2025-04-01	2025-05-04	A	2025-05-09 14:59:23	216
20709	1188	2025-04-01	2025-05-05	A	2025-05-06 16:48:38	216
20710	1238	2025-04-01	2025-05-05	A	2025-05-06 08:54:40	216
20711	1272	2025-04-01	2025-05-05	A	2025-05-09 13:55:12	216
20712	1204	2025-04-01	2025-05-06	A	2025-05-06 08:50:16	216
20713	1314	2025-04-01	2025-05-06	A	2025-05-06 09:16:29	216
20714	1125	2025-04-01	2025-05-07	A	2025-05-07 14:11:19	216
20715	1112	2025-04-01	2025-05-09	A	2025-05-12 09:20:41	216
20716	1120	2025-04-01	2025-05-09	A	2025-05-09 12:32:36	216
20717	1141	2025-04-01	2025-05-09	A	2025-05-09 13:14:58	216
20718	1146	2025-04-01	2025-05-09	A	2025-05-09 09:08:56	216
20719	1162	2025-04-01	2025-05-09	A	2025-05-09 15:04:50	216
20720	1225	2025-04-01	2025-05-09	A	2025-05-09 10:47:27	216
20721	1259	2025-04-01	2025-05-09	A	2025-05-09 15:09:50	216
20722	1267	2025-04-01	2025-05-10	A	2025-05-13 14:27:51	216
20723	1154	2025-04-01	2025-05-12	A	2025-05-14 14:52:01	216
20724	1175	2025-04-01	2025-05-12	A	2025-05-12 12:58:15	216
20725	1230	2025-04-01	2025-05-12	A	2025-05-16 09:09:32	216
20726	1301	2025-04-01	2025-05-12	A	2025-05-12 12:07:46	216
20727	1196	2025-04-01	2025-05-13	A	2025-05-13 13:48:50	216
20728	1104	2025-04-01	2025-05-14	A	2025-05-14 13:51:30	216
20729	1167	2025-04-01	2025-05-14	A	2025-05-14 11:31:08	216
20730	1183	2025-04-01	2025-05-14	A	2025-05-15 15:57:14	216
20731	1251	2025-04-01	2025-05-14	A	2025-05-14 13:46:42	216
20732	1293	2025-04-01	2025-05-14	A	2025-05-14 14:21:22	216
20733	1280	2025-04-01	2025-05-15	A	2025-05-19 16:20:12	216
20734	1309	2025-04-01	2025-05-16	A	2025-05-16 11:26:41	216
20735	1288	2025-04-01	2025-05-20	A	2025-05-20 17:06:00	216
20736	1133	2025-04-01	2025-05-22	A	2025-05-22 12:13:57	217
20737	1209	2025-04-01	2025-05-26	A	2025-05-26 11:05:14	217
20738	1230	2025-05-01	2025-06-02	A	2025-06-06 14:22:33	217
20739	1259	2025-05-01	2025-06-05	A	2025-06-05 08:16:14	217
20740	1301	2025-05-01	2025-06-05	A	2025-06-10 13:24:11	217
20741	1141	2025-05-01	2025-06-06	A	2025-06-06 15:42:46	217
20742	1154	2025-05-01	2025-06-06	A	2025-06-06 09:31:13	217
20743	1196	2025-05-01	2025-06-06	A	2025-06-06 12:09:26	217
20744	1209	2025-05-01	2025-06-06	A	2025-06-06 15:50:47	217
20745	1238	2025-05-01	2025-06-07	A	2025-06-10 14:37:10	217
20746	1246	2025-05-01	2025-06-07	A	2025-06-09 08:02:31	217
20747	1267	2025-05-01	2025-06-07	A	2025-06-09 14:13:24	217
20748	1183	2025-05-01	2025-06-09	A	2025-06-10 12:35:46	217
20749	1133	2025-05-01	2025-06-10	A	2025-06-10 15:55:06	217
20750	1146	2025-05-01	2025-06-10	A	2025-06-10 13:38:29	217
20751	1314	2025-05-01	2025-06-10	A	2025-06-11 10:02:01	217
20752	1112	2025-05-01	2025-06-11	A	2025-06-13 12:33:50	217
20753	1125	2025-05-01	2025-06-11	A	2025-06-11 11:24:14	217
20754	1162	2025-05-01	2025-06-11	A	2025-06-12 11:39:08	217
20755	1188	2025-05-01	2025-06-11	A	2025-06-11 13:45:11	217
20756	1293	2025-05-01	2025-06-11	A	2025-06-16 14:24:49	217
20757	1309	2025-05-01	2025-06-11	A	2025-06-11 14:24:08	217
20758	1104	2025-05-01	2025-06-13	A	2025-06-13 12:05:58	217
20759	1175	2025-05-01	2025-06-13	A	2025-06-13 13:40:39	217
20760	1217	2025-05-01	2025-06-13	A	2025-06-13 10:00:12	217
20761	1225	2025-05-01	2025-06-13	A	2025-06-13 15:36:22	217
20762	1280	2025-05-01	2025-06-13	A	2025-06-13 09:16:08	217
20763	1120	2025-05-01	2025-06-14	A	2025-06-19 10:29:32	217
20764	1272	2025-05-01	2025-06-16	A	2025-06-16 14:06:23	217
20765	1204	2025-05-01	2025-06-18	A	2025-06-18 11:58:03	217
20766	1251	2025-05-01	2025-06-19	A	2025-06-19 16:08:48	217
20767	1167	2025-05-01	2025-06-20	A	2025-06-20 16:31:46	217
20768	1288	2025-05-01	2025-06-22	A	2025-06-25 15:28:14	218
20769	1293	2025-06-01	2025-07-01	A	2025-07-04 16:17:00	218
20770	1309	2025-06-01	2025-07-01	A	2025-07-04 15:18:34	218
20771	1196	2025-06-01	2025-07-02	A	2025-07-04 10:54:18	218
20772	1280	2025-06-01	2025-07-02	A	2025-07-07 08:29:16	218
20773	1314	2025-06-01	2025-07-03	A	2025-07-04 12:40:18	218
20774	1154	2025-06-01	2025-07-04	A	2025-07-08 08:40:01	218
20775	1251	2025-06-01	2025-07-04	A	2025-07-04 15:15:28	218
20776	1259	2025-06-01	2025-07-04	A	2025-07-04 08:14:11	218
20777	1267	2025-06-01	2025-07-04	A	2025-07-04 08:08:05	218
20778	1120	2025-06-01	2025-07-05	A	2025-07-08 16:34:21	218
20779	1125	2025-06-01	2025-07-07	A	2025-07-07 11:39:46	218
20780	1175	2025-06-01	2025-07-07	A	2025-07-07 16:46:38	218
20781	1204	2025-06-01	2025-07-07	A	2025-07-07 14:01:07	218
20782	1162	2025-06-01	2025-07-08	A	2025-07-08 09:21:52	218
20783	1230	2025-06-01	2025-07-08	A	2025-07-11 12:32:13	218
20784	1141	2025-06-01	2025-07-09	A	2025-07-09 10:35:53	218
20785	1112	2025-06-01	2025-07-10	A	2025-07-15 10:56:47	218
20786	1133	2025-06-01	2025-07-10	A	2025-07-11 14:49:17	218
20787	1188	2025-06-01	2025-07-10	A	2025-07-10 10:38:30	218
20788	1104	2025-06-01	2025-07-11	A	2025-07-11 13:34:44	218
20789	1209	2025-06-01	2025-07-11	A	2025-07-11 12:06:39	218
20790	1217	2025-06-01	2025-07-11	A	2025-07-11 12:23:05	218
20791	1225	2025-06-01	2025-07-11	A	2025-07-11 13:15:59	218
20792	1238	2025-06-01	2025-07-11	A	2025-07-11 12:18:47	218
20793	1301	2025-06-01	2025-07-11	A	2025-07-11 16:33:22	218
20794	1288	2025-06-01	2025-07-13	A	2025-07-18 10:50:07	218
20795	1272	2025-06-01	2025-07-14	A	2025-07-14 11:48:56	218
20796	1167	2025-06-01	2025-07-17	A	2025-07-20 10:29:03	218
20797	1146	2025-06-01	2025-07-18	A	2025-07-18 15:37:58	218
20798	1183	2025-06-01	2025-07-18	A	2025-07-18 12:16:19	218
20799	1246	2025-06-01	2025-07-18	A	2025-07-18 14:29:50	218
20800	1167	2025-07-01	2025-08-01	A	2025-08-05 08:43:41	219
20801	1314	2025-07-01	2025-08-01	A	2025-08-06 14:25:01	219
20802	1259	2025-07-01	2025-08-02	X	\N	\N
20803	1259	2025-07-01	2025-08-04	A	2025-08-05 13:44:13	219
20804	1162	2025-07-01	2025-08-06	A	2025-08-06 09:44:45	219
20805	1217	2025-07-01	2025-08-06	A	2025-08-08 14:38:23	219
20806	1246	2025-07-01	2025-08-06	A	2025-08-06 13:48:45	219
20807	1293	2025-07-01	2025-08-06	A	2025-08-06 10:04:27	219
20808	1112	2025-07-01	2025-08-07	A	2025-08-08 14:27:35	219
20809	1230	2025-07-01	2025-08-07	A	2025-08-12 13:12:20	219
20810	1251	2025-07-01	2025-08-07	A	2025-08-07 08:24:48	219
20811	1272	2025-07-01	2025-08-07	A	2025-08-07 12:48:23	219
20812	1125	2025-07-01	2025-08-08	A	2025-08-08 13:29:49	219
20813	1225	2025-07-01	2025-08-08	A	2025-08-08 11:09:59	219
20814	1301	2025-07-01	2025-08-08	A	2025-08-08 10:54:20	219
20815	1141	2025-07-01	2025-08-11	A	2025-08-11 08:24:36	219
20816	1188	2025-07-01	2025-08-11	A	2025-08-11 13:12:13	219
20817	1146	2025-07-01	2025-08-12	A	2025-08-13 14:25:20	219
20818	1209	2025-07-01	2025-08-12	A	2025-08-12 14:17:36	219
20819	1154	2025-07-01	2025-08-13	A	2025-08-15 09:30:06	219
20820	1288	2025-07-01	2025-08-13	A	2025-08-13 14:01:11	219
20821	1120	2025-07-01	2025-08-15	A	2025-08-15 10:22:59	219
20822	1133	2025-07-01	2025-08-15	A	2025-08-15 10:25:05	219
20823	1183	2025-07-01	2025-08-15	A	2025-08-15 09:13:39	219
20824	1238	2025-07-01	2025-08-15	A	2025-08-15 08:03:30	219
20825	1267	2025-07-01	2025-08-15	A	2025-08-15 16:50:07	219
20826	1104	2025-07-01	2025-08-18	A	2025-08-18 09:05:42	219
20827	1175	2025-07-01	2025-08-18	A	2025-08-20 17:54:03	219
20828	1204	2025-07-01	2025-08-20	A	2025-08-20 13:08:29	219
20829	1309	2025-07-01	2025-08-20	A	2025-08-20 15:35:36	219
20830	1280	2025-07-01	2025-08-24	A	2025-08-25 15:32:34	220
20831	1196	2025-07-01	2025-08-26	A	2025-08-26 16:25:39	220
20832	1238	2025-08-01	2025-09-01	A	2025-09-05 15:47:40	220
20833	1280	2025-08-01	2025-09-01	A	2025-09-05 11:16:03	220
20834	1141	2025-08-01	2025-09-03	A	2025-09-08 16:42:10	220
20835	1104	2025-08-01	2025-09-04	A	2025-09-05 10:02:32	220
20836	1125	2025-08-01	2025-09-05	A	2025-09-05 15:33:33	220
20837	1267	2025-08-01	2025-09-05	A	2025-09-05 08:01:29	220
20838	1175	2025-08-01	2025-09-07	A	2025-09-12 10:20:28	220
20839	1133	2025-08-01	2025-09-08	A	2025-09-08 10:17:02	220
20840	1272	2025-08-01	2025-09-08	A	2025-09-08 11:39:52	220
20841	1309	2025-08-01	2025-09-08	A	2025-09-08 11:38:17	220
20842	1167	2025-08-01	2025-09-09	A	2025-09-09 16:59:31	220
20843	1196	2025-08-01	2025-09-09	A	2025-09-10 16:38:46	220
20844	1251	2025-08-01	2025-09-09	A	2025-09-11 16:08:57	220
20845	1162	2025-08-01	2025-09-10	A	2025-09-12 12:58:53	220
20846	1204	2025-08-01	2025-09-10	A	2025-09-10 09:29:29	220
20847	1217	2025-08-01	2025-09-10	A	2025-09-11 15:04:53	220
20848	1230	2025-08-01	2025-09-10	A	2025-09-15 12:19:21	220
20849	1314	2025-08-01	2025-09-10	A	2025-09-10 12:02:44	220
20850	1112	2025-08-01	2025-09-12	A	2025-09-12 10:18:03	220
20851	1120	2025-08-01	2025-09-12	A	2025-09-12 12:55:51	220
20852	1146	2025-08-01	2025-09-12	A	2025-09-12 08:04:21	220
20853	1154	2025-08-01	2025-09-12	A	2025-09-12 10:58:04	220
20854	1246	2025-08-01	2025-09-13	A	2025-09-18 13:51:52	220
20855	1288	2025-08-01	2025-09-16	A	2025-09-16 11:16:12	220
20856	1301	2025-08-01	2025-09-16	A	2025-09-16 16:44:19	220
20857	1225	2025-08-01	2025-09-18	A	2025-09-19 11:51:58	220
20858	1209	2025-08-01	2025-09-20	A	2025-09-20 14:02:31	220
20859	1183	2025-08-01	2025-09-23	A	2025-09-26 15:33:52	221
20860	1188	2025-08-01	2025-09-25	A	2025-09-25 16:58:11	221
20861	1293	2025-08-01	2025-09-25	A	2025-09-25 14:15:13	221
20862	1259	2025-08-01	2025-09-26	A	2025-09-26 13:30:00	221
20863	1272	2025-09-01	2025-10-01	A	2025-10-03 09:00:18	221
20864	1301	2025-09-01	2025-10-01	A	2025-10-06 09:11:13	221
20865	1293	2025-09-01	2025-10-03	A	2025-10-03 11:54:37	221
20866	1188	2025-09-01	2025-10-04	A	2025-10-08 08:35:08	221
20867	1196	2025-09-01	2025-10-04	A	2025-10-08 12:25:38	221
20868	1183	2025-09-01	2025-10-05	A	2025-10-08 10:04:28	221
20869	1120	2025-09-01	2025-10-06	A	2025-10-10 11:27:34	221
20870	1141	2025-09-01	2025-10-07	A	2025-10-08 11:01:35	221
20871	1204	2025-09-01	2025-10-07	A	2025-10-07 15:20:40	221
20872	1259	2025-09-01	2025-10-07	A	2025-10-10 13:55:36	221
20873	1288	2025-09-01	2025-10-07	A	2025-10-10 14:45:06	221
20874	1112	2025-09-01	2025-10-08	A	2025-10-08 13:07:22	221
20875	1230	2025-09-01	2025-10-08	A	2025-10-08 09:23:19	221
20876	1209	2025-09-01	2025-10-09	A	2025-10-09 13:22:27	221
20877	1238	2025-09-01	2025-10-09	A	2025-10-09 10:44:52	221
20878	1246	2025-09-01	2025-10-09	A	2025-10-09 15:23:40	221
20879	1125	2025-09-01	2025-10-10	A	2025-10-10 09:45:37	221
20880	1162	2025-09-01	2025-10-10	A	2025-10-13 16:57:46	221
20881	1175	2025-09-01	2025-10-10	A	2025-10-10 13:59:02	221
20882	1225	2025-09-01	2025-10-10	A	2025-10-15 16:05:06	221
20883	1267	2025-09-01	2025-10-10	A	2025-10-10 10:00:27	221
20884	1167	2025-09-01	2025-10-14	X	\N	\N
20885	1280	2025-09-01	2025-10-14	A	2025-10-14 14:11:57	221
20886	1309	2025-09-01	2025-10-14	A	2025-10-14 12:58:15	221
20887	1167	2025-09-01	2025-10-15	A	2025-10-17 08:41:22	221
20888	1133	2025-09-01	2025-10-16	X	\N	\N
20889	1251	2025-09-01	2025-10-16	A	2025-10-17 09:14:36	221
20890	1133	2025-09-01	2025-10-17	A	2025-10-17 16:34:34	221
20891	1146	2025-09-01	2025-10-17	A	2025-10-17 13:48:43	221
20892	1217	2025-09-01	2025-10-17	A	2025-10-17 14:42:52	221
20893	1314	2025-09-01	2025-10-17	A	2025-10-17 12:35:20	221
20894	1154	2025-09-01	2025-10-20	A	2025-10-20 14:46:15	221
20895	1104	2025-09-01	2025-10-22	A	2025-10-22 10:03:21	222
20896	1314	2025-10-01	2025-11-01	A	2025-11-05 09:15:22	222
20897	1183	2025-10-01	2025-11-04	A	2025-11-07 15:16:52	222
20898	1238	2025-10-01	2025-11-04	X	\N	\N
20899	1167	2025-10-01	2025-11-05	A	2025-11-05 15:25:12	222
20900	1238	2025-10-01	2025-11-06	A	2025-11-07 13:19:35	222
20901	1120	2025-10-01	2025-11-07	A	2025-11-07 16:57:46	222
20902	1188	2025-10-01	2025-11-07	A	2025-11-07 16:26:09	222
20903	1209	2025-10-01	2025-11-07	A	2025-11-07 12:22:50	222
20904	1217	2025-10-01	2025-11-07	A	2025-11-07 14:59:51	222
20905	1225	2025-10-01	2025-11-07	A	2025-11-07 15:50:13	222
20906	1251	2025-10-01	2025-11-07	A	2025-11-07 11:26:50	222
20907	1309	2025-10-01	2025-11-07	A	2025-11-07 12:41:29	222
20908	1196	2025-10-01	2025-11-09	A	2025-11-14 12:47:54	222
20909	1246	2025-10-01	2025-11-09	A	2025-11-14 13:08:00	222
20910	1293	2025-10-01	2025-11-09	A	2025-11-12 09:31:05	222
20911	1154	2025-10-01	2025-11-10	A	2025-11-14 08:17:50	222
20912	1175	2025-10-01	2025-11-12	A	2025-11-12 13:12:11	222
20913	1280	2025-10-01	2025-11-12	A	2025-11-12 12:21:54	222
20914	1288	2025-10-01	2025-11-12	A	2025-11-12 11:48:35	222
20915	1125	2025-10-01	2025-11-13	A	2025-11-13 14:01:47	222
20916	1267	2025-10-01	2025-11-13	A	2025-11-14 11:11:04	222
20917	1162	2025-10-01	2025-11-14	A	2025-11-14 09:57:22	222
20918	1272	2025-10-01	2025-11-14	A	2025-11-19 10:18:31	222
20919	1230	2025-10-01	2025-11-16	X	\N	\N
20920	1112	2025-10-01	2025-11-17	A	2025-11-17 16:20:54	222
20921	1141	2025-10-01	2025-11-17	A	2025-11-20 12:27:58	222
20922	1259	2025-10-01	2025-11-17	A	2025-11-18 13:53:25	222
20923	1133	2025-10-01	2025-11-18	A	2025-11-19 10:04:47	222
20924	1230	2025-10-01	2025-11-18	A	2025-11-18 16:28:19	222
20925	1104	2025-10-01	2025-11-19	A	2025-11-19 12:02:43	222
20926	1146	2025-10-01	2025-11-20	A	2025-11-20 16:01:20	222
20927	1301	2025-10-01	2025-11-20	A	2025-11-20 13:05:48	222
20928	1204	2025-10-01	2025-11-21	A	2025-11-21 12:05:36	223
20929	1293	2025-11-01	2025-12-01	A	2025-12-05 09:15:03	223
20930	1175	2025-11-01	2025-12-03	A	2025-12-05 09:48:56	223
20931	1125	2025-11-01	2025-12-05	A	2025-12-05 09:43:14	223
20932	1133	2025-11-01	2025-12-05	A	2025-12-05 13:42:59	223
20933	1183	2025-11-01	2025-12-05	A	2025-12-08 16:31:02	223
20934	1251	2025-11-01	2025-12-05	A	2025-12-05 08:06:12	223
20935	1204	2025-11-01	2025-12-06	A	2025-12-08 09:15:31	223
20936	1209	2025-11-01	2025-12-07	A	2025-12-10 08:28:36	223
20937	1230	2025-11-01	2025-12-07	A	2025-12-09 08:24:10	223
20938	1162	2025-11-01	2025-12-08	A	2025-12-12 11:00:47	223
20939	1167	2025-11-01	2025-12-08	A	2025-12-08 12:53:39	223
20940	1188	2025-11-01	2025-12-08	A	2025-12-12 14:13:51	223
20941	1267	2025-11-01	2025-12-08	A	2025-12-11 10:49:17	223
20942	1225	2025-11-01	2025-12-09	A	2025-12-12 14:27:08	223
20943	1104	2025-11-01	2025-12-10	A	2025-12-12 09:43:34	223
20944	1314	2025-11-01	2025-12-10	A	2025-12-10 10:27:17	223
20945	1301	2025-11-01	2025-12-11	A	2025-12-11 14:23:40	223
20946	1146	2025-11-01	2025-12-12	A	2025-12-12 14:13:13	223
20947	1309	2025-11-01	2025-12-12	A	2025-12-12 12:30:43	223
20948	1120	2025-11-01	2025-12-14	A	2025-12-17 12:30:09	223
20949	1154	2025-11-01	2025-12-14	A	2025-12-16 08:45:34	223
20950	1246	2025-11-01	2025-12-15	A	2025-12-15 15:13:49	223
20951	1259	2025-11-01	2025-12-15	A	2025-12-15 10:26:37	223
20952	1238	2025-11-01	2025-12-16	A	2025-12-16 14:46:22	223
20953	1272	2025-11-01	2025-12-17	A	2025-12-19 16:32:39	223
20954	1112	2025-11-01	2025-12-18	A	2025-12-18 10:03:08	223
20955	1280	2025-11-01	2025-12-18	A	2025-12-19 10:36:06	223
20956	1196	2025-11-01	2025-12-19	A	2025-12-19 11:17:37	223
20957	1217	2025-11-01	2025-12-19	A	2025-12-19 09:13:22	223
20958	1141	2025-11-01	2025-12-26	A	2025-12-26 15:17:24	224
20959	1288	2025-11-01	2025-12-26	A	2025-12-26 09:15:35	224
20960	1293	2025-12-01	2026-01-03	X	\N	\N
20961	1162	2025-12-01	2026-01-04	A	2026-01-05 13:39:26	224
20962	1209	2025-12-01	2026-01-04	A	2026-01-09 13:11:54	224
20963	1246	2025-12-01	2026-01-04	A	2026-01-06 15:39:46	224
20964	1293	2025-12-01	2026-01-04	A	2026-01-09 13:35:12	224
20965	1104	2025-12-01	2026-01-05	A	2026-01-06 13:18:34	224
20966	1188	2025-12-01	2026-01-05	X	\N	\N
20967	1133	2025-12-01	2026-01-06	A	2026-01-06 10:33:07	224
20968	1288	2025-12-01	2026-01-06	A	2026-01-06 14:23:00	224
20969	1112	2025-12-01	2026-01-07	A	2026-01-07 09:34:10	224
20970	1188	2025-12-01	2026-01-07	A	2026-01-07 08:04:08	224
20971	1196	2025-12-01	2026-01-07	A	2026-01-07 15:59:32	224
20972	1230	2025-12-01	2026-01-07	A	2026-01-12 11:02:57	224
20973	1167	2025-12-01	2026-01-09	A	2026-01-13 09:15:46	224
20974	1183	2025-12-01	2026-01-09	A	2026-01-09 15:54:13	224
20975	1204	2025-12-01	2026-01-09	A	2026-01-14 08:34:32	224
20976	1238	2025-12-01	2026-01-09	A	2026-01-09 08:53:43	224
20977	1267	2025-12-01	2026-01-09	A	2026-01-09 08:42:56	224
20978	1280	2025-12-01	2026-01-09	A	2026-01-09 16:34:32	224
20979	1251	2025-12-01	2026-01-11	X	\N	\N
20980	1120	2025-12-01	2026-01-12	A	2026-01-14 10:32:43	224
20981	1251	2025-12-01	2026-01-12	A	2026-01-15 10:06:00	224
20982	1309	2025-12-01	2026-01-12	A	2026-01-12 15:29:26	224
20983	1141	2025-12-01	2026-01-13	A	2026-01-13 11:27:28	224
20984	1217	2025-12-01	2026-01-13	A	2026-01-13 08:22:49	224
20985	1272	2025-12-01	2026-01-13	A	2026-01-16 14:06:01	224
20986	1314	2025-12-01	2026-01-13	A	2026-01-16 16:52:18	224
20987	1175	2025-12-01	2026-01-16	A	2026-01-16 12:53:27	224
20988	1225	2025-12-01	2026-01-16	A	2026-01-16 13:57:36	224
20989	1301	2025-12-01	2026-01-16	A	2026-01-20 16:13:34	224
20990	1125	2025-12-01	2026-01-17	A	2026-01-20 10:15:34	224
20991	1259	2025-12-01	2026-01-18	X	\N	\N
20992	1259	2025-12-01	2026-01-19	A	2026-01-19 12:59:33	224
20993	1146	2025-12-01	2026-01-21	A	2026-01-23 14:57:05	225
20994	1154	2025-12-01	2026-01-23	A	2026-01-23 10:01:56	225
20995	1293	2026-01-01	2026-02-03	A	2026-02-06 09:56:46	225
20996	1259	2026-01-01	2026-02-05	A	2026-02-06 13:40:48	225
20997	1120	2026-01-01	2026-02-06	A	2026-02-06 09:11:11	225
20998	1280	2026-01-01	2026-02-06	A	2026-02-06 13:27:38	225
20999	1204	2026-01-01	2026-02-07	A	2026-02-11 13:31:46	225
21000	1188	2026-01-01	2026-02-08	A	2026-02-10 13:32:39	225
21001	1217	2026-01-01	2026-02-09	A	2026-02-09 09:40:49	225
21002	1162	2026-01-01	2026-02-10	A	2026-02-13 16:28:18	225
21003	1175	2026-01-01	2026-02-10	A	2026-02-10 13:17:21	225
21004	1209	2026-01-01	2026-02-10	A	2026-02-10 12:49:25	225
21005	1225	2026-01-01	2026-02-12	A	2026-02-13 15:05:12	225
21006	1238	2026-01-01	2026-02-12	A	2026-02-12 08:59:18	225
21007	1141	2026-01-01	2026-02-13	A	2026-02-18 10:17:52	225
21008	1154	2026-01-01	2026-02-13	A	2026-02-16 13:58:33	225
21009	1183	2026-01-01	2026-02-13	A	2026-02-13 14:41:14	225
21010	1267	2026-01-01	2026-02-13	A	2026-02-13 12:44:07	225
21011	1288	2026-01-01	2026-02-14	A	2026-02-19 09:42:51	225
21012	1146	2026-01-01	2026-02-15	A	2026-02-19 13:43:38	225
21013	1112	2026-01-01	2026-02-16	A	2026-02-16 13:51:14	225
21014	1133	2026-01-01	2026-02-16	A	2026-02-16 09:24:07	225
21015	1104	2026-01-01	2026-02-17	A	2026-02-17 08:10:04	225
21016	1246	2026-01-01	2026-02-17	A	2026-02-19 08:44:45	225
21017	1251	2026-01-01	2026-02-17	A	2026-02-20 10:41:19	225
21018	1125	2026-01-01	2026-02-18	A	2026-02-18 15:07:12	225
21019	1309	2026-01-01	2026-02-18	A	2026-02-19 10:52:22	225
21020	1167	2026-01-01	2026-02-19	A	2026-02-19 08:25:53	225
21021	1196	2026-01-01	2026-02-20	A	2026-02-20 09:21:49	225
21022	1230	2026-01-01	2026-02-20	A	2026-02-20 11:02:49	225
21023	1272	2026-01-01	2026-02-20	A	2026-02-20 18:53:27	225
21024	1314	2026-01-01	2026-02-20	A	2026-02-20 09:50:22	225
21025	1301	2026-01-01	2026-02-25	A	2026-02-25 15:00:54	226
21026	1246	2026-02-01	2026-03-04	A	2026-03-05 14:10:34	226
21027	1112	2026-02-01	2026-03-05	A	2026-03-05 09:07:17	226
21028	1162	2026-02-01	2026-03-05	A	2026-03-05 09:26:25	226
21029	1288	2026-02-01	2026-03-05	A	2026-03-10 11:43:32	226
21030	1167	2026-02-01	2026-03-06	A	2026-03-06 11:10:02	226
21031	1188	2026-02-01	2026-03-06	A	2026-03-06 10:07:28	226
21032	1238	2026-02-01	2026-03-06	A	2026-03-06 10:33:02	226
21033	1104	2026-02-01	2026-03-07	A	2026-03-12 11:24:30	226
21034	1125	2026-02-01	2026-03-07	A	2026-03-11 14:19:01	226
21035	1293	2026-02-01	2026-03-08	A	2026-03-13 16:16:14	226
21036	1267	2026-02-01	2026-03-09	A	2026-03-11 11:56:34	226
21037	1314	2026-02-01	2026-03-09	A	2026-03-09 09:53:40	226
21038	1225	2026-02-01	2026-03-10	A	2026-03-10 14:40:54	226
21039	1230	2026-02-01	2026-03-10	A	2026-03-13 09:44:47	226
21040	1259	2026-02-01	2026-03-10	A	2026-03-13 16:03:39	226
21041	1280	2026-02-01	2026-03-10	A	2026-03-10 10:34:23	226
21042	1204	2026-02-01	2026-03-11	X	\N	\N
21043	1204	2026-02-01	2026-03-12	A	2026-03-13 16:08:46	226
21044	1209	2026-02-01	2026-03-12	A	2026-03-12 12:00:08	226
21045	1272	2026-02-01	2026-03-12	A	2026-03-12 14:17:22	226
21046	1141	2026-02-01	2026-03-13	A	2026-03-13 10:21:17	226
21047	1146	2026-02-01	2026-03-13	A	2026-03-13 08:21:39	226
21048	1175	2026-02-01	2026-03-13	A	2026-03-13 15:02:59	226
21049	1251	2026-02-01	2026-03-13	A	2026-03-13 14:35:40	226
21050	1301	2026-02-01	2026-03-13	A	2026-03-13 11:03:03	226
21051	1309	2026-02-01	2026-03-13	A	2026-03-13 09:32:17	226
21052	1120	2026-02-01	2026-03-14	A	2026-03-17 11:46:28	226
21053	1183	2026-02-01	2026-03-14	A	2026-03-16 13:41:51	226
21054	1196	2026-02-01	2026-03-14	A	2026-03-16 09:12:37	226
21055	1217	2026-02-01	2026-03-18	A	2026-03-18 16:57:58	226
21056	1154	2026-02-01	2026-03-19	A	2026-03-19 08:14:17	226
21057	1133	2026-02-01	2026-03-26	A	2026-03-26 08:05:37	227
21058	1104	2026-03-01	2026-04-01	A	2026-04-03 15:49:28	227
21059	1209	2026-03-01	2026-04-01	A	2026-04-06 09:23:15	227
21060	1154	2026-03-01	2026-04-04	A	2026-04-09 14:34:54	227
21061	1141	2026-03-01	2026-04-05	A	2026-04-07 12:30:34	227
21062	1175	2026-03-01	2026-04-05	X	\N	\N
21063	1183	2026-03-01	2026-04-05	A	2026-04-10 16:09:44	227
21064	1314	2026-03-01	2026-04-05	A	2026-04-06 14:46:12	227
21065	1133	2026-03-01	2026-04-06	A	2026-04-10 14:38:04	227
21066	1175	2026-03-01	2026-04-06	A	2026-04-10 08:50:01	227
21067	1225	2026-03-01	2026-04-06	A	2026-04-06 16:08:36	227
21068	1246	2026-03-01	2026-04-06	A	2026-04-06 12:11:03	227
21069	1293	2026-03-01	2026-04-06	A	2026-04-06 14:39:51	227
21070	1259	2026-03-01	2026-04-07	A	2026-04-07 14:51:11	227
21071	1288	2026-03-01	2026-04-09	A	2026-04-09 14:00:00	227
21072	1112	2026-03-01	2026-04-10	A	2026-04-10 11:08:56	227
21073	1162	2026-03-01	2026-04-10	A	2026-04-15 14:22:35	227
21074	1238	2026-03-01	2026-04-10	A	2026-04-10 14:37:39	227
21075	1251	2026-03-01	2026-04-10	A	2026-04-14 11:22:48	227
21076	1280	2026-03-01	2026-04-10	A	2026-04-10 14:11:58	227
21077	1120	2026-03-01	2026-04-11	A	2026-04-16 14:47:24	227
21078	1188	2026-03-01	2026-04-12	A	2026-04-15 14:49:06	227
21079	1196	2026-03-01	2026-04-12	A	2026-04-17 08:37:45	227
21080	1125	2026-03-01	2026-04-14	A	2026-04-15 14:12:06	227
21081	1272	2026-03-01	2026-04-14	A	2026-04-14 08:04:28	227
21082	1230	2026-03-01	2026-04-15	A	2026-04-16 08:28:13	227
21083	1267	2026-03-01	2026-04-15	A	2026-04-15 13:19:05	227
21084	1204	2026-03-01	2026-04-17	A	2026-04-17 10:22:54	227
21085	1217	2026-03-01	2026-04-17	A	2026-04-17 14:26:44	227
21086	1309	2026-03-01	2026-04-18	A	2026-04-20 16:30:37	227
21087	1146	2026-03-01	2026-04-20	A	2026-04-20 13:42:14	227
21089	1301	2026-03-01	2026-04-20	A	2026-04-20 20:26:52	227
21129	1141	2026-05-01	2026-06-11	X	\N	\N
21144	1267	2026-05-01	2026-06-16	A	2026-06-20 21:12:41	\N
21145	1146	2026-05-01	2026-06-17	A	2026-06-20 20:03:24	\N
21152	1167	2026-05-01	2026-06-24	A	2026-06-25 16:54:58	\N
21153	1112	2026-06-01	2026-07-01	A	2026-07-03 16:06:44	\N
21154	1125	2026-06-01	2026-07-01	A	2026-07-02 08:07:53	\N
21155	1133	2026-06-01	2026-07-01	H	\N	\N
21156	1162	2026-06-01	2026-07-01	A	2026-07-03 11:20:32	\N
21157	1267	2026-06-01	2026-07-01	A	2026-07-06 13:02:03	\N
21158	1209	2026-06-01	2026-07-02	A	2026-07-02 10:39:37	\N
21159	1217	2026-06-01	2026-07-03	A	2026-07-03 15:42:02	\N
21160	1251	2026-06-01	2026-07-03	A	2026-07-03 09:59:55	\N
21161	1259	2026-06-01	2026-07-03	H	\N	\N
21162	1272	2026-06-01	2026-07-03	A	2026-07-03 13:47:33	\N
21163	1288	2026-06-01	2026-07-06	H	\N	\N
21164	1120	2026-06-01	2026-07-08	A	2026-07-08 16:04:34	\N
21165	1146	2026-06-01	2026-07-08	A	2026-07-08 09:27:50	\N
21166	1309	2026-06-01	2026-07-08	A	2026-07-08 10:56:19	\N
21088	1167	2026-03-01	2026-04-20	A	2026-04-23 08:44:13	228
21090	1146	2026-04-01	2026-05-01	A	2026-05-05 12:35:51	228
21091	1280	2026-04-01	2026-05-01	A	2026-05-05 14:37:09	228
21092	1112	2026-04-01	2026-05-02	A	2026-05-06 09:11:29	228
21093	1238	2026-04-01	2026-05-03	A	2026-05-08 16:57:21	228
21094	1104	2026-04-01	2026-05-04	A	2026-05-08 09:29:04	228
21095	1125	2026-04-01	2026-05-05	A	2026-05-08 09:55:50	228
21096	1167	2026-04-01	2026-05-05	A	2026-05-05 16:40:21	228
21097	1230	2026-04-01	2026-05-05	A	2026-05-05 16:58:34	228
21098	1293	2026-04-01	2026-05-07	A	2026-05-11 16:02:38	228
21099	1120	2026-04-01	2026-05-08	A	2026-05-08 13:57:15	228
21100	1154	2026-04-01	2026-05-08	A	2026-05-08 08:31:17	228
21101	1288	2026-04-01	2026-05-08	A	2026-05-08 11:51:39	228
21102	1267	2026-04-01	2026-05-09	A	2026-05-12 10:44:21	228
21103	1301	2026-04-01	2026-05-09	A	2026-05-11 13:40:13	228
21104	1183	2026-04-01	2026-05-12	A	2026-05-12 12:32:07	228
21105	1188	2026-04-01	2026-05-12	A	2026-05-14 15:43:34	228
21106	1196	2026-04-01	2026-05-12	A	2026-05-12 15:41:25	228
21107	1162	2026-04-01	2026-05-13	A	2026-05-13 13:47:16	228
21108	1246	2026-04-01	2026-05-14	A	2026-05-14 12:38:20	228
21109	1259	2026-04-01	2026-05-14	A	2026-05-14 16:59:48	228
21110	1314	2026-04-01	2026-05-14	A	2026-05-14 15:09:00	228
21111	1204	2026-04-01	2026-05-15	A	2026-05-15 16:40:16	228
21112	1225	2026-04-01	2026-05-15	A	2026-05-19 16:05:28	228
21113	1251	2026-04-01	2026-05-15	A	2026-05-15 11:46:37	228
21114	1309	2026-04-01	2026-05-15	A	2026-05-15 10:56:25	228
21115	1272	2026-04-01	2026-05-16	A	2026-05-19 09:39:47	228
21117	1209	2026-04-01	2026-05-18	A	2026-05-19 10:06:10	228
21116	1141	2026-04-01	2026-05-17	A	2026-05-20 20:23:29	229
21118	1133	2026-04-01	2026-05-20	A	2026-05-20 17:35:25	229
21119	1175	2026-04-01	2026-05-20	A	2026-05-20 12:58:00	229
21120	1217	2026-04-01	2026-05-27	A	2026-05-27 09:07:18	229
21121	1293	2026-05-01	2026-06-01	A	2026-06-05 12:51:50	229
21122	1133	2026-05-01	2026-06-03	A	2026-06-08 10:21:39	229
21123	1314	2026-05-01	2026-06-05	A	2026-06-05 11:14:24	229
21124	1246	2026-05-01	2026-06-06	A	2026-06-08 16:54:15	229
21125	1104	2026-05-01	2026-06-07	A	2026-06-11 09:40:49	229
21126	1238	2026-05-01	2026-06-08	A	2026-06-12 11:42:09	229
21127	1175	2026-05-01	2026-06-09	A	2026-06-09 09:34:40	229
21128	1204	2026-05-01	2026-06-10	A	2026-06-10 11:46:34	229
21130	1209	2026-05-01	2026-06-11	A	2026-06-12 08:47:25	229
21131	1230	2026-05-01	2026-06-11	A	2026-06-12 15:15:34	229
21132	1251	2026-05-01	2026-06-11	A	2026-06-11 08:53:20	229
21133	1272	2026-05-01	2026-06-11	A	2026-06-11 15:09:20	229
21134	1120	2026-05-01	2026-06-12	A	2026-06-12 13:50:32	229
21135	1141	2026-05-01	2026-06-12	A	2026-06-12 16:42:50	229
21136	1188	2026-05-01	2026-06-12	A	2026-06-12 15:22:50	229
21137	1301	2026-05-01	2026-06-12	A	2026-06-12 14:52:21	229
21138	1309	2026-05-01	2026-06-12	A	2026-06-17 08:03:07	229
21139	1288	2026-05-01	2026-06-14	A	2026-06-16 13:25:16	229
21140	1259	2026-05-01	2026-06-15	A	2026-06-15 10:00:10	229
21141	1112	2026-05-01	2026-06-16	A	2026-06-16 09:49:31	229
21142	1125	2026-05-01	2026-06-16	A	2026-06-16 11:07:26	229
21143	1196	2026-05-01	2026-06-16	A	2026-06-17 12:58:45	229
21146	1162	2026-05-01	2026-06-17	A	2026-06-17 16:19:23	229
21147	1225	2026-05-01	2026-06-17	A	2026-06-17 15:25:36	229
21148	1217	2026-05-01	2026-06-18	A	2026-06-18 12:19:02	229
21149	1280	2026-05-01	2026-06-18	A	2026-06-19 08:22:16	229
21150	1154	2026-05-01	2026-06-19	A	2026-06-19 13:29:43	229
21151	1183	2026-05-01	2026-06-19	A	2026-06-19 13:20:13	229
\.


--
-- Data for Name: remittance_line; Type: TABLE DATA; Schema: hb; Owner: -
--

COPY hb.remittance_line (remit_id, line_no, member_id, hours) FROM stdin;
20612	1	107623	162.00
20612	2	104130	150.00
20612	3	104289	32.00
20612	4	103748	126.00
20612	5	106456	152.00
20612	6	106294	92.00
20612	7	102216	100.00
20612	8	101749	44.00
20613	1	102876	124.00
20613	2	105566	148.00
20613	3	106428	108.00
20613	4	105989	27.00
20613	5	107419	114.00
20613	6	101374	99.50
20613	7	105064	88.00
20613	8	101670	162.00
20613	9	102325	114.00
20613	10	105304	111.50
20613	11	104195	44.00
20613	12	102234	166.00
20613	13	100844	114.00
20613	14	102261	132.00
20613	15	107444	153.50
20613	16	105533	68.00
20613	17	105814	70.00
20613	18	103218	102.00
20614	1	104474	46.00
20614	2	101796	124.00
20614	3	103017	114.00
20614	4	102434	116.00
20614	5	101653	127.00
20614	6	102803	150.00
20614	7	104829	170.00
20614	8	104757	98.00
20614	9	101490	81.00
20615	1	104157	68.00
20615	2	101173	59.00
20615	3	107314	104.00
20615	4	103047	168.00
20615	5	105097	108.00
20615	6	101685	60.50
20615	7	105352	98.00
20615	8	103443	94.00
20615	9	106323	128.00
20615	10	104708	112.00
20615	11	102909	137.50
20615	12	103417	64.00
20615	13	104054	100.00
20615	14	107554	38.00
20615	15	105544	84.00
20615	16	100709	90.00
20615	17	106608	132.50
20615	18	103841	96.00
20616	1	102612	74.00
20616	2	101173	45.00
20616	3	104438	75.00
20616	4	103115	112.00
20616	5	106578	108.00
20616	6	101579	122.00
20616	7	103530	166.00
20616	8	107037	102.00
20616	9	105939	78.50
20616	10	104230	151.00
20616	11	102536	115.50
20616	12	102192	64.00
20616	13	101528	88.00
20616	14	100992	106.00
20616	15	101032	120.00
20617	1	105045	21.50
20617	2	102192	85.50
20617	3	103670	104.00
20617	4	102800	66.00
20618	1	105644	162.00
20618	2	104157	48.00
20618	3	104789	115.00
20618	4	100763	116.00
20618	5	104614	128.00
20618	6	107086	160.00
20618	7	107757	70.00
20618	8	106953	53.00
20618	9	105327	65.00
20618	10	104086	114.50
20618	11	100805	103.50
20618	12	106552	109.00
20618	13	100862	114.00
20619	1	103084	33.00
20619	2	102054	138.00
20619	3	107536	33.00
20619	4	104714	111.00
20619	5	102402	64.00
20619	6	104731	114.00
20619	7	104485	164.00
20619	8	102469	101.00
20619	9	101618	172.00
20619	10	104320	100.50
20619	11	105372	132.00
20619	12	104584	40.00
20619	13	103810	92.00
20619	14	106289	130.00
20619	15	106919	168.00
20619	16	102577	108.00
20619	17	102001	156.00
20619	18	101971	37.00
20620	1	100549	24.50
20620	2	106223	120.00
20620	3	105685	110.00
20620	4	106726	106.00
20620	5	106962	44.00
20620	6	106262	106.00
20620	7	101838	134.00
20620	8	102991	174.50
20620	9	105615	127.00
20620	10	105923	100.00
20620	11	107076	93.00
20620	12	104995	102.00
20620	13	105949	85.00
20620	14	103815	100.00
20620	15	105458	40.50
20620	16	103920	140.00
20620	17	105509	81.50
20620	18	102291	94.00
20620	19	103147	112.00
20621	1	103139	110.00
20621	2	107391	158.00
20621	3	100934	116.00
20621	4	101446	40.00
20621	5	100572	52.00
20621	6	102312	109.50
20621	7	104832	58.00
20621	8	101490	21.00
20622	1	105834	92.00
20622	2	103984	38.00
20622	3	103773	102.00
20622	4	106283	112.50
20622	5	103454	102.00
20622	6	104984	92.00
20622	7	101557	118.00
20622	8	103605	152.50
20622	9	106313	106.00
20622	10	107009	110.00
20622	11	106488	158.00
20622	12	105088	124.00
20623	1	106083	53.00
20623	2	107174	124.00
20623	3	102953	117.50
20623	4	101151	124.00
20623	5	100643	142.00
20623	6	102402	28.00
20623	7	105045	40.00
20623	8	106667	130.00
20623	9	103470	112.00
20623	10	105859	107.00
20623	11	104558	104.00
20623	12	104670	108.00
20623	13	101897	128.00
20623	14	106166	155.50
20623	15	105660	90.00
20623	16	107554	72.00
20623	17	107295	88.00
20623	18	102500	122.00
20623	19	106244	172.00
20623	20	101971	67.00
20623	21	100466	110.00
20623	22	106411	116.00
20624	1	107680	134.00
20624	2	102160	120.00
20624	3	104731	56.00
20624	4	107041	114.00
20624	5	101346	146.00
20624	6	103122	108.00
20624	7	107107	122.00
20624	8	104683	122.00
20624	9	100748	64.00
20624	10	105544	46.00
20625	1	101712	119.00
20625	2	105747	106.00
20625	3	101659	84.00
20625	4	102203	90.00
20625	5	106962	54.00
20625	6	101015	45.00
20625	7	101603	112.00
20625	8	104336	104.00
20625	9	102837	100.50
20625	10	102950	102.00
20625	11	106192	110.00
20625	12	107170	106.00
20625	13	101285	47.00
20625	14	103940	110.00
20625	15	106538	120.00
20625	16	104882	106.00
20625	17	101423	120.50
20625	18	101100	110.00
20626	1	103084	47.00
20626	2	106362	148.00
20626	3	105859	39.00
20627	1	101712	47.00
20627	2	100549	89.00
20627	3	104070	94.00
20627	4	107761	61.00
20627	5	105776	114.00
20627	6	101510	162.00
20627	7	100897	112.00
20627	8	105029	118.00
20627	9	105265	160.00
20627	10	103382	28.00
20627	11	102950	74.00
20627	12	107499	120.00
20627	13	103503	122.00
20627	14	101548	84.00
20627	15	101886	148.00
20627	16	106659	106.00
20627	17	105438	116.00
20627	18	100478	144.00
20627	19	100514	35.00
20627	20	103272	134.00
20627	21	105458	91.00
20627	22	103973	110.00
20627	23	105286	102.00
20627	24	103404	112.00
20627	25	100475	146.00
20627	26	100953	84.00
20627	27	102964	121.00
20628	1	104289	18.00
20628	2	103172	102.00
20628	3	106886	127.50
20628	4	101218	106.00
20628	5	103396	110.00
20628	6	103314	52.00
20629	1	100576	118.00
20629	2	107325	102.50
20629	3	103643	66.00
20629	4	105166	111.50
20629	5	107206	128.00
20629	6	106715	88.00
20629	7	106672	111.00
20630	1	102541	100.00
20630	2	106123	102.00
20630	3	105125	125.00
20630	4	106953	107.00
20630	5	103643	17.50
20630	6	100572	66.00
20630	7	103194	96.00
20630	8	103582	148.00
20630	9	101938	105.00
20630	10	101749	52.00
20630	11	104871	118.00
20630	12	105147	158.00
20631	1	103038	88.00
20631	2	103180	98.00
20631	3	100691	124.00
20631	4	101871	89.50
20631	5	106738	88.00
20631	6	102516	114.00
20631	7	106806	44.50
20631	8	105949	39.50
20631	9	101663	37.00
20631	10	101285	47.00
20631	11	106298	68.00
20631	12	107228	70.00
20631	13	106834	100.00
20631	14	106875	92.00
20631	15	104955	116.00
20632	1	106431	156.50
20632	2	106378	108.00
20632	3	103620	120.00
20632	4	107709	164.00
20632	5	102770	112.00
20632	6	103707	109.00
20632	7	106806	115.00
20632	8	100514	51.00
20632	9	101131	122.50
20633	1	101259	116.00
20633	2	106145	76.00
20633	3	102749	62.00
20633	4	103478	102.00
20633	5	104438	33.00
20633	6	102711	77.00
20633	7	101314	129.50
20633	8	102382	108.00
20633	9	106046	150.00
20633	10	105707	115.50
20633	11	100698	108.00
20633	12	103417	38.00
20633	13	106629	70.00
20633	14	106775	46.00
20634	1	106750	134.00
20634	2	104410	154.00
20634	3	107138	131.00
20635	1	106507	116.00
20635	2	102682	88.00
20635	3	103871	79.50
20635	4	105989	73.00
20635	5	102082	130.00
20635	6	102749	54.00
20635	7	105280	78.00
20635	8	102362	110.50
20635	9	100786	76.00
20635	10	101446	58.00
20635	11	104252	164.00
20635	12	101486	114.00
20635	13	106990	84.00
20635	14	107463	160.50
20635	15	100748	40.00
20635	16	105533	32.00
20635	17	103353	117.00
20635	18	106775	56.00
20635	19	101073	119.50
20636	1	104975	92.00
20636	2	104567	108.00
20636	3	106683	88.00
20637	1	105175	114.00
20637	2	107153	128.50
20637	3	104901	116.00
20637	4	103382	78.00
20637	5	103555	64.00
20637	6	107363	98.00
20637	7	101432	115.00
20637	8	107076	25.00
20637	9	104383	124.50
20637	10	107228	22.00
20637	11	104274	126.00
20638	1	104643	140.00
20638	2	102026	115.00
20638	3	105420	100.50
20638	4	107661	130.00
20638	5	101663	41.00
20638	6	106298	86.50
20638	7	104034	115.50
20638	8	107740	131.00
20639	1	101015	73.00
20639	2	107135	114.00
20639	3	106105	84.00
20639	4	106591	28.00
20639	5	104523	134.00
20639	6	102133	117.50
20639	7	100604	132.50
20640	1	106083	65.00
20640	2	104453	108.00
20640	3	107536	24.50
20640	4	102642	115.50
20640	5	101780	178.00
20640	6	103314	90.00
20641	1	102098	88.50
20641	2	101182	104.00
20641	3	105393	108.00
20641	4	105476	124.00
20642	1	104019	77.50
20642	2	104499	95.00
20643	1	102541	122.00
20643	2	106123	132.00
20643	3	105125	102.00
20643	4	106953	156.00
20643	5	100572	116.00
20643	6	103194	48.00
20643	7	103582	164.00
20643	8	101938	126.00
20643	9	104871	136.00
20643	10	105147	160.00
20644	1	100576	42.00
20644	2	107325	97.50
20644	3	103643	73.00
20644	4	105166	116.50
20644	5	107206	120.00
20644	6	106715	106.00
20644	7	106672	128.00
20644	8	107838	100.00
20645	1	105175	46.00
20645	2	106431	110.00
20645	3	106378	50.00
20645	4	105243	118.00
20645	5	103620	133.00
20645	6	107709	71.00
20645	7	101391	10.00
20645	8	102770	117.00
20645	9	103707	45.00
20645	10	106806	166.00
20645	11	105604	103.00
20645	12	101131	106.00
20646	1	107623	148.00
20646	2	104130	158.50
20646	3	103748	116.00
20646	4	106456	148.00
20646	5	106294	75.00
20646	6	102216	84.00
20646	7	101749	100.00
20646	8	103841	62.00
20647	1	105644	150.00
20647	2	104789	59.00
20647	3	100763	114.00
20647	4	104614	98.00
20647	5	101374	35.00
20647	6	107086	124.50
20647	7	104731	74.00
20647	8	107757	126.00
20647	9	105327	103.50
20647	10	101830	82.00
20647	11	104086	138.00
20647	12	100805	53.00
20647	13	106552	111.00
20647	14	100862	114.00
20648	1	106507	90.00
20648	2	102682	126.00
20648	3	103871	103.50
20648	4	105989	118.00
20648	5	102082	110.00
20648	6	105280	86.00
20648	7	102362	120.00
20648	8	100786	94.00
20648	9	101446	75.00
20648	10	104252	166.00
20648	11	101486	98.00
20648	12	100668	122.00
20648	13	107463	156.50
20648	14	107799	38.00
20648	15	100748	118.00
20648	16	103353	131.00
20648	17	106775	116.00
20648	18	101073	104.00
20649	1	104920	116.00
20649	2	106223	124.00
20649	3	106726	132.00
20649	4	106962	82.00
20649	5	106262	106.00
20649	6	106378	57.50
20649	7	101838	106.00
20649	8	102837	55.00
20649	9	102991	152.00
20649	10	105615	100.00
20649	11	105923	130.00
20649	12	106028	122.00
20649	13	107076	108.00
20649	14	104995	96.50
20649	15	105949	111.50
20649	16	103815	64.00
20649	17	106834	52.00
20649	18	107824	80.50
20649	19	103920	43.00
20649	20	105509	100.00
20649	21	102291	106.00
20649	22	103147	118.00
20650	1	104920	116.00
20650	2	106223	124.00
20650	3	106726	132.00
20650	4	106962	82.00
20650	5	106262	106.00
20650	6	106378	57.50
20650	7	101838	106.00
20650	8	102837	55.00
20650	9	102991	152.00
20650	10	105615	100.00
20650	11	105923	130.00
20650	12	106028	122.00
20650	13	107076	116.00
20650	14	104995	96.50
20650	15	105949	111.50
20650	16	103815	72.00
20650	17	106834	42.00
20650	18	107824	80.50
20650	19	103920	43.00
20650	20	105509	100.00
20650	21	102291	106.00
20650	22	103147	118.00
20651	1	107135	65.50
20651	2	107709	95.00
20651	3	106105	90.50
20651	4	104383	53.50
20651	5	104523	110.50
20651	6	102133	118.00
20651	7	100604	72.00
20652	1	105834	124.00
20652	2	103984	74.00
20652	3	103773	57.00
20652	4	106283	128.00
20652	5	103454	121.00
20652	6	101557	105.50
20652	7	103605	172.00
20652	8	106313	96.00
20652	9	107009	108.00
20652	10	106488	152.00
20653	1	103773	53.00
20653	2	106750	128.00
20653	3	104410	156.00
20653	4	107138	118.00
20654	1	103084	27.00
20654	2	104157	123.00
20654	3	101173	127.50
20654	4	107314	146.00
20654	5	103047	170.00
20654	6	105097	124.00
20654	7	101685	43.00
20654	8	105352	116.00
20654	9	103443	118.00
20654	10	106323	54.00
20654	11	104708	96.00
20654	12	102909	130.00
20654	13	103417	76.00
20654	14	104054	121.50
20654	15	105544	98.00
20654	16	100709	133.50
20654	17	100546	131.00
20654	18	106608	110.00
20654	19	103841	62.00
20655	1	103038	36.00
20655	2	103180	119.50
20655	3	100691	102.00
20655	4	101391	18.00
20655	5	101871	108.00
20655	6	106738	91.00
20655	7	102516	143.00
20655	8	106298	172.00
20655	9	107228	116.00
20655	10	106834	60.00
20655	11	106875	120.00
20655	12	104955	112.00
20656	1	100576	76.50
20656	2	104438	128.00
20656	3	103115	140.00
20656	4	106578	123.50
20656	5	103881	48.00
20656	6	101579	123.00
20656	7	103530	170.00
20656	8	107037	112.50
20656	9	105939	124.00
20656	10	104230	134.00
20656	11	102536	102.00
20656	12	106294	66.00
20656	13	102192	158.00
20656	14	101528	100.00
20656	15	100992	106.00
20656	16	101032	67.00
20657	1	103298	69.00
20657	2	100805	57.00
20657	3	106323	56.00
20657	4	101032	59.00
20658	1	103172	124.00
20658	2	106886	114.00
20658	3	101218	118.50
20658	4	103396	118.00
20658	5	103314	162.00
20659	1	106362	75.00
20659	2	103417	54.00
20660	1	101712	168.00
20660	2	101659	66.00
20660	3	102203	96.00
20660	4	101015	104.00
20660	5	101603	107.00
20660	6	104336	148.50
20660	7	102837	53.00
20660	8	106192	128.00
20660	9	103707	61.00
20660	10	107170	146.50
20660	11	101285	99.00
20660	12	103940	140.00
20660	13	106538	100.00
20660	14	104882	90.00
20660	15	101423	120.50
20660	16	101100	112.50
20661	1	104975	110.00
20661	2	106362	77.00
20661	3	104567	83.50
20661	4	106683	94.00
20661	5	101387	40.00
20662	1	105175	38.00
20662	2	103038	56.00
20662	3	100444	132.00
20662	4	107661	64.00
20662	5	104901	128.00
20662	6	103382	122.50
20662	7	102950	25.00
20662	8	103555	96.50
20662	9	107363	116.00
20662	10	101432	110.00
20662	11	104383	60.00
20662	12	103920	57.00
20662	13	104274	128.50
20663	1	107680	104.00
20663	2	102160	111.50
20663	3	107041	121.50
20663	4	101346	165.00
20663	5	103194	70.00
20663	6	103122	114.00
20663	7	107107	112.50
20663	8	104683	84.00
20664	1	104453	120.00
20664	2	102642	54.00
20664	3	101387	78.00
20664	4	102216	38.00
20664	5	101780	174.00
20665	1	103084	107.00
20665	2	102054	136.00
20665	3	104789	27.00
20665	4	107536	82.00
20665	5	104714	136.50
20665	6	102402	104.00
20665	7	104731	82.00
20665	8	104485	178.00
20665	9	101618	155.50
20665	10	104320	134.00
20665	11	105372	126.00
20665	12	104584	55.50
20665	13	103810	92.00
20665	14	106289	138.00
20665	15	106919	158.00
20665	16	104683	34.00
20665	17	102577	123.00
20665	18	102001	114.00
20665	19	101971	111.00
20666	1	101259	122.00
20666	2	106145	136.00
20666	3	102749	138.00
20666	4	103478	116.00
20666	5	102711	104.00
20666	6	101446	43.00
20666	7	101314	102.00
20666	8	102382	108.00
20666	9	106046	148.50
20666	10	105707	96.00
20666	11	100698	100.00
20666	12	106629	126.00
20667	1	100549	126.00
20667	2	104070	122.00
20667	3	107761	128.00
20667	4	105776	149.00
20667	5	101510	158.00
20667	6	104091	126.00
20667	7	106587	82.00
20667	8	100897	102.00
20667	9	105029	138.00
20667	10	105265	182.00
20667	11	102950	63.00
20667	12	107499	104.00
20667	13	103503	126.00
20667	14	101886	58.50
20667	15	106659	92.00
20667	16	105438	106.00
20667	17	100478	166.00
20667	18	100514	90.00
20667	19	103272	94.00
20667	20	103973	112.50
20667	21	105286	88.00
20667	22	103404	110.00
20667	23	100475	159.00
20667	24	100953	66.00
20667	25	102964	116.00
20668	1	102098	126.00
20668	2	101182	114.50
20668	3	107267	118.00
20668	4	101784	132.00
20668	5	105393	106.00
20668	6	105476	106.00
20669	1	103084	107.00
20669	2	102054	136.00
20669	3	104789	27.00
20669	4	107536	90.00
20669	5	104714	136.50
20669	6	102402	96.00
20669	7	104731	82.00
20669	8	104485	178.00
20669	9	101618	155.50
20669	10	104320	134.00
20669	11	105372	126.00
20669	12	104584	45.50
20669	13	103810	92.00
20669	14	106289	138.00
20669	15	106919	158.00
20669	16	104683	34.00
20669	17	102577	131.00
20669	18	102001	114.00
20669	19	101971	111.00
20670	1	104643	154.00
20670	2	102026	126.00
20670	3	102441	72.00
20670	4	105420	104.00
20670	5	107661	48.00
20670	6	101663	82.00
20670	7	104034	153.00
20670	8	107740	132.00
20671	1	104019	91.00
20671	2	104499	114.50
20671	3	101897	44.00
20672	1	103139	85.50
20672	2	107391	174.00
20672	3	100934	138.00
20672	4	103235	126.00
20672	5	102312	118.00
20672	6	107799	20.50
20673	1	106083	124.00
20673	2	107174	96.00
20673	3	101151	122.00
20673	4	100643	141.00
20673	5	106667	86.00
20673	6	103470	118.00
20673	7	105859	160.00
20673	8	104558	114.00
20673	9	104670	106.00
20673	10	101897	96.00
20673	11	102642	28.00
20673	12	106166	160.00
20673	13	105660	102.00
20673	14	107554	128.00
20673	15	107295	90.00
20673	16	102500	122.00
20673	17	106244	158.00
20673	18	100466	109.50
20673	19	106411	120.00
20674	1	102876	92.00
20674	2	105566	185.00
20674	3	106428	106.00
20674	4	107419	142.50
20674	5	101374	89.00
20674	6	103298	71.00
20674	7	105064	118.00
20674	8	101670	170.00
20674	9	102325	126.00
20674	10	105304	100.00
20674	11	104195	90.50
20674	12	102234	164.00
20674	13	100844	116.50
20674	14	102261	134.00
20674	15	107444	159.50
20674	16	105533	108.00
20674	17	105814	140.00
20674	18	103218	116.00
20675	1	104474	106.00
20675	2	101796	100.00
20675	3	102434	120.00
20675	4	101653	114.00
20675	5	102803	174.00
20675	6	104829	168.00
20675	7	104757	106.00
20675	8	106516	100.00
20675	9	101490	124.00
20676	1	104453	133.50
20676	2	102642	120.00
20676	3	101387	146.50
20676	4	101780	186.50
20676	5	106775	24.00
20677	1	103172	57.00
20677	2	106886	134.50
20677	3	101218	134.50
20677	4	103396	132.00
20677	5	103314	188.50
20678	1	106362	170.00
20678	2	103139	49.00
20678	3	105352	66.50
20679	1	100549	114.00
20679	2	104070	152.00
20679	3	107761	52.50
20679	4	105776	114.00
20679	5	101510	168.00
20679	6	104091	122.00
20679	7	106587	50.50
20679	8	100897	107.00
20679	9	105029	121.50
20679	10	105265	166.00
20679	11	102950	98.00
20679	12	107499	158.00
20679	13	103503	152.00
20679	14	101886	156.00
20679	15	106659	146.00
20679	16	105438	133.50
20679	17	100478	181.00
20679	18	100514	146.00
20679	19	103272	70.00
20679	20	105458	146.00
20679	21	103973	132.00
20679	22	105286	148.00
20679	23	103404	140.00
20679	24	100475	174.00
20679	25	100953	112.50
20679	26	102964	132.00
20680	1	105834	141.50
20680	2	103773	128.00
20680	3	106283	132.50
20680	4	103454	154.00
20680	5	104984	118.50
20680	6	101557	121.50
20680	7	103605	162.00
20680	8	106313	101.00
20680	9	107009	127.50
20680	10	106488	182.50
20680	11	105088	110.00
20681	1	104975	132.00
20681	2	103881	26.50
20681	3	104567	120.00
20681	4	106683	137.00
20682	1	106083	120.00
20682	2	102682	82.00
20682	3	107174	129.50
20682	4	102953	121.00
20682	5	101151	65.00
20682	6	100643	132.00
20682	7	106667	129.00
20682	8	103470	114.00
20682	9	105859	165.00
20682	10	107869	21.00
20682	11	104558	144.00
20682	12	104670	126.00
20682	13	101897	144.00
20682	14	106166	188.00
20682	15	105660	118.00
20682	16	102909	75.50
20682	17	102192	109.50
20682	18	107554	136.00
20682	19	107295	86.00
20682	20	102500	126.00
20682	21	106244	168.00
20682	22	100466	131.00
20682	23	106411	142.00
20683	1	103084	103.00
20683	2	102054	102.00
20683	3	104714	124.00
20683	4	102402	122.00
20683	5	104731	154.00
20683	6	104485	178.00
20683	7	101618	180.00
20683	8	104320	125.00
20683	9	105372	114.00
20683	10	104584	118.00
20683	11	103810	99.00
20683	12	106289	142.00
20683	13	106919	88.00
20683	14	102577	129.00
20683	15	102001	84.00
20683	16	101971	144.00
20684	1	107680	118.00
20684	2	102160	130.00
20684	3	107041	122.00
20684	4	101346	176.00
20684	5	103122	130.00
20684	6	107107	133.00
20684	7	104683	56.00
20685	1	104474	120.50
20685	2	101151	77.00
20685	3	101796	146.00
20685	4	103017	114.00
20685	5	102434	122.00
20685	6	101653	114.00
20685	7	102803	172.00
20685	8	104829	183.50
20685	9	104757	140.00
20685	10	106516	108.00
20685	11	101490	93.00
20686	1	103298	176.00
20686	2	107838	43.00
20686	3	102800	32.00
20687	1	105644	170.50
20687	2	104789	90.00
20687	3	100763	138.00
20687	4	105886	130.00
20687	5	104614	140.50
20687	6	107086	164.00
20687	7	107757	94.00
20687	8	105327	92.00
20687	9	104086	128.00
20687	10	100805	64.00
20687	11	106552	138.00
20687	12	104683	59.00
20687	13	100862	110.00
20688	1	105175	84.50
20688	2	107153	40.50
20688	3	104901	135.00
20688	4	103382	65.00
20688	5	103555	58.00
20688	6	107363	134.00
20688	7	101432	94.00
20688	8	104383	99.00
20688	9	104274	117.50
20689	1	105209	36.00
20689	2	106223	98.00
20689	3	105685	88.00
20689	4	106726	133.00
20689	5	106962	66.00
20689	6	106262	130.00
20689	7	101838	100.00
20689	8	102991	177.50
20689	9	106028	107.50
20689	10	107076	106.00
20689	11	107856	64.00
20689	12	104995	112.50
20689	13	105949	116.00
20689	14	103815	140.00
20689	15	107824	69.00
20689	16	103920	88.00
20689	17	105509	135.50
20689	18	102291	78.00
20689	19	103147	126.00
20690	1	102612	138.00
20690	2	104438	159.50
20690	3	103115	146.00
20690	4	106578	116.00
20690	5	103881	52.00
20690	6	101579	69.00
20690	7	103530	173.50
20690	8	106990	29.00
20690	9	107037	152.00
20690	10	105939	102.00
20690	11	106919	82.00
20690	12	104230	90.00
20690	13	102536	124.00
20690	14	102192	69.00
20690	15	101528	110.00
20690	16	101032	152.00
20691	1	102541	122.00
20691	2	106123	130.00
20691	3	105125	150.50
20691	4	106953	198.00
20691	5	100572	127.00
20691	6	103194	126.00
20691	7	103582	168.00
20691	8	101938	146.50
20691	9	103353	70.00
20691	10	104871	121.50
20691	11	105147	95.00
20692	1	104157	132.50
20692	2	101173	134.00
20692	3	107314	128.00
20692	4	103047	186.00
20692	5	105097	108.00
20692	6	101685	46.50
20692	7	105166	26.50
20692	8	105352	49.00
20692	9	107869	83.00
20692	10	103443	131.00
20692	11	106323	116.00
20692	12	104708	122.00
20692	13	102909	42.00
20692	14	103417	126.00
20692	15	104054	140.00
20692	16	105544	144.00
20692	17	100709	101.50
20692	18	100546	135.50
20692	19	101490	29.00
20692	20	106608	104.00
20692	21	103841	134.00
20693	1	101259	93.50
20693	2	106145	178.00
20693	3	102749	152.00
20693	4	103478	134.00
20693	5	102711	137.00
20693	6	101314	143.50
20693	7	102382	132.00
20693	8	106046	183.00
20693	9	105707	122.00
20693	10	100698	112.00
20693	11	102216	45.00
20693	12	106629	95.50
20694	1	106507	138.00
20694	2	102682	68.00
20694	3	103871	128.00
20694	4	105989	122.00
20694	5	102082	123.50
20694	6	105280	160.00
20694	7	102362	124.00
20694	8	100786	168.00
20694	9	101446	142.00
20694	10	104252	166.00
20694	11	101486	126.00
20694	12	106990	79.00
20694	13	100668	143.00
20694	14	107463	182.00
20694	15	107799	148.00
20694	16	100748	126.00
20694	17	103353	70.00
20694	18	106775	90.00
20694	19	101073	134.00
20695	1	104643	172.00
20695	2	102026	110.00
20695	3	102441	124.00
20695	4	105420	108.00
20695	5	107661	137.00
20695	6	105604	43.00
20695	7	101663	45.00
20695	8	104034	70.00
20695	9	107740	134.00
20696	1	100576	116.00
20696	2	107325	134.00
20696	3	102953	45.50
20696	4	103643	100.00
20696	5	105166	84.00
20696	6	107206	124.50
20696	7	106715	144.00
20696	8	101883	56.00
20696	9	106672	104.00
20696	10	107838	77.00
20697	1	106750	112.50
20697	2	104410	183.50
20697	3	107138	108.00
20698	1	102876	148.50
20698	2	105566	188.00
20698	3	106428	120.00
20698	4	107419	118.00
20698	5	101374	132.00
20698	6	105064	128.50
20698	7	101670	161.50
20698	8	102325	128.00
20698	9	105304	88.00
20698	10	104195	114.00
20698	11	102234	163.00
20698	12	100844	116.00
20698	13	102261	122.50
20698	14	107444	192.00
20698	15	105533	132.00
20698	16	105814	70.50
20698	17	103218	142.00
20699	1	105685	26.00
20699	2	107135	74.00
20699	3	101838	46.00
20699	4	103382	87.00
20699	5	106105	144.00
20699	6	104523	134.00
20699	7	102133	138.00
20699	8	107824	47.00
20699	9	100604	180.00
20700	1	105209	26.00
20700	2	103180	166.00
20700	3	100691	121.00
20700	4	101871	130.00
20700	5	106738	56.00
20700	6	102516	122.00
20700	7	106298	191.50
20700	8	107228	113.50
20700	9	106834	118.00
20700	10	106875	142.00
20700	11	104955	148.00
20701	1	101579	68.50
20701	2	104499	114.00
20701	3	105147	97.00
20702	1	106431	132.00
20702	2	106962	82.00
20702	3	106378	126.00
20702	4	105243	120.00
20702	5	103620	156.00
20702	6	107709	168.00
20702	7	102770	132.00
20702	8	103707	128.50
20702	9	106806	184.00
20702	10	104383	37.00
20702	11	105604	49.00
20702	12	101663	73.50
20702	13	101131	150.00
20703	1	102098	138.00
20703	2	101182	144.50
20703	3	107267	94.00
20703	4	105393	122.00
20703	5	105188	96.00
20703	6	105476	166.50
20704	1	101712	178.00
20704	2	101659	153.50
20704	3	102203	92.00
20704	4	101015	152.00
20704	5	101603	124.00
20704	6	104336	148.50
20704	7	102837	138.00
20704	8	103555	106.00
20704	9	106192	123.00
20704	10	107170	148.00
20704	11	101285	148.00
20704	12	103940	144.00
20704	13	106538	106.00
20704	14	102706	30.00
20704	15	104882	110.00
20704	16	101423	130.00
20704	17	101100	137.50
20705	1	103139	57.00
20705	2	107391	180.00
20705	3	100934	112.00
20705	4	103235	98.00
20705	5	102312	138.00
20705	6	104832	150.00
20706	1	107623	176.00
20706	2	104130	179.00
20706	3	103748	133.50
20706	4	106456	166.00
20706	5	103172	75.00
20706	6	106294	115.00
20706	7	102216	107.00
20706	8	101749	110.00
20707	1	104975	78.00
20707	2	107881	194.00
20707	3	106683	99.00
20708	1	104019	112.50
20708	2	106083	104.00
20708	3	107325	63.00
20708	4	105064	28.00
20708	5	100805	76.00
20709	1	105209	90.50
20709	2	104920	50.00
20709	3	106223	76.00
20709	4	106726	128.00
20709	5	106962	156.00
20709	6	106262	137.50
20709	7	101838	144.00
20709	8	107918	128.00
20709	9	102991	188.00
20709	10	105615	127.50
20709	11	105923	83.00
20709	12	107856	100.00
20709	13	104995	148.00
20709	14	105949	141.00
20709	15	103815	110.00
20709	16	102706	60.00
20709	17	103272	30.00
20709	18	107824	114.00
20709	19	103920	125.50
20709	20	105509	134.00
20709	21	102291	150.00
20709	22	103147	55.00
20710	1	107135	122.00
20710	2	105243	104.00
20710	3	106105	188.00
20710	4	106591	90.00
20710	5	104523	146.50
20710	6	102133	142.00
20710	7	100604	142.50
20710	8	103147	75.00
20711	1	107680	124.00
20711	2	102160	132.00
20711	3	104614	92.00
20711	4	107041	137.00
20711	5	101346	189.00
20711	6	103122	156.00
20711	7	107107	150.00
20711	8	104683	135.00
20712	1	104975	60.00
20712	2	102541	74.00
20712	3	106123	134.00
20712	4	105125	160.00
20712	5	104485	92.00
20712	6	106953	201.50
20712	7	100572	128.00
20712	8	103194	126.00
20712	9	103582	181.50
20712	10	101938	149.00
20712	11	106683	25.00
20712	12	104871	120.00
20712	13	105147	178.00
20713	1	105834	154.00
20713	2	103773	144.00
20713	3	106283	130.00
20713	4	103454	127.00
20713	5	101557	142.00
20713	6	103605	198.00
20713	7	106313	136.00
20713	8	107009	155.50
20713	9	106488	177.00
20713	10	105088	154.00
20714	1	107623	170.00
20714	2	107536	64.00
20714	3	104130	138.00
20714	4	104289	32.00
20714	5	103748	156.00
20714	6	106456	168.00
20714	7	107799	82.00
20714	8	106294	132.00
20714	9	102216	160.00
20714	10	101749	128.00
20715	1	102612	82.00
20715	2	104438	149.00
20715	3	103115	136.00
20715	4	106578	148.00
20715	5	103881	114.50
20715	6	101579	146.00
20715	7	103530	173.50
20715	8	103235	71.00
20715	9	107037	138.00
20715	10	105939	144.00
20715	11	104708	35.00
20715	12	104230	108.00
20715	13	102536	128.00
20715	14	102192	109.00
20715	15	101528	156.00
20715	16	100992	83.00
20715	17	101032	142.00
20716	1	106507	106.00
20716	2	102682	144.00
20716	3	105989	130.00
20716	4	102082	164.00
20716	5	105280	158.00
20716	6	102362	154.00
20716	7	104130	38.00
20716	8	100786	176.00
20716	9	101446	153.50
20716	10	104252	184.50
20716	11	101486	129.00
20716	12	100668	112.00
20716	13	107463	182.00
20716	14	107799	56.00
20716	15	100748	53.00
20716	16	102192	75.00
20716	17	103353	137.00
20716	18	106775	119.50
20716	19	101073	134.00
20717	1	104453	71.50
20717	2	103298	116.50
20717	3	103670	96.00
20718	1	106507	32.00
20718	2	105644	182.00
20718	3	104789	139.00
20718	4	100763	151.00
20718	5	104614	50.00
20718	6	107086	163.50
20718	7	107757	98.00
20718	8	105327	132.00
20718	9	104086	142.00
20718	10	100805	50.00
20718	11	106552	144.00
20718	12	107938	109.50
20719	1	102541	48.00
20719	2	104453	53.00
20719	3	102642	190.00
20719	4	100748	83.00
20719	5	101387	128.00
20719	6	101780	154.00
20720	1	104157	77.00
20720	2	101173	149.50
20720	3	107314	112.00
20720	4	103047	188.00
20720	5	105097	164.00
20720	6	101685	98.00
20720	7	105352	138.00
20720	8	107869	116.00
20720	9	103443	154.00
20720	10	106323	165.00
20720	11	104708	104.00
20720	12	102909	112.00
20720	13	103417	132.00
20720	14	104054	77.00
20720	15	105544	154.00
20720	16	100709	166.00
20720	17	100546	86.00
20720	18	106608	126.00
20720	19	103841	134.00
20721	1	100549	124.00
20721	2	104070	146.00
20721	3	105776	128.00
20721	4	102026	40.00
20721	5	101510	184.00
20721	6	104091	156.00
20721	7	106587	50.00
20721	8	100897	127.00
20721	9	105029	134.00
20721	10	105265	186.00
20721	11	102950	178.00
20721	12	107499	132.00
20721	13	103503	122.00
20721	14	101548	172.00
20721	15	101886	110.50
20721	16	106659	153.00
20721	17	105438	152.00
20721	18	100478	192.00
20721	19	103272	84.00
20721	20	105458	124.00
20721	21	103973	146.00
20721	22	105286	105.50
20721	23	103404	143.00
20721	24	101100	56.00
20721	25	100475	204.00
20721	26	100953	146.50
20721	27	102964	160.00
20722	1	103038	134.00
20722	2	103180	127.00
20722	3	100691	128.00
20722	4	101871	132.00
20722	5	106738	188.00
20722	6	102516	147.50
20722	7	103780	73.50
20722	8	106298	179.00
20722	9	107228	150.50
20722	10	106834	80.00
20722	11	106875	126.00
20722	12	104955	130.00
20723	1	106083	60.00
20723	2	107174	181.00
20723	3	102953	180.00
20723	4	101151	127.00
20723	5	100643	132.00
20723	6	106667	140.00
20723	7	103470	138.00
20723	8	105859	166.00
20723	9	104558	133.50
20723	10	104670	148.00
20723	11	101897	136.00
20723	12	106166	156.00
20723	13	105660	144.00
20723	14	107554	136.00
20723	15	107295	144.00
20723	16	102500	114.00
20723	17	106244	194.00
20723	18	100466	154.50
20723	19	106411	119.50
20724	1	103084	110.00
20724	2	102054	132.00
20724	3	107536	48.00
20724	4	104714	148.00
20724	5	102402	120.00
20724	6	104731	188.00
20724	7	104485	84.00
20724	8	101618	183.00
20724	9	104320	134.00
20724	10	105372	145.00
20724	11	103810	131.00
20724	12	106289	152.50
20724	13	106919	146.00
20724	14	102577	152.50
20724	15	102001	150.00
20724	16	101971	124.00
20725	1	102876	140.00
20725	2	105566	186.00
20725	3	106428	137.00
20725	4	107419	102.00
20725	5	101374	55.00
20725	6	105064	97.00
20725	7	101670	186.00
20725	8	102325	149.50
20725	9	105304	136.50
20725	10	104195	80.00
20725	11	102234	192.00
20725	12	100844	67.00
20725	13	102261	163.00
20725	14	107444	194.00
20725	15	105533	156.00
20725	16	105814	112.00
20725	17	103218	165.50
20726	1	103139	156.00
20726	2	107391	192.00
20726	3	101374	98.50
20726	4	100934	134.00
20726	5	103235	63.00
20726	6	102312	182.00
20726	7	104832	136.00
20726	8	100992	47.00
20727	1	106362	195.50
20727	2	104054	51.50
20728	1	104474	167.50
20728	2	101796	126.00
20728	3	103017	124.50
20728	4	102434	150.00
20728	5	101653	149.50
20728	6	102803	180.00
20728	7	104829	182.50
20728	8	104757	151.50
20728	9	101490	154.00
20729	1	103172	172.00
20729	2	106886	120.00
20729	3	101218	94.00
20729	4	103396	132.00
20729	5	103314	193.50
20730	1	100576	132.00
20730	2	107325	73.00
20730	3	103643	192.00
20730	4	105166	146.00
20730	5	107206	120.00
20730	6	106715	144.00
20730	7	106672	118.00
20730	8	107838	154.00
20731	1	101259	128.00
20731	2	106145	135.50
20731	3	102749	155.00
20731	4	103478	156.00
20731	5	102711	139.50
20731	6	101314	160.00
20731	7	102382	138.00
20731	8	106046	189.00
20731	9	103810	33.00
20731	10	100844	67.00
20731	11	105707	149.50
20731	12	100698	148.50
20731	13	106629	144.00
20732	1	102098	148.00
20732	2	101182	113.00
20732	3	101784	70.00
20732	4	105393	138.00
20733	1	106378	146.00
20733	2	105243	58.00
20733	3	103620	168.00
20733	4	107709	164.00
20733	5	102770	138.00
20733	6	103707	136.00
20733	7	106806	186.00
20733	8	105604	163.00
20733	9	101131	160.50
20734	1	107153	72.50
20734	2	104920	56.00
20734	3	104901	143.50
20734	4	103382	122.00
20734	5	103555	144.00
20734	6	107363	170.50
20734	7	101432	154.00
20734	8	104383	144.00
20734	9	106834	48.00
20734	10	104274	116.00
20735	1	106750	125.00
20735	2	104410	186.00
20735	3	107138	156.00
20736	1	104643	182.50
20736	2	102026	92.00
20736	3	107893	35.00
20736	4	102441	144.00
20736	5	105420	136.00
20736	6	107661	150.00
20736	7	105923	35.00
20736	8	101663	115.00
20736	9	104034	144.00
20736	10	107740	149.00
20737	1	101712	184.00
20737	2	101659	140.00
20737	3	102203	136.00
20737	4	107893	32.00
20737	5	101015	90.00
20737	6	101603	117.00
20737	7	104336	144.50
20737	8	102837	158.50
20737	9	106192	188.50
20737	10	107170	144.00
20737	11	101285	154.00
20737	12	106538	134.00
20737	13	102706	58.00
20737	14	104882	142.00
20737	15	101423	152.50
20737	16	101100	74.00
20738	1	102876	144.00
20738	2	105566	174.00
20738	3	106428	136.00
20738	4	107419	93.00
20738	5	101374	146.00
20738	6	105064	132.00
20738	7	101670	182.00
20738	8	102325	142.00
20738	9	105304	87.00
20738	10	102234	168.00
20738	11	100844	142.00
20738	12	102261	125.00
20738	13	101218	63.00
20738	14	107444	182.00
20738	15	105533	152.00
20738	16	105814	96.00
20738	17	103218	115.50
20739	1	100549	142.00
20739	2	104070	140.00
20739	3	105776	152.00
20739	4	101510	156.00
20739	5	104091	169.00
20739	6	106587	80.00
20739	7	100897	134.00
20739	8	105029	128.00
20739	9	105265	202.00
20739	10	102950	115.00
20739	11	107499	166.00
20739	12	103503	140.00
20739	13	101548	123.50
20739	14	101886	158.50
20739	15	106659	108.00
20739	16	105438	156.00
20739	17	100478	69.00
20739	18	100514	103.00
20739	19	104034	45.50
20739	20	105458	132.00
20739	21	103973	124.00
20739	22	105286	179.00
20739	23	103404	160.50
20739	24	100475	197.00
20739	25	100953	196.00
20739	26	102964	120.00
20740	1	105644	48.00
20740	2	103139	146.00
20740	3	107391	197.00
20740	4	100934	132.00
20740	5	103235	128.00
20740	6	102312	130.00
20740	7	104832	136.00
20741	1	104453	50.00
20741	2	103298	108.00
20741	3	104289	13.00
20741	4	103670	86.00
20741	5	102800	58.00
20742	1	106083	148.00
20742	2	107174	126.00
20742	3	102953	100.00
20742	4	101151	101.50
20742	5	100643	146.00
20742	6	106667	102.00
20742	7	103470	174.00
20742	8	105859	166.50
20742	9	104558	174.50
20742	10	104670	60.00
20742	11	101897	138.00
20742	12	106166	188.00
20742	13	105660	144.00
20742	14	107554	122.00
20742	15	107295	156.00
20742	16	102500	141.00
20742	17	106244	186.00
20742	18	100466	162.00
20742	19	106411	169.50
20743	1	106362	180.00
20743	2	104670	76.50
20743	3	101883	56.00
20744	1	101712	216.00
20744	2	105747	132.50
20744	3	101659	84.00
20744	4	108007	74.00
20744	5	102203	188.00
20744	6	107893	62.50
20744	7	101015	76.50
20744	8	101603	160.00
20744	9	104336	118.00
20744	10	102837	150.00
20744	11	107170	146.00
20744	12	103815	80.00
20744	13	101285	98.00
20744	14	103940	157.00
20744	15	102706	90.00
20744	16	104882	188.00
20744	17	101423	138.00
20744	18	101100	160.00
20744	19	100604	61.00
20745	1	100691	79.00
20745	2	106105	154.00
20745	3	106591	90.00
20745	4	104523	136.00
20745	5	102133	112.00
20745	6	100604	57.00
20746	1	104019	194.00
20746	2	104499	148.00
20747	1	103038	170.00
20747	2	103180	146.00
20747	3	100691	99.00
20747	4	101871	78.00
20747	5	101432	90.00
20747	6	106738	148.00
20747	7	102516	152.00
20747	8	106298	200.00
20747	9	102133	33.00
20747	10	107228	166.50
20747	11	106834	160.00
20747	12	106875	149.00
20747	13	104955	122.50
20748	1	101259	42.00
20748	2	100576	146.00
20748	3	105280	86.50
20748	4	105166	174.50
20748	5	107206	163.50
20748	6	106715	142.50
20748	7	101883	44.00
20748	8	106672	144.00
20748	9	107838	58.00
20749	1	104749	60.00
20749	2	104643	174.50
20749	3	102026	185.50
20749	4	106262	91.00
20749	5	102441	100.00
20749	6	105420	132.00
20749	7	107661	152.00
20749	8	104034	55.00
20749	9	107740	136.00
20750	1	105644	130.00
20750	2	104789	181.00
20750	3	100763	158.00
20750	4	104614	130.00
20750	5	107086	190.00
20750	6	107757	133.50
20750	7	105327	159.00
20750	8	101830	72.00
20750	9	104086	155.00
20750	10	104346	132.00
20750	11	100805	143.50
20750	12	106552	170.00
20750	13	107977	126.00
20750	14	100862	122.00
20750	15	107938	122.50
20751	1	105834	142.00
20751	2	103984	92.00
20751	3	103773	56.00
20751	4	107972	14.50
20751	5	106283	119.00
20751	6	103454	138.00
20751	7	104984	80.00
20751	8	101557	83.00
20751	9	103605	185.50
20751	10	106313	142.50
20751	11	107009	136.00
20751	12	106488	176.00
20751	13	105088	154.00
20752	1	102612	98.00
20752	2	104438	172.00
20752	3	103115	138.00
20752	4	106578	144.00
20752	5	103881	96.00
20752	6	101579	166.00
20752	7	103530	172.00
20752	8	107037	168.00
20752	9	105939	117.00
20752	10	104230	116.00
20752	11	102536	136.50
20752	12	102192	178.00
20752	13	101528	126.00
20752	14	100992	108.00
20752	15	101032	146.00
20753	1	107623	174.00
20753	2	104130	208.00
20753	3	105304	33.00
20753	4	104289	27.00
20753	5	103748	134.50
20753	6	106456	180.00
20753	7	106294	126.00
20753	8	102216	156.00
20753	9	105544	57.00
20753	10	101749	138.00
20754	1	104453	94.00
20754	2	101446	83.00
20754	3	102642	106.00
20754	4	101387	136.00
20754	5	104054	92.00
20754	6	101780	170.00
20755	1	105209	61.00
20755	2	106223	76.00
20755	3	105685	102.00
20755	4	106726	132.00
20755	5	106962	76.00
20755	6	106262	63.00
20755	7	101838	156.00
20755	8	107918	81.00
20755	9	102991	194.00
20755	10	105615	104.00
20755	11	106028	150.00
20755	12	107076	100.50
20755	13	107856	172.00
20755	14	104383	54.00
20755	15	104995	130.00
20755	16	105949	142.00
20755	17	100514	33.00
20755	18	103815	52.00
20755	19	103920	37.00
20755	20	105509	120.00
20755	21	102291	130.00
20755	22	103147	156.00
20756	1	103773	85.00
20756	2	102098	133.00
20756	3	101182	143.00
20756	4	101784	54.00
20756	5	105393	128.50
20756	6	105188	26.00
20756	7	105476	100.00
20757	1	105175	84.00
20757	2	104901	141.50
20757	3	103382	120.00
20757	4	103555	140.00
20757	5	107363	135.50
20757	6	101432	50.00
20757	7	106806	95.00
20757	8	104383	80.00
20757	9	107589	102.00
20757	10	103920	65.00
20757	11	104274	126.00
20758	1	104474	140.00
20758	2	101796	162.00
20758	3	103017	82.00
20758	4	102434	147.50
20758	5	101653	146.00
20758	6	102803	162.00
20758	7	104829	180.00
20758	8	104757	130.00
20758	9	101490	152.00
20759	1	104975	57.00
20759	2	103084	121.50
20759	3	102054	167.50
20759	4	107536	150.00
20759	5	104714	143.50
20759	6	102402	134.00
20759	7	104731	65.00
20759	8	104485	176.00
20759	9	101618	186.50
20759	10	104320	142.00
20759	11	105372	150.00
20759	12	103810	148.00
20759	13	106289	146.00
20759	14	106919	181.00
20759	15	102577	126.00
20759	16	101971	156.00
20760	1	104975	76.00
20760	2	107881	122.00
20760	3	100572	74.50
20760	4	104567	100.00
20760	5	106683	163.00
20761	1	104157	100.00
20761	2	101173	126.00
20761	3	107314	152.00
20761	4	103047	190.00
20761	5	105097	142.00
20761	6	101685	76.00
20761	7	105352	146.00
20761	8	107869	142.50
20761	9	103443	152.00
20761	10	106323	160.00
20761	11	104708	130.50
20761	12	102909	128.00
20761	13	103417	140.50
20761	14	104054	66.00
20761	15	105544	77.00
20761	16	100709	120.00
20761	17	100546	96.00
20761	18	106608	152.50
20761	19	103841	156.00
20762	1	106431	136.50
20762	2	106378	148.00
20762	3	105243	127.50
20762	4	103620	146.00
20762	5	107709	180.00
20762	6	102770	126.00
20762	7	103707	119.00
20762	8	106806	89.00
20762	9	105604	140.00
20762	10	100478	99.00
20762	11	101131	133.00
20763	1	106507	140.00
20763	2	102682	169.00
20763	3	105989	132.00
20763	4	102082	134.00
20763	5	103017	30.00
20763	6	105280	56.00
20763	7	102362	138.00
20763	8	104731	111.00
20763	9	100786	86.00
20763	10	101446	75.00
20763	11	104252	192.00
20763	12	101486	154.00
20763	13	100668	112.00
20763	14	107463	171.50
20763	15	107799	176.00
20763	16	100748	134.00
20763	17	103353	120.00
20763	18	106775	136.00
20763	19	101073	146.00
20764	1	107680	144.00
20764	2	102160	154.00
20764	3	107041	146.00
20764	4	101346	196.00
20764	5	103122	156.50
20764	6	107107	158.00
20764	7	104683	152.00
20764	8	107838	96.00
20765	1	102541	162.00
20765	2	106123	166.00
20765	3	102749	35.00
20765	4	105125	150.00
20765	5	106953	170.00
20765	6	100572	91.00
20765	7	103194	133.50
20765	8	103582	193.00
20765	9	101938	120.00
20765	10	104871	132.00
20765	11	105147	176.50
20766	1	101259	86.00
20766	2	106145	103.00
20766	3	102749	79.00
20766	4	103478	138.00
20766	5	102711	144.00
20766	6	101314	140.00
20766	7	102382	178.00
20766	8	106046	170.00
20766	9	108044	164.50
20766	10	105707	160.00
20766	11	100698	136.50
20766	12	106629	133.00
20767	1	103172	138.00
20767	2	106886	128.00
20767	3	101218	91.00
20767	4	103396	140.00
20767	5	103314	172.00
20768	1	106750	177.50
20768	2	107972	56.00
20768	3	104410	186.00
20768	4	107138	152.00
20768	5	101557	54.50
20769	1	102098	66.00
20769	2	101182	140.00
20769	3	105393	138.00
20769	4	105476	126.00
20770	1	105175	154.00
20770	2	107153	42.00
20770	3	100444	116.00
20770	4	104901	144.00
20770	5	103382	176.00
20770	6	103555	172.00
20770	7	107363	146.00
20770	8	101432	134.00
20770	9	107076	38.00
20770	10	104383	160.00
20770	11	107589	44.00
20770	12	104274	166.00
20771	1	106362	184.00
20771	2	104670	31.00
20771	3	101032	44.00
20772	1	106431	170.00
20772	2	106378	139.00
20772	3	105243	149.50
20772	4	103620	142.00
20772	5	107709	182.00
20772	6	102770	86.00
20772	7	102516	45.50
20772	8	103707	154.50
20772	9	106806	168.50
20772	10	105604	71.00
20772	11	105949	56.00
20772	12	101131	172.00
20773	1	105834	160.00
20773	2	103984	84.00
20773	3	103773	149.50
20773	4	102098	90.00
20773	5	107972	46.00
20773	6	106283	164.00
20773	7	103454	60.00
20773	8	101557	138.50
20773	9	103605	176.00
20773	10	106313	57.00
20773	11	107009	162.00
20773	12	106488	174.00
20774	1	106083	124.00
20774	2	107174	150.00
20774	3	108093	188.50
20774	4	102953	154.50
20774	5	101151	130.00
20774	6	105045	74.00
20774	7	106667	148.00
20774	8	103470	47.00
20774	9	105859	178.00
20774	10	104558	162.00
20774	11	104670	121.00
20774	12	101897	136.50
20774	13	106166	174.00
20774	14	105660	162.00
20774	15	107554	174.00
20774	16	107295	66.00
20774	17	102500	148.00
20774	18	106244	197.00
20774	19	100466	156.00
20774	20	106411	140.00
20775	1	101259	145.00
20775	2	106145	124.00
20775	3	103478	144.00
20775	4	102711	152.50
20775	5	101314	148.00
20775	6	102382	140.00
20775	7	106046	180.00
20775	8	108044	201.50
20775	9	105707	112.00
20775	10	101218	83.00
20775	11	100698	144.00
20775	12	106629	114.00
20776	1	100549	137.00
20776	2	104070	182.00
20776	3	107761	68.00
20776	4	105776	167.00
20776	5	101510	182.00
20776	6	104091	134.00
20776	7	103180	54.50
20776	8	100897	154.00
20776	9	101603	38.00
20776	10	105029	142.50
20776	11	105265	172.00
20776	12	102950	137.00
20776	13	107499	53.00
20776	14	106192	62.00
20776	15	103503	138.00
20776	16	101548	156.00
20776	17	101886	92.50
20776	18	106659	148.00
20776	19	105438	144.00
20776	20	100478	182.00
20776	21	100514	84.00
20776	22	103815	77.00
20776	23	103272	48.00
20776	24	105458	89.00
20776	25	103973	158.00
20776	26	105286	138.00
20776	27	103404	146.00
20776	28	100475	188.00
20776	29	102964	158.50
20776	30	103147	45.00
20777	1	103038	188.00
20777	2	103180	107.00
20777	3	106726	106.00
20777	4	100691	50.00
20777	5	101871	142.00
20777	6	106738	118.00
20777	7	102516	69.00
20777	8	103780	112.00
20777	9	106298	182.00
20777	10	107228	176.00
20777	11	106834	154.00
20777	12	106875	158.00
20777	13	104955	168.00
20778	1	106507	118.00
20778	2	102682	190.00
20778	3	103871	156.00
20778	4	105989	136.00
20778	5	102082	153.00
20778	6	105280	142.50
20778	7	102362	47.00
20778	8	100786	104.00
20778	9	101446	148.00
20778	10	104252	176.50
20778	11	101486	176.00
20778	12	104499	64.00
20778	13	100668	110.00
20778	14	107463	163.00
20778	15	107799	144.50
20778	16	100748	176.50
20778	17	103353	160.00
20778	18	106775	140.00
20778	19	101073	142.00
20779	1	107623	93.00
20779	2	104474	156.00
20779	3	104130	200.00
20779	4	104289	136.00
20779	5	103748	158.00
20779	6	106456	190.50
20779	7	106294	136.00
20779	8	102216	158.00
20779	9	101749	143.50
20780	1	103084	107.00
20780	2	102054	170.00
20780	3	107536	70.50
20780	4	104714	128.50
20780	5	102402	174.00
20780	6	104731	186.00
20780	7	104485	168.00
20780	8	102469	88.00
20780	9	101618	199.50
20780	10	104320	134.00
20780	11	105372	182.50
20780	12	103470	79.00
20780	13	104584	60.00
20780	14	103810	146.00
20780	15	106289	130.00
20780	16	106919	184.00
20780	17	102577	144.00
20780	18	102001	127.00
20780	19	101971	138.00
20781	1	102541	141.50
20781	2	106123	132.50
20781	3	105125	172.00
20781	4	106953	202.50
20781	5	100572	144.00
20781	6	103194	156.00
20781	7	103582	174.00
20781	8	101938	148.00
20781	9	104871	146.50
20781	10	105147	168.00
20782	1	104453	166.00
20782	2	102642	94.00
20782	3	101387	96.00
20782	4	101780	178.00
20783	1	102876	140.00
20783	2	105566	176.00
20783	3	106428	120.00
20783	4	107419	136.00
20783	5	101374	162.00
20783	6	105064	145.50
20783	7	101670	194.50
20783	8	102325	146.00
20783	9	100786	32.00
20783	10	105304	158.00
20783	11	104584	73.50
20783	12	102234	176.50
20783	13	108071	70.00
20783	14	100844	152.50
20783	15	102261	146.00
20783	16	107444	182.00
20783	17	105533	152.00
20783	18	103218	156.00
20784	1	103298	178.00
20784	2	100668	57.50
20785	1	104438	177.50
20785	2	103115	164.50
20785	3	106578	175.00
20785	4	103881	85.50
20785	5	101579	164.00
20785	6	103530	170.00
20785	7	107037	158.00
20785	8	105939	139.50
20785	9	104230	77.00
20785	10	102536	125.00
20785	11	102192	188.00
20785	12	101528	154.00
20785	13	100992	134.00
20785	14	101032	126.00
20786	1	104643	182.00
20786	2	102026	166.00
20786	3	105420	150.00
20786	4	107661	133.00
20786	5	108133	82.00
20786	6	107918	61.00
20786	7	106105	77.50
20786	8	102770	50.00
20786	9	105604	77.00
20786	10	101663	86.00
20786	11	104034	120.00
20786	12	107740	149.50
20787	1	106223	106.00
20787	2	105685	164.00
20787	3	106726	61.00
20787	4	106962	69.00
20787	5	106262	135.00
20787	6	101838	162.00
20787	7	107918	60.00
20787	8	102991	172.00
20787	9	105615	157.00
20787	10	105923	146.00
20787	11	106028	84.00
20787	12	107076	124.00
20787	13	107856	154.00
20787	14	104995	142.00
20787	15	105949	104.00
20787	16	103815	53.00
20787	17	107824	174.00
20787	18	103920	160.00
20787	19	102291	174.00
20787	20	103147	95.00
20788	1	104474	86.00
20788	2	101796	163.50
20788	3	103017	106.00
20788	4	102362	87.00
20788	5	102434	160.00
20788	6	101653	151.50
20788	7	102803	170.00
20788	8	104829	196.00
20788	9	104757	117.50
20788	10	101490	190.00
20789	1	101712	186.00
20789	2	101659	106.00
20789	3	108007	186.00
20789	4	102203	94.00
20789	5	106223	43.00
20789	6	106962	105.50
20789	7	101015	142.50
20789	8	101603	108.00
20789	9	104336	162.00
20789	10	106192	86.00
20789	11	107170	149.00
20789	12	101285	140.00
20789	13	106538	116.00
20789	14	104882	116.00
20789	15	105458	57.00
20789	16	101423	164.00
20789	17	101100	164.00
20790	1	104975	138.00
20790	2	107881	158.00
20790	3	104086	73.00
20790	4	104567	162.00
20790	5	106683	140.00
20791	1	104157	116.00
20791	2	101173	134.50
20791	3	107314	154.00
20791	4	103047	156.00
20791	5	105097	134.00
20791	6	101685	64.00
20791	7	105352	160.00
20791	8	107869	150.00
20791	9	103443	178.00
20791	10	106323	156.00
20791	11	104708	130.00
20791	12	102909	106.00
20791	13	103417	152.00
20791	14	104054	138.00
20791	15	105544	166.00
20791	16	100709	138.00
20791	17	100546	137.50
20791	18	106608	134.00
20791	19	103841	152.00
20792	1	100691	67.50
20792	2	107135	138.00
20792	3	106105	88.00
20792	4	107499	93.00
20792	5	106591	36.00
20792	6	104523	122.00
20792	7	103272	72.00
20792	8	102133	181.00
20792	9	100604	175.50
20793	1	103139	162.00
20793	2	107391	179.00
20793	3	100934	148.00
20793	4	103235	126.00
20793	5	102312	136.00
20793	6	104832	90.50
20794	1	106750	155.50
20794	2	107972	76.00
20794	3	104410	184.50
20794	4	103454	88.00
20794	5	107138	146.00
20794	6	108085	126.00
20794	7	106313	72.00
20795	1	107680	148.00
20795	2	102160	142.00
20795	3	107041	154.00
20795	4	101346	196.00
20795	5	103122	152.00
20795	6	107107	138.00
20795	7	104683	144.00
20795	8	104230	47.00
20796	1	103172	134.00
20796	2	106886	134.00
20796	3	101218	69.00
20796	4	103396	134.00
20796	5	103314	186.00
20797	1	105644	182.00
20797	2	104789	66.00
20797	3	100763	138.00
20797	4	105886	110.00
20797	5	104614	174.00
20797	6	107086	178.00
20797	7	107757	146.50
20797	8	105327	189.50
20797	9	104086	77.00
20797	10	100805	112.00
20797	11	106552	148.50
20797	12	107977	169.00
20797	13	100862	140.00
20797	14	107938	130.00
20798	1	100576	124.00
20798	2	105166	151.00
20798	3	107206	146.00
20798	4	106715	118.00
20798	5	106672	124.00
20798	6	107838	110.00
20799	1	104019	124.00
20799	2	107623	91.00
20799	3	104499	58.00
20799	4	101387	62.00
20800	1	103172	159.00
20800	2	106886	142.00
20800	3	101218	170.50
20800	4	103396	138.00
20800	5	103314	188.00
20801	1	105834	154.00
20801	2	103773	146.00
20801	3	106283	168.00
20801	4	103454	220.00
20801	5	104984	110.00
20801	6	101557	158.00
20801	7	103605	184.00
20801	8	106313	124.00
20801	9	107009	175.50
20801	10	106488	75.00
20801	11	105476	66.00
20801	12	105088	102.00
20802	1	100549	183.00
20802	2	104070	136.00
20802	3	107761	112.00
20802	4	105776	178.00
20802	5	101510	186.00
20802	6	104091	168.00
20802	7	106587	93.50
20802	8	100897	148.00
20802	9	105029	184.00
20802	10	105265	200.00
20802	11	102950	67.00
20802	12	107499	146.00
20802	13	103503	168.00
20802	14	101548	200.00
20802	15	101886	154.00
20802	16	106659	192.00
20802	17	105438	167.50
20802	18	100478	196.00
20802	19	100514	144.00
20802	20	105458	136.00
20802	21	103973	120.00
20802	22	105286	142.00
20802	23	103404	138.00
20802	24	100475	204.00
20802	25	100953	112.00
20802	26	102964	162.00
20803	1	100549	183.00
20803	2	104070	136.00
20803	3	107761	112.00
20803	4	105776	178.00
20803	5	101510	186.00
20803	6	104091	168.00
20803	7	106587	93.50
20803	8	100897	140.00
20803	9	105029	184.00
20803	10	105265	192.00
20803	11	102950	67.00
20803	12	107499	146.00
20803	13	103503	168.00
20803	14	101548	200.00
20803	15	101886	154.00
20803	16	106659	192.00
20803	17	105438	171.50
20803	18	100478	204.00
20803	19	100514	144.00
20803	20	105458	126.00
20803	21	103973	120.00
20803	22	105286	142.00
20803	23	103404	138.00
20803	24	100475	204.00
20803	25	100953	112.00
20803	26	102964	162.00
20804	1	104453	162.00
20804	2	102642	221.50
20804	3	101387	103.50
20804	4	101780	176.00
20805	1	104975	107.50
20805	2	107881	122.00
20805	3	104499	51.00
20805	4	104567	98.00
20805	5	106683	155.00
20806	1	104019	120.50
20806	2	103643	50.00
20806	3	103748	46.00
20806	4	104499	125.00
20807	1	102098	184.00
20807	2	101182	158.00
20807	3	105393	142.00
20807	4	105188	90.00
20807	5	105476	66.00
20808	1	107680	30.00
20808	2	104438	144.00
20808	3	103115	137.50
20808	4	106578	164.00
20808	5	105097	87.00
20808	6	103881	150.00
20808	7	101579	138.00
20808	8	103530	174.00
20808	9	107037	133.00
20808	10	108188	138.00
20808	11	105939	160.00
20808	12	104708	40.00
20808	13	104230	62.50
20808	14	102536	150.50
20808	15	102192	156.00
20808	16	101528	166.00
20808	17	100992	126.00
20808	18	101032	156.00
20808	19	100466	93.50
20809	1	102876	128.00
20809	2	105566	190.00
20809	3	106428	97.00
20809	4	107419	135.00
20809	5	100643	57.00
20809	6	101374	158.00
20809	7	105064	128.00
20809	8	101670	208.00
20809	9	102325	146.00
20809	10	105304	120.50
20809	11	102234	87.00
20809	12	108071	166.00
20809	13	100844	112.00
20809	14	102261	149.00
20809	15	107444	174.00
20809	16	105533	134.50
20809	17	105814	52.00
20809	18	103218	124.00
20810	1	101259	148.50
20810	2	106145	130.00
20810	3	102749	156.00
20810	4	103478	171.50
20810	5	102711	165.50
20810	6	101314	116.00
20810	7	102382	150.00
20810	8	106046	190.00
20810	9	108044	162.00
20810	10	105707	160.00
20810	11	100698	162.00
20810	12	106629	148.00
20811	1	107680	116.00
20811	2	102160	174.50
20811	3	107041	154.00
20811	4	101346	175.00
20811	5	103122	148.00
20811	6	107107	131.00
20811	7	104683	164.00
20811	8	106516	12.00
20812	1	107623	81.00
20812	2	104789	59.50
20812	3	104130	168.00
20812	4	104289	110.00
20812	5	103748	98.00
20812	6	103810	69.00
20812	7	106456	190.00
20812	8	106294	144.00
20812	9	102216	176.00
20812	10	101749	152.00
20813	1	104157	214.00
20813	2	101173	143.00
20813	3	107314	138.00
20813	4	103047	172.00
20813	5	105097	65.00
20813	6	105352	164.00
20813	7	107869	138.00
20813	8	107037	35.50
20813	9	103443	154.00
20813	10	106323	144.50
20813	11	104708	94.00
20813	12	102909	170.00
20813	13	103417	138.00
20813	14	104054	170.00
20813	15	105544	160.00
20813	16	100709	112.00
20813	17	100546	129.00
20813	18	101971	81.00
20813	19	106608	164.50
20813	20	103841	128.00
20814	1	103139	200.50
20814	2	107391	182.00
20814	3	100934	156.00
20814	4	106953	91.00
20814	5	103235	132.00
20814	6	104832	111.00
20815	1	102800	43.00
20816	1	104920	83.00
20816	2	106223	165.00
20816	3	105685	186.00
20816	4	106726	146.00
20816	5	106962	133.00
20816	6	106262	146.00
20816	7	101838	136.00
20816	8	107918	129.50
20816	9	102991	196.00
20816	10	105615	88.50
20816	11	106028	165.00
20816	12	107076	170.50
20816	13	107856	178.00
20816	14	104995	156.50
20816	15	105949	138.00
20816	16	103815	144.00
20816	17	107824	41.00
20816	18	103920	124.00
20816	19	108164	94.00
20816	20	105509	79.00
20816	21	102291	136.00
20816	22	103147	157.50
20817	1	105644	175.00
20817	2	104789	65.00
20817	3	100763	144.00
20817	4	104614	140.00
20817	5	107086	222.50
20817	6	107757	138.00
20817	7	105327	92.50
20817	8	104829	70.00
20817	9	104086	158.00
20817	10	100805	122.00
20817	11	106552	172.00
20817	12	107977	202.00
20817	13	100748	81.00
20817	14	100862	198.00
20817	15	100546	68.00
20817	16	107938	151.50
20818	1	101712	192.00
20818	2	105747	54.00
20818	3	101659	112.00
20818	4	108007	204.00
20818	5	102203	94.00
20818	6	107893	164.00
20818	7	101015	150.00
20818	8	101603	174.00
20818	9	104336	168.00
20818	10	102837	59.00
20818	11	106192	97.50
20818	12	107170	156.00
20818	13	101285	120.00
20818	14	103940	64.50
20818	15	106538	85.00
20818	16	104882	110.00
20818	17	107824	75.00
20818	18	104955	71.00
20818	19	101423	140.00
20818	20	101100	167.50
20819	1	106083	144.00
20819	2	107174	139.50
20819	3	108093	200.00
20819	4	102953	131.00
20819	5	101151	206.00
20819	6	100643	73.00
20819	7	106667	162.00
20819	8	103470	160.00
20819	9	105859	187.50
20819	10	104558	116.00
20819	11	104670	142.00
20819	12	101897	142.00
20819	13	106166	162.00
20819	14	107554	179.00
20819	15	107295	140.00
20819	16	102500	174.00
20819	17	106244	186.00
20819	18	100466	81.00
20819	19	106411	132.00
20820	1	106750	138.00
20820	2	107972	126.00
20820	3	104410	196.00
20820	4	107138	128.00
20820	5	108085	169.00
20820	6	106488	99.50
20821	1	106507	140.00
20821	2	102682	144.00
20821	3	106428	75.00
20821	4	103871	90.00
20821	5	105989	146.00
20821	6	102082	50.00
20821	7	105280	122.00
20821	8	102362	140.00
20821	9	101446	154.00
20821	10	104252	196.00
20821	11	101486	130.50
20821	12	100668	140.00
20821	13	107463	168.50
20821	14	107799	150.00
20821	15	100748	93.00
20821	16	103353	164.00
20821	17	106775	170.00
20821	18	101073	142.00
20822	1	104749	66.00
20822	2	104643	188.00
20822	3	102026	173.50
20822	4	105420	134.00
20822	5	107661	196.00
20822	6	108133	156.00
20822	7	101663	152.00
20822	8	104034	90.00
20822	9	107740	165.00
20823	1	100576	159.50
20823	2	107325	152.00
20823	3	103643	49.00
20823	4	105166	98.00
20823	5	107206	160.00
20823	6	106715	102.00
20823	7	106672	148.00
20823	8	107838	166.00
20824	1	107135	52.50
20824	2	102950	65.50
20824	3	106105	154.00
20824	4	104523	178.00
20824	5	102133	183.50
20824	6	100604	140.00
20824	7	105509	35.00
20825	1	103038	131.00
20825	2	103180	144.00
20825	3	100691	146.00
20825	4	101871	82.00
20825	5	106738	150.00
20825	6	102516	130.00
20825	7	107050	76.00
20825	8	106298	192.00
20825	9	107228	128.00
20825	10	106834	150.00
20825	11	106875	140.50
20825	12	104955	85.00
20826	1	107623	108.00
20826	2	104474	156.00
20826	3	101796	168.50
20826	4	103017	102.00
20826	5	102434	128.00
20826	6	101653	166.00
20826	7	102803	170.00
20826	8	104829	108.00
20826	9	104757	142.50
20826	10	106516	32.00
20826	11	101490	148.00
20827	1	103084	132.00
20827	2	102054	155.50
20827	3	107536	158.00
20827	4	104714	158.00
20827	5	102402	152.00
20827	6	104731	172.00
20827	7	104485	183.50
20827	8	102469	128.00
20827	9	101618	176.00
20827	10	104320	134.50
20827	11	105372	139.00
20827	12	103810	81.00
20827	13	106289	167.00
20827	14	106919	176.00
20827	15	102577	170.00
20827	16	105814	70.50
20827	17	101971	89.00
20827	18	108206	103.50
20828	1	102541	148.00
20828	2	106123	135.50
20828	3	102082	92.00
20828	4	105125	138.00
20828	5	106953	80.00
20828	6	100572	129.00
20828	7	103194	172.00
20828	8	103582	182.00
20828	9	101938	128.00
20828	10	104871	156.50
20828	11	105147	162.50
20829	1	105175	121.00
20829	2	107153	86.00
20829	3	100444	88.00
20829	4	104901	163.50
20829	5	103382	142.00
20829	6	103555	130.00
20829	7	107363	156.00
20829	8	101432	144.00
20829	9	104383	116.00
20829	10	104274	134.00
20830	1	106431	126.00
20830	2	106378	159.00
20830	3	105243	108.00
20830	4	107709	197.50
20830	5	101391	76.00
20830	6	102837	89.00
20830	7	102770	176.00
20830	8	103707	186.50
20830	9	106806	210.00
20830	10	105604	144.00
20830	11	101131	152.50
20831	1	106362	192.00
20831	2	102234	99.00
20832	1	107135	92.50
20832	2	106105	148.00
20832	3	108209	78.00
20832	4	104523	132.00
20832	5	102133	166.00
20832	6	100604	112.00
20833	1	106431	104.00
20833	2	106378	161.50
20833	3	105243	171.00
20833	4	107709	184.00
20833	5	108133	74.00
20833	6	102770	154.00
20833	7	103707	166.00
20833	8	106806	186.00
20833	9	105604	132.00
20833	10	101131	162.50
20834	1	103298	180.00
20834	2	100698	82.00
20834	3	103670	46.00
20835	1	106145	26.00
20835	2	104474	88.00
20835	3	101796	158.50
20835	4	103017	154.00
20835	5	101653	184.00
20835	6	103530	82.50
20835	7	102803	182.00
20835	8	104829	59.00
20835	9	103172	65.00
20835	10	104757	126.00
20835	11	106516	90.00
20835	12	101490	170.00
20836	1	107623	80.00
20836	2	100763	56.00
20836	3	104130	191.00
20836	4	104289	122.50
20836	5	101314	30.00
20836	6	103748	164.00
20836	7	106456	196.00
20836	8	106294	160.00
20836	9	102216	144.00
20836	10	101749	142.00
20837	1	103038	132.00
20837	2	103180	124.00
20837	3	100691	114.00
20837	4	101871	76.00
20837	5	107918	71.50
20837	6	106738	186.00
20837	7	102516	152.00
20837	8	107856	35.00
20837	9	104995	49.00
20837	10	103780	124.00
20837	11	106538	56.50
20837	12	106298	188.00
20837	13	107228	152.00
20837	14	106834	171.00
20837	15	106875	160.00
20837	16	104955	177.50
20838	1	104975	64.00
20838	2	103084	168.00
20838	3	106507	86.00
20838	4	102054	144.50
20838	5	107536	84.00
20838	6	104714	160.00
20838	7	102402	146.00
20838	8	104731	178.00
20838	9	104485	196.00
20838	10	102469	104.00
20838	11	101618	125.00
20838	12	104320	121.00
20838	13	105372	116.00
20838	14	103810	100.00
20838	15	106289	174.00
20838	16	106919	188.00
20838	17	102577	142.00
20838	18	101971	137.00
20838	19	108206	139.50
20839	1	104643	178.00
20839	2	102026	120.00
20839	3	102441	120.00
20839	4	105420	130.00
20839	5	107661	164.00
20839	6	108133	68.00
20839	7	101663	62.00
20839	8	104034	218.50
20839	9	107740	141.00
20840	1	107680	160.00
20840	2	102160	158.00
20840	3	107041	128.00
20840	4	101346	194.50
20840	5	103122	140.00
20840	6	107107	146.00
20840	7	104683	64.00
20841	1	105175	144.00
20841	2	104901	81.00
20841	3	103382	130.00
20841	4	103555	138.00
20841	5	107363	142.00
20841	6	101432	172.00
20841	7	104383	146.00
20841	8	107589	128.00
20841	9	101663	30.00
20841	10	104274	116.00
20842	1	103871	104.00
20842	2	101618	43.50
20842	3	103810	84.00
20842	4	103172	79.00
20842	5	106886	136.50
20842	6	101218	139.50
20842	7	103396	158.00
20842	8	103314	200.00
20843	1	106362	178.00
20843	2	103841	56.00
20844	1	101259	150.00
20844	2	106145	86.00
20844	3	102749	169.50
20844	4	103478	142.00
20844	5	102711	92.00
20844	6	101314	118.00
20844	7	102382	184.00
20844	8	106046	183.50
20844	9	108044	176.50
20844	10	105707	140.00
20844	11	100698	70.00
20844	12	106629	64.00
20845	1	104453	148.00
20845	2	102642	184.00
20845	3	101387	124.00
20845	4	101780	188.00
20846	1	102541	168.00
20846	2	106123	166.00
20846	3	105125	162.00
20846	4	106953	74.00
20846	5	100572	150.00
20846	6	103194	164.00
20846	7	103582	180.00
20846	8	101938	146.00
20846	9	106629	74.00
20846	10	104871	186.00
20846	11	105147	162.50
20847	1	104975	96.00
20847	2	107881	162.00
20847	3	108244	82.00
20847	4	108287	58.00
20847	5	104567	118.00
20847	6	104683	98.00
20847	7	106683	162.00
20848	1	102876	139.50
20848	2	105566	196.00
20848	3	106428	161.00
20848	4	107419	156.00
20848	5	101374	137.50
20848	6	105064	148.00
20848	7	101670	182.00
20848	8	102325	154.50
20848	9	105304	163.00
20848	10	104195	38.00
20848	11	102234	188.00
20848	12	108071	145.00
20848	13	100844	166.00
20848	14	107444	176.00
20848	15	105533	158.00
20848	16	105814	124.00
20848	17	103218	114.00
20849	1	105834	137.00
20849	2	103984	28.00
20849	3	103773	73.00
20849	4	107267	32.00
20849	5	106283	155.50
20849	6	103454	150.00
20849	7	101557	148.00
20849	8	103605	188.00
20849	9	106313	151.50
20849	10	107009	151.50
20849	11	106488	192.00
20849	12	105088	178.00
20850	1	104438	152.00
20850	2	103115	142.00
20850	3	106578	142.50
20850	4	103881	144.00
20850	5	101579	158.50
20850	6	103530	93.00
20850	7	107037	154.00
20850	8	104829	97.00
20850	9	108188	64.00
20850	10	105939	160.00
20850	11	102536	138.00
20850	12	102192	194.50
20850	13	101528	144.00
20850	14	100992	146.00
20850	15	101032	141.50
20851	1	106507	98.00
20851	2	102682	148.00
20851	3	103871	66.00
20851	4	105989	174.00
20851	5	102082	98.00
20851	6	105280	41.00
20851	7	102362	156.00
20851	8	101446	115.00
20851	9	104252	172.00
20851	10	101486	158.00
20851	11	100668	98.50
20851	12	107463	186.00
20851	13	107799	138.50
20851	14	100748	158.00
20851	15	103353	190.50
20851	16	106775	154.00
20851	17	101073	130.00
20852	1	105644	187.50
20852	2	107623	84.00
20852	3	104789	150.50
20852	4	100763	123.00
20852	5	105886	50.00
20852	6	104614	117.00
20852	7	107086	209.00
20852	8	107757	99.00
20852	9	108287	22.00
20852	10	105327	104.00
20852	11	101830	105.50
20852	12	104086	144.00
20852	13	104346	106.00
20852	14	100805	186.00
20852	15	106552	142.00
20852	16	107977	178.00
20852	17	100862	152.00
20852	18	107938	146.00
20853	1	106083	138.00
20853	2	107174	146.00
20853	3	108093	192.50
20853	4	102953	168.00
20853	5	101151	160.50
20853	6	105045	114.00
20853	7	106667	178.00
20853	8	102711	36.00
20853	9	101446	52.50
20853	10	105097	80.00
20853	11	103470	157.50
20853	12	108331	94.00
20853	13	105859	170.00
20853	14	104558	178.00
20853	15	104670	168.50
20853	16	101897	156.00
20853	17	106166	168.00
20853	18	107554	139.00
20853	19	107295	162.50
20853	20	102500	150.00
20853	21	106244	184.50
20853	22	103218	28.00
20853	23	100466	152.00
20853	24	106411	164.00
20854	1	104019	152.00
20854	2	108254	101.00
20854	3	104499	122.50
20855	1	106750	146.00
20855	2	101182	57.00
20855	3	107972	218.50
20855	4	104410	192.00
20855	5	107138	138.50
20855	6	108085	170.00
20856	1	103139	176.00
20856	2	107391	188.00
20856	3	104614	48.50
20856	4	105280	38.50
20856	5	103235	140.00
20856	6	102312	168.00
20856	7	104832	148.00
20857	1	104157	108.00
20857	2	101173	140.00
20857	3	107314	152.00
20857	4	103047	190.00
20857	5	106953	110.00
20857	6	105097	88.00
20857	7	101685	140.00
20857	8	105352	159.50
20857	9	107869	140.00
20857	10	103443	144.00
20857	11	106323	122.00
20857	12	104708	148.00
20857	13	102909	140.00
20857	14	103417	149.00
20857	15	104054	146.00
20857	16	105544	134.00
20857	17	100709	124.00
20857	18	100546	160.00
20857	19	106608	156.00
20857	20	103841	106.00
20858	1	101712	178.00
20858	2	101659	122.00
20858	3	108007	150.00
20858	4	102203	80.00
20858	5	102026	45.50
20858	6	107893	112.00
20858	7	101015	112.00
20858	8	101603	149.00
20858	9	104336	159.00
20858	10	106192	95.00
20858	11	107170	152.00
20858	12	101285	130.00
20858	13	103940	144.00
20858	14	106538	51.00
20858	15	104882	160.00
20858	16	101423	126.00
20858	17	101100	176.00
20859	1	100576	143.00
20859	2	107325	130.00
20859	3	108254	71.00
20859	4	103643	168.00
20859	5	105166	124.00
20859	6	107206	136.00
20859	7	106715	168.00
20859	8	107838	140.00
20860	1	105209	28.00
20860	2	104920	108.00
20860	3	101510	46.50
20860	4	106223	98.00
20860	5	105685	114.00
20860	6	106726	154.00
20860	7	106962	182.00
20860	8	106262	142.00
20860	9	101838	148.00
20860	10	107918	77.00
20860	11	102991	186.00
20860	12	105265	111.00
20860	13	105923	176.00
20860	14	106028	130.00
20860	15	108209	60.00
20860	16	107856	61.00
20860	17	104995	111.00
20860	18	105949	140.00
20860	19	103815	166.00
20860	20	107824	138.00
20860	21	103920	182.00
20860	22	108164	144.00
20860	23	105509	115.00
20860	24	102291	132.00
20860	25	103147	136.00
20861	1	103773	113.00
20861	2	102098	175.50
20861	3	101182	99.00
20861	4	107267	53.00
20861	5	101784	99.50
20861	6	105393	158.00
20861	7	105188	90.00
20861	8	105476	75.50
20862	1	100549	154.00
20862	2	104070	153.00
20862	3	105776	178.00
20862	4	101510	133.00
20862	5	104091	162.00
20862	6	100897	149.00
20862	7	105029	144.00
20862	8	104901	83.00
20862	9	105265	65.00
20862	10	102950	148.00
20862	11	107499	156.00
20862	12	103503	148.00
20862	13	101548	186.00
20862	14	101886	100.00
20862	15	106659	176.00
20862	16	105438	162.00
20862	17	100478	178.00
20862	18	100514	154.00
20862	19	108298	144.00
20862	20	105458	134.00
20862	21	103973	190.00
20862	22	105286	136.00
20862	23	103404	152.50
20862	24	100475	176.00
20862	25	100953	108.00
20862	26	102964	144.00
20863	1	107680	156.00
20863	2	102160	122.00
20863	3	107041	130.00
20863	4	102469	29.00
20863	5	101346	182.00
20863	6	103122	150.00
20863	7	102234	54.00
20863	8	107107	122.00
20863	9	104683	143.50
20864	1	107391	184.00
20864	2	102082	57.00
20864	3	100934	139.50
20864	4	103235	110.00
20864	5	102312	67.00
20864	6	104832	126.00
20865	1	102098	126.00
20865	2	101182	162.00
20865	3	107138	80.00
20865	4	105393	140.50
20866	1	105209	70.00
20866	2	106223	160.00
20866	3	105685	102.00
20866	4	106726	124.50
20866	5	106962	102.00
20866	6	106262	141.50
20866	7	101838	130.00
20866	8	101391	24.50
20866	9	107918	192.00
20866	10	102991	192.00
20866	11	105615	102.00
20866	12	105923	80.00
20866	13	106028	136.00
20866	14	108209	100.00
20866	15	107076	94.00
20866	16	104995	128.00
20866	17	105949	135.50
20866	18	103815	134.50
20866	19	107824	116.00
20866	20	103920	158.00
20866	21	108164	132.00
20866	22	103147	145.50
20867	1	106362	176.50
20867	2	101387	118.00
20868	1	100576	188.00
20868	2	107325	178.00
20868	3	108254	176.00
20868	4	103643	118.00
20868	5	105166	156.00
20868	6	107206	124.00
20868	7	106715	124.00
20868	8	101883	39.00
20868	9	106672	126.00
20868	10	107838	134.00
20869	1	106507	136.00
20869	2	102682	104.00
20869	3	105989	136.00
20869	4	102082	107.00
20869	5	105280	140.00
20869	6	102362	170.00
20869	7	100786	120.00
20869	8	105304	59.00
20869	9	101446	158.00
20869	10	104252	166.00
20869	11	101486	143.50
20869	12	106990	108.00
20869	13	107463	113.00
20869	14	107799	162.00
20869	15	100748	154.00
20869	16	103353	144.00
20869	17	106775	177.50
20869	18	101073	156.00
20870	1	101374	81.00
20870	2	103298	134.00
20870	3	103670	110.00
20870	4	102500	43.00
20870	5	102800	38.00
20871	1	102541	144.00
20871	2	106123	150.00
20871	3	105125	136.00
20871	4	106953	164.00
20871	5	100572	160.00
20871	6	103194	128.00
20871	7	103582	198.00
20871	8	101938	158.50
20871	9	104871	164.00
20871	10	105147	164.00
20872	1	100549	144.00
20872	2	104070	169.00
20872	3	107761	80.00
20872	4	105776	142.00
20872	5	101510	186.00
20872	6	104091	136.00
20872	7	106587	123.50
20872	8	100897	144.00
20872	9	105029	98.00
20872	10	105265	188.50
20872	11	102950	158.00
20872	12	107499	148.00
20872	13	103503	150.00
20872	14	101548	118.00
20872	15	104995	32.00
20872	16	101886	108.00
20872	17	106659	146.00
20872	18	105438	156.00
20872	19	100478	105.00
20872	20	100514	128.00
20872	21	102133	83.00
20872	22	108298	129.00
20872	23	105458	146.50
20872	24	103973	140.50
20872	25	105286	120.00
20872	26	103404	136.00
20872	27	100475	178.50
20872	28	100953	156.50
20872	29	102964	140.00
20873	1	106750	138.00
20873	2	107972	102.00
20873	3	104410	75.00
20873	4	103454	74.50
20873	5	107138	78.00
20873	6	108085	189.00
20874	1	105566	63.00
20874	2	104438	156.00
20874	3	103115	164.00
20874	4	106578	74.00
20874	5	103881	93.00
20874	6	101579	109.00
20874	7	103530	185.00
20874	8	107037	148.00
20874	9	108188	166.00
20874	10	105939	174.00
20874	11	104230	134.00
20874	12	102536	139.00
20874	13	102192	170.00
20874	14	107295	96.00
20874	15	101528	130.00
20874	16	101032	143.50
20875	1	102876	149.00
20875	2	105566	115.00
20875	3	106428	130.00
20875	4	107419	148.50
20875	5	101374	71.00
20875	6	105064	134.00
20875	7	101670	189.50
20875	8	102325	136.00
20875	9	105304	73.00
20875	10	102234	116.00
20875	11	108071	130.00
20875	12	100844	173.00
20875	13	107444	191.00
20875	14	105533	150.00
20875	15	105814	150.00
20875	16	103218	152.00
20876	1	101712	193.50
20876	2	108367	80.00
20876	3	105747	54.00
20876	4	101659	138.00
20876	5	108007	150.00
20876	6	102203	222.00
20876	7	107893	125.00
20876	8	101603	158.50
20876	9	104336	96.00
20876	10	105029	39.00
20876	11	102837	152.00
20876	12	106192	166.00
20876	13	101285	170.00
20876	14	103940	72.00
20876	15	106538	170.00
20876	16	102706	128.00
20876	17	104882	130.50
20876	18	101423	161.50
20876	19	101100	132.00
20877	1	106105	144.50
20877	2	104523	144.00
20877	3	102133	67.00
20877	4	107824	30.00
20878	1	104019	159.50
20878	2	103881	29.00
20878	3	101883	10.00
20879	1	107623	173.50
20879	2	104130	178.50
20879	3	104289	116.00
20879	4	103748	138.00
20879	5	102312	77.00
20879	6	106456	188.00
20879	7	106294	140.00
20879	8	102216	143.00
20879	9	101749	178.00
20880	1	104453	159.00
20880	2	102642	114.50
20880	3	101387	72.00
20880	4	101780	174.00
20881	1	103084	119.00
20881	2	102054	182.00
20881	3	107536	124.00
20881	4	104714	144.00
20881	5	102402	138.00
20881	6	104731	183.00
20881	7	104485	180.00
20881	8	102469	87.00
20881	9	101618	176.00
20881	10	104320	144.00
20881	11	105372	142.00
20881	12	104584	120.00
20881	13	103810	126.00
20881	14	107463	57.00
20881	15	106289	148.00
20881	16	106919	188.00
20881	17	102577	162.00
20881	18	102001	127.00
20881	19	101971	146.00
20881	20	108206	164.00
20882	1	104157	111.00
20882	2	101173	146.00
20882	3	107314	149.00
20882	4	103047	174.00
20882	5	105097	140.00
20882	6	105352	176.00
20882	7	107869	152.00
20882	8	103443	81.00
20882	9	106323	134.00
20882	10	104708	150.00
20882	11	106683	93.00
20882	12	102909	148.00
20882	13	103417	160.00
20882	14	104054	142.00
20882	15	105544	116.00
20882	16	100709	126.00
20882	17	100546	120.00
20882	18	106608	122.50
20882	19	103841	144.00
20882	20	108405	102.00
20883	1	103038	50.00
20883	2	103180	150.00
20883	3	100691	116.00
20883	4	105420	61.00
20883	5	101871	161.00
20883	6	106738	118.00
20883	7	102516	138.00
20883	8	106298	124.00
20883	9	107228	140.50
20883	10	106834	124.50
20883	11	106875	166.00
20883	12	104955	182.00
20883	13	108164	48.00
20884	1	104157	45.00
20884	2	106886	180.00
20884	3	101218	136.00
20884	4	103396	118.00
20884	5	103314	194.00
20885	1	106431	160.00
20885	2	106378	149.50
20885	3	105243	142.00
20885	4	107709	187.50
20885	5	104336	35.50
20885	6	101391	84.00
20885	7	102770	137.00
20885	8	103707	134.00
20885	9	106806	177.00
20885	10	105604	166.00
20885	11	100478	69.00
20885	12	108389	106.00
20885	13	101131	144.00
20886	1	105175	92.00
20886	2	107153	112.00
20886	3	103382	170.00
20886	4	103555	150.00
20886	5	107363	138.00
20886	6	101432	148.00
20886	7	104383	139.50
20886	8	107589	53.50
20886	9	104274	174.00
20887	1	104157	45.00
20887	2	106886	180.00
20887	3	101218	126.00
20887	4	103396	118.00
20887	5	103314	194.00
20888	1	104749	38.00
20888	2	108413	122.00
20888	3	104643	206.00
20888	4	103038	58.00
20888	5	102026	141.00
20888	6	102441	122.00
20888	7	105420	105.00
20888	8	107661	142.00
20888	9	108133	154.00
20888	10	101663	136.00
20888	11	106298	60.00
20888	12	104034	132.00
20888	13	107740	173.00
20889	1	101259	125.00
20889	2	102749	132.00
20889	3	103478	138.00
20889	4	102711	106.00
20889	5	101314	144.00
20889	6	102382	161.50
20889	7	106046	187.00
20889	8	108044	191.50
20889	9	105707	123.50
20889	10	100698	118.00
20889	11	106629	124.00
20890	1	104749	38.00
20890	2	108413	122.00
20890	3	104643	206.00
20890	4	103038	58.00
20890	5	102026	141.00
20890	6	102441	122.00
20890	7	105420	105.00
20890	8	107661	142.00
20890	9	108133	154.00
20890	10	101663	126.00
20890	11	106298	60.00
20890	12	104034	132.00
20890	13	107740	163.00
20891	1	105644	188.00
20891	2	104789	130.00
20891	3	100763	150.00
20891	4	105886	120.00
20891	5	104614	146.00
20891	6	107086	164.00
20891	7	107757	88.00
20891	8	105327	188.00
20891	9	101830	89.00
20891	10	103443	69.00
20891	11	104086	152.00
20891	12	104346	98.00
20891	13	100805	142.00
20891	14	106552	126.00
20891	15	107977	170.00
20891	16	100862	166.00
20891	17	107938	122.00
20892	1	104975	156.00
20892	2	107881	126.00
20892	3	108244	132.00
20892	4	106578	94.00
20892	5	108287	160.00
20892	6	104567	111.50
20892	7	106683	61.00
20893	1	105834	114.00
20893	2	103984	50.00
20893	3	103773	130.00
20893	4	104410	140.00
20893	5	106283	132.00
20893	6	103454	87.00
20893	7	104984	124.00
20893	8	101557	140.00
20893	9	103605	166.00
20893	10	106313	150.00
20893	11	107009	138.00
20893	12	106488	176.00
20893	13	105088	100.00
20894	1	106083	130.00
20894	2	107174	138.00
20894	3	108093	178.00
20894	4	102953	59.50
20894	5	101151	134.00
20894	6	100643	150.00
20894	7	106667	136.00
20894	8	103470	120.00
20894	9	108331	170.00
20894	10	105859	200.00
20894	11	104558	165.00
20894	12	104670	116.00
20894	13	101897	147.50
20894	14	106166	198.00
20894	15	107554	158.00
20894	16	107295	54.00
20894	17	102500	107.00
20894	18	106244	176.00
20894	19	100466	151.00
20894	20	106411	155.50
20895	1	108346	130.00
20895	2	104474	117.00
20895	3	101796	145.50
20895	4	103017	164.50
20895	5	101653	182.00
20895	6	102803	198.00
20895	7	104829	184.00
20895	8	104757	160.00
20895	9	106516	74.00
20895	10	101490	154.50
20896	1	105834	156.00
20896	2	103984	52.00
20896	3	103773	152.00
20896	4	102098	48.00
20896	5	106283	158.50
20896	6	107138	30.00
20896	7	104984	62.50
20896	8	101557	102.00
20896	9	103605	190.00
20896	10	106313	142.50
20896	11	107009	120.50
20896	12	106488	182.00
20896	13	105088	126.00
20897	1	100576	170.00
20897	2	107325	182.50
20897	3	108254	208.00
20897	4	103643	82.00
20897	5	105166	210.50
20897	6	107206	144.00
20897	7	106715	142.00
20897	8	101883	90.00
20897	9	106672	65.00
20897	10	107838	141.50
20897	11	100748	33.00
20898	1	107135	62.00
20898	2	106105	59.00
20898	3	106591	111.50
20898	4	104523	168.00
20898	5	100514	65.00
20898	6	101285	38.00
20898	7	102133	148.00
20898	8	100604	86.00
20899	1	106886	136.00
20899	2	101218	170.00
20899	3	103396	126.00
20899	4	103314	182.00
20900	1	107135	52.00
20900	2	106105	59.00
20900	3	106591	111.50
20900	4	104523	158.00
20900	5	100514	69.00
20900	6	101285	42.00
20900	7	102133	140.00
20900	8	100604	86.00
20901	1	106507	146.00
20901	2	106362	95.00
20901	3	105989	126.00
20901	4	102082	142.00
20901	5	105280	98.00
20901	6	102362	167.50
20901	7	100786	116.00
20901	8	101446	105.00
20901	9	104252	192.00
20901	10	101486	164.00
20901	11	106990	52.00
20901	12	107463	148.00
20901	13	107799	122.00
20901	14	100748	134.00
20901	15	103353	138.50
20901	16	106775	148.00
20901	17	101073	134.00
20902	1	105209	115.50
20902	2	106223	84.00
20902	3	105685	157.50
20902	4	106726	142.00
20902	5	106962	52.00
20902	6	106262	120.00
20902	7	107918	100.00
20902	8	102991	168.00
20902	9	105615	103.00
20902	10	106105	57.00
20902	11	105923	192.00
20902	12	106028	140.00
20902	13	107076	82.00
20902	14	107856	96.00
20902	15	104995	146.00
20902	16	108484	126.50
20902	17	105949	138.00
20902	18	107824	146.00
20902	19	103920	150.00
20902	20	108164	135.50
20902	21	105509	148.00
20902	22	102291	116.00
20902	23	103147	82.00
20903	1	101712	200.00
20903	2	108367	138.00
20903	3	105747	30.00
20903	4	101659	152.00
20903	5	108007	150.00
20903	6	102203	124.00
20903	7	103180	38.00
20903	8	107893	158.00
20903	9	101015	120.00
20903	10	101603	155.00
20903	11	104336	127.50
20903	12	102837	160.00
20903	13	106192	135.50
20903	14	101285	84.00
20903	15	103940	140.00
20903	16	106538	169.00
20903	17	102706	84.00
20903	18	101423	143.00
20903	19	101100	112.00
20904	1	104975	103.50
20904	2	107881	124.00
20904	3	108244	88.00
20904	4	108287	128.00
20904	5	101346	113.00
20904	6	104567	104.00
20904	7	106683	130.50
20905	1	101173	176.00
20905	2	107314	140.00
20905	3	103047	184.00
20905	4	101685	93.00
20905	5	105352	148.00
20905	6	107869	156.50
20905	7	103443	150.00
20905	8	106323	128.00
20905	9	104708	156.00
20905	10	103417	156.00
20905	11	104054	140.00
20905	12	105544	158.00
20905	13	100709	158.00
20905	14	100546	168.00
20905	15	106608	120.00
20905	16	103841	106.00
20905	17	108405	142.00
20906	1	101259	163.00
20906	2	102876	69.00
20906	3	106145	108.00
20906	4	102749	156.00
20906	5	103478	176.00
20906	6	102711	58.00
20906	7	101314	138.00
20906	8	102382	166.00
20906	9	106046	166.00
20906	10	108044	198.00
20906	11	105707	140.00
20906	12	100698	156.00
20906	13	106629	176.00
20907	1	105175	69.00
20907	2	106378	87.00
20907	3	108512	65.00
20907	4	100444	52.00
20907	5	103382	154.00
20907	6	103555	118.00
20907	7	107363	142.00
20907	8	101432	100.00
20907	9	104383	72.00
20907	10	107589	48.50
20907	11	104274	154.00
20908	1	106362	63.00
20908	2	102711	59.50
20908	3	101446	53.00
20908	4	105939	76.50
20909	1	104019	178.00
20910	1	106750	41.00
20910	2	102098	92.00
20910	3	101182	144.00
20910	4	105393	140.50
20910	5	101557	28.00
20910	6	105476	134.00
20911	1	106083	128.00
20911	2	107174	144.00
20911	3	108093	186.00
20911	4	102953	161.50
20911	5	101151	162.00
20911	6	100643	92.00
20911	7	106667	146.00
20911	8	103470	164.50
20911	9	108331	142.00
20911	10	105859	192.00
20911	11	104558	146.00
20911	12	104670	154.00
20911	13	101897	144.00
20911	14	106166	158.50
20911	15	107554	116.50
20911	16	107295	128.00
20911	17	102500	140.00
20911	18	106244	160.00
20911	19	100466	84.00
20911	20	106411	132.00
20912	1	103084	174.00
20912	2	102054	170.00
20912	3	107536	137.00
20912	4	104714	156.00
20912	5	102402	130.00
20912	6	104731	174.50
20912	7	104485	200.00
20912	8	108121	96.50
20912	9	102469	62.00
20912	10	101618	196.00
20912	11	104320	128.00
20912	12	105372	144.00
20912	13	104584	105.50
20912	14	103810	118.00
20912	15	106289	130.00
20912	16	108438	76.00
20912	17	106919	190.50
20912	18	102577	136.00
20912	19	102001	171.00
20912	20	101971	144.50
20912	21	108206	164.50
20913	1	106431	88.00
20913	2	106378	73.00
20913	3	105243	96.00
20913	4	107709	178.00
20913	5	101391	44.00
20913	6	102770	139.50
20913	7	106806	174.00
20913	8	105604	132.00
20913	9	108389	176.00
20913	10	105458	86.00
20913	11	107740	87.50
20913	12	103147	52.50
20913	13	101131	174.00
20914	1	106750	103.00
20914	2	107972	180.00
20914	3	104410	204.50
20914	4	107138	98.00
20914	5	108085	178.00
20915	1	107623	180.00
20915	2	104130	184.00
20915	3	104289	28.00
20915	4	103748	118.00
20915	5	106456	128.00
20915	6	106294	150.00
20915	7	102216	142.00
20915	8	101749	170.00
20916	1	103180	102.00
20916	2	100691	58.00
20916	3	108512	35.00
20916	4	101871	76.00
20916	5	106738	145.50
20916	6	102516	156.00
20916	7	105438	32.00
20916	8	106298	196.00
20916	9	107228	173.50
20916	10	106834	160.00
20916	11	106875	137.00
20916	12	104955	102.00
20917	1	104453	146.00
20917	2	107463	46.50
20917	3	102642	97.00
20917	4	101387	139.00
20917	5	101780	184.00
20918	1	107680	160.00
20918	2	102160	132.00
20918	3	107041	154.00
20918	4	101346	93.00
20918	5	103122	120.00
20918	6	106456	44.00
20918	7	107107	173.00
20918	8	104683	133.50
20918	9	101387	63.00
20919	1	102876	81.00
20919	2	105566	180.00
20919	3	106428	149.00
20919	4	107419	148.00
20919	5	101374	142.50
20919	6	105064	165.00
20919	7	101670	210.00
20919	8	102325	134.00
20919	9	102234	179.00
20919	10	108071	95.00
20919	11	100844	133.50
20919	12	108480	134.00
20919	13	107444	154.50
20919	14	105533	127.00
20919	15	104832	51.00
20919	16	105814	174.00
20919	17	103218	114.00
20920	1	104438	154.00
20920	2	103115	150.00
20920	3	106578	136.50
20920	4	101579	134.00
20920	5	101653	31.00
20920	6	103530	170.00
20920	7	107037	124.00
20920	8	108188	84.00
20920	9	105939	59.00
20920	10	104230	169.50
20920	11	102536	134.00
20920	12	102192	188.00
20920	13	101528	134.00
20920	14	100992	110.00
20920	15	101032	155.50
20920	16	100466	56.00
20921	1	103298	110.00
20921	2	103670	48.00
20922	1	100549	110.00
20922	2	105175	45.00
20922	3	104070	159.50
20922	4	107761	112.00
20922	5	105776	149.50
20922	6	101510	198.00
20922	7	104091	158.00
20922	8	106587	34.50
20922	9	100897	136.00
20922	10	105029	128.00
20922	11	105265	187.00
20922	12	102950	122.00
20922	13	107499	166.00
20922	14	103503	146.00
20922	15	101548	150.00
20922	16	104383	72.00
20922	17	101886	132.00
20922	18	106659	174.00
20922	19	105438	104.00
20922	20	100478	198.00
20922	21	100514	69.00
20922	22	108298	163.00
20922	23	105458	58.00
20922	24	103973	158.00
20922	25	105286	152.00
20922	26	103404	156.00
20922	27	100475	206.00
20922	28	102964	136.00
20923	1	104749	139.50
20923	2	108413	133.00
20923	3	104643	178.00
20923	4	102026	130.00
20923	5	106962	22.00
20923	6	102441	184.00
20923	7	105420	119.00
20923	8	107661	153.50
20923	9	108133	156.00
20923	10	101663	104.50
20923	11	104034	129.00
20923	12	107740	55.00
20924	1	102876	81.00
20924	2	105566	180.00
20924	3	106428	139.00
20924	4	107419	140.00
20924	5	101374	142.50
20924	6	105064	165.00
20924	7	101670	202.00
20924	8	102325	134.00
20924	9	102234	179.00
20924	10	108071	95.00
20924	11	100844	133.50
20924	12	108480	134.00
20924	13	107444	154.50
20924	14	105533	127.00
20924	15	104832	51.00
20924	16	105814	174.00
20924	17	103218	114.00
20925	1	108346	132.00
20925	2	104474	114.00
20925	3	101796	158.00
20925	4	103017	106.00
20925	5	101653	94.00
20925	6	102803	216.00
20925	7	104829	182.00
20925	8	104757	142.00
20925	9	101490	146.50
20925	10	103841	34.00
20926	1	105644	180.00
20926	2	104789	77.00
20926	3	105886	94.00
20926	4	100643	28.00
20926	5	107086	192.00
20926	6	107757	159.00
20926	7	104086	138.50
20926	8	100805	115.00
20926	9	106552	177.00
20926	10	107977	173.50
20926	11	100862	146.50
20926	12	107938	98.50
20927	1	103139	142.00
20927	2	107391	168.00
20927	3	100934	66.00
20927	4	103235	136.00
20927	5	102312	127.50
20927	6	106672	89.00
20927	7	104832	47.00
20928	1	102541	150.00
20928	2	106123	162.00
20928	3	100934	70.00
20928	4	105125	156.00
20928	5	106953	194.00
20928	6	100572	137.50
20928	7	103194	167.50
20928	8	103582	174.00
20928	9	101938	128.00
20928	10	104871	142.00
20928	11	105147	185.50
20929	1	102098	70.00
20929	2	101182	144.50
20929	3	107267	26.00
20929	4	105393	128.00
20929	5	105476	108.00
20930	1	103084	145.50
20930	2	102054	124.00
20930	3	107536	108.00
20930	4	104714	133.50
20930	5	102402	152.00
20930	6	104731	186.00
20930	7	104485	83.00
20930	8	102469	100.00
20930	9	101618	166.00
20930	10	104320	108.00
20930	11	105372	150.00
20930	12	104584	94.00
20930	13	103810	63.00
20930	14	106289	122.50
20930	15	108438	149.00
20930	16	106919	131.00
20930	17	102577	131.50
20930	18	102001	64.00
20930	19	101971	81.00
20930	20	108206	140.00
20930	21	106775	59.00
20931	1	107623	168.00
20931	2	104130	183.50
20931	3	104289	60.00
20931	4	103748	135.00
20931	5	106456	176.00
20931	6	106294	124.50
20931	7	102216	124.00
20931	8	101749	122.50
20932	1	108413	117.00
20932	2	104643	174.00
20932	3	102026	124.00
20932	4	102441	84.00
20932	5	105420	94.00
20932	6	107661	117.00
20932	7	101871	26.00
20932	8	108133	134.00
20932	9	101663	160.00
20932	10	104034	114.00
20932	11	107740	120.00
20933	1	100576	130.00
20933	2	107325	155.50
20933	3	108254	187.00
20933	4	103643	123.00
20933	5	105166	106.00
20933	6	107206	115.50
20933	7	106715	143.00
20933	8	106672	100.00
20933	9	107838	112.00
20933	10	101971	47.50
20934	1	101259	102.00
20934	2	106145	93.00
20934	3	102749	56.00
20934	4	103478	125.50
20934	5	102711	116.00
20934	6	101314	144.00
20934	7	102382	164.00
20934	8	106046	184.50
20934	9	108044	176.00
20934	10	105707	110.50
20934	11	104567	53.00
20934	12	100698	114.00
20935	1	102541	88.50
20935	2	106123	142.00
20935	3	105125	110.00
20935	4	106953	175.50
20935	5	100572	98.00
20935	6	103194	134.00
20935	7	103810	73.00
20935	8	103582	181.50
20935	9	101938	128.00
20935	10	104871	148.00
20935	11	105147	156.00
20936	1	101712	164.00
20936	2	108367	150.00
20936	3	101659	92.00
20936	4	108007	124.00
20936	5	102203	108.00
20936	6	107893	98.00
20936	7	101015	49.00
20936	8	104336	136.00
20936	9	102837	124.00
20936	10	106192	100.00
20936	11	106806	108.00
20936	12	101285	119.00
20936	13	103940	108.00
20936	14	106538	128.00
20936	15	102706	56.00
20936	16	104882	80.50
20936	17	101423	126.00
20936	18	103920	50.00
20936	19	101100	154.00
20937	1	102876	124.00
20937	2	105566	181.50
20937	3	106428	133.50
20937	4	107419	96.00
20937	5	101374	136.00
20937	6	105064	136.00
20937	7	101670	156.00
20937	8	102325	120.00
20937	9	105304	166.00
20937	10	102234	160.00
20937	11	108071	132.00
20937	12	100844	146.00
20937	13	108480	172.00
20937	14	107444	172.00
20937	15	105533	123.50
20937	16	105814	125.00
20937	17	103218	102.00
20938	1	104453	114.00
20938	2	108613	86.00
20938	3	100786	52.00
20938	4	104346	25.50
20938	5	102642	71.00
20938	6	101387	128.00
20938	7	101780	166.00
20939	1	107757	45.50
20939	2	106886	104.00
20939	3	101218	48.00
20939	4	103396	100.00
20939	5	103314	188.00
20940	1	105209	110.50
20940	2	106223	84.00
20940	3	105685	134.00
20940	4	106726	132.00
20940	5	106962	152.00
20940	6	106262	125.50
20940	7	107893	70.00
20940	8	101838	78.00
20940	9	107918	90.00
20940	10	102991	163.50
20940	11	105615	152.50
20940	12	106028	110.00
20940	13	108209	67.50
20940	14	107856	140.00
20940	15	104995	114.00
20940	16	108484	132.00
20940	17	105949	130.00
20940	18	103815	158.00
20940	19	108456	146.00
20940	20	106875	64.00
20940	21	107824	118.00
20940	22	103920	78.00
20940	23	108164	125.50
20940	24	105509	116.00
20940	25	102291	140.00
20940	26	103147	51.00
20941	1	108592	102.00
20941	2	105175	23.50
20941	3	103038	116.00
20941	4	103180	112.00
20941	5	100691	136.00
20941	6	101015	69.00
20941	7	108512	140.00
20941	8	101871	99.00
20941	9	106738	64.50
20941	10	102516	118.00
20941	11	106298	174.00
20941	12	107228	138.00
20941	13	106834	140.50
20941	14	106875	64.00
20941	15	104955	73.00
20942	1	104157	90.00
20942	2	101173	102.00
20942	3	107314	102.00
20942	4	103047	162.00
20942	5	100572	36.00
20942	6	105352	140.00
20942	7	103443	128.00
20942	8	106323	118.00
20942	9	104708	116.00
20942	10	102909	82.00
20942	11	103417	104.00
20942	12	104054	144.00
20942	13	105544	133.00
20942	14	100709	164.00
20942	15	100546	125.00
20942	16	106608	122.00
20942	17	103841	150.00
20942	18	108405	126.00
20943	1	108346	129.00
20943	2	104474	144.00
20943	3	101796	120.50
20943	4	103017	82.00
20943	5	101653	132.00
20943	6	102803	172.00
20943	7	104829	167.50
20943	8	104757	124.00
20943	9	101490	116.00
20944	1	103773	137.50
20944	2	106283	80.00
20944	3	103454	158.00
20944	4	101557	134.00
20944	5	103605	158.00
20944	6	106313	119.00
20944	7	107009	118.00
20944	8	106488	178.00
20944	9	105088	138.00
20945	1	103139	141.50
20945	2	107391	184.00
20945	3	100934	131.00
20945	4	103235	114.00
20945	5	102312	143.00
20945	6	104832	92.00
20945	7	101528	71.00
20946	1	105644	162.00
20946	2	104789	104.00
20946	3	100763	140.00
20946	4	107086	166.00
20946	5	107757	54.00
20946	6	105327	133.00
20946	7	104086	149.00
20946	8	104346	27.00
20946	9	100805	116.50
20946	10	106552	57.00
20946	11	107977	157.50
20946	12	100862	129.00
20946	13	107938	86.00
20947	1	105175	81.00
20947	2	107153	38.00
20947	3	103555	134.00
20947	4	107363	108.00
20947	5	104383	134.00
20947	6	104955	51.00
20947	7	103404	77.00
20947	8	104274	128.00
20948	1	106507	150.00
20948	2	102682	134.00
20948	3	103871	126.00
20948	4	105989	124.00
20948	5	102082	120.00
20948	6	105280	100.50
20948	7	102362	130.00
20948	8	100786	80.00
20948	9	101446	136.00
20948	10	104252	158.00
20948	11	101486	110.00
20948	12	100668	157.50
20948	13	107463	185.00
20948	14	107799	124.00
20948	15	100748	118.00
20948	16	103353	120.00
20948	17	106775	55.00
20948	18	101073	166.00
20949	1	106083	89.00
20949	2	107174	112.00
20949	3	108093	178.00
20949	4	102953	108.00
20949	5	101151	37.50
20949	6	100643	121.50
20949	7	105045	54.00
20949	8	106667	124.00
20949	9	103470	146.00
20949	10	108331	138.00
20949	11	105859	196.00
20949	12	104558	148.00
20949	13	104670	138.00
20949	14	101897	98.00
20949	15	106919	54.00
20949	16	106166	170.00
20949	17	107295	133.50
20949	18	102500	95.00
20949	19	106244	172.00
20949	20	100466	122.00
20949	21	106411	144.00
20950	1	104019	111.50
20950	2	104485	81.00
20950	3	103530	42.00
20950	4	102642	21.00
20950	5	102500	37.00
20951	1	100549	124.00
20951	2	104070	113.50
20951	3	107761	84.00
20951	4	105776	136.00
20951	5	101510	166.00
20951	6	104091	150.00
20951	7	100897	138.00
20951	8	101838	34.00
20951	9	105029	112.00
20951	10	105265	162.00
20951	11	102950	114.00
20951	12	107499	152.00
20951	13	103503	119.50
20951	14	101548	140.00
20951	15	101886	94.00
20951	16	106659	146.00
20951	17	105438	122.00
20951	18	100478	180.00
20951	19	100514	156.00
20951	20	103272	26.00
20951	21	108298	110.00
20951	22	105458	129.50
20951	23	103973	136.00
20951	24	105286	103.00
20951	25	103404	45.00
20951	26	100475	154.00
20951	27	100953	132.00
20951	28	102964	112.00
20952	1	106105	133.50
20952	2	104523	129.50
20952	3	102133	129.50
20952	4	100604	54.00
20953	1	107680	145.50
20953	2	102160	112.50
20953	3	107041	126.00
20953	4	101346	168.50
20953	5	103122	108.00
20953	6	107107	96.00
20953	7	104683	150.00
20954	1	102612	126.00
20954	2	104438	142.00
20954	3	103115	134.00
20954	4	106578	118.00
20954	5	103881	118.00
20954	6	101579	132.00
20954	7	103530	148.00
20954	8	107037	138.00
20954	9	108188	98.00
20954	10	105939	110.00
20954	11	104230	149.00
20954	12	107838	32.00
20954	13	102536	132.00
20954	14	102192	171.00
20954	15	101528	79.00
20954	16	100992	106.00
20954	17	101032	140.00
20955	1	106431	128.00
20955	2	106378	146.00
20955	3	105243	108.00
20955	4	107709	182.00
20955	5	102770	154.00
20955	6	106806	90.00
20955	7	105604	130.00
20955	8	108389	182.00
20955	9	103147	75.00
20955	10	101131	120.00
20956	1	106083	25.00
20956	2	106362	157.00
20956	3	106552	77.00
20957	1	104975	118.00
20957	2	107881	116.00
20957	3	102749	52.00
20957	4	108244	140.00
20957	5	108287	136.00
20957	6	104567	45.00
20957	7	106683	128.00
20958	1	103298	78.50
20958	2	101218	66.00
20958	3	102800	134.00
20959	1	106750	121.00
20959	2	102098	64.00
20959	3	107972	91.50
20959	4	104410	154.50
20959	5	106283	36.00
20959	6	107138	132.00
20959	7	108085	163.50
20960	1	102098	104.00
20960	2	101182	96.00
20960	3	107267	84.00
20960	4	104410	108.50
20960	5	101784	120.00
20960	6	105393	120.00
20960	7	105476	57.50
20961	1	104453	39.00
20961	2	108613	142.00
20961	3	107314	50.00
20961	4	103881	44.00
20961	5	102642	91.00
20961	6	101387	96.00
20961	7	101780	111.00
20962	1	101712	150.00
20962	2	108367	114.00
20962	3	105747	90.00
20962	4	101659	104.00
20962	5	108007	74.00
20962	6	102203	77.50
20962	7	107893	106.00
20962	8	101015	84.00
20962	9	102441	58.50
20962	10	101603	102.00
20962	11	104336	116.00
20962	12	102837	98.00
20962	13	106192	114.00
20962	14	101663	61.00
20962	15	101285	96.00
20962	16	103940	92.00
20962	17	106538	81.00
20962	18	102706	110.00
20962	19	104882	124.00
20962	20	101423	52.00
20962	21	101100	124.00
20963	1	104019	106.00
20963	2	104499	77.00
20963	3	101780	39.50
20963	4	105544	74.00
20964	1	102098	96.00
20964	2	101182	96.00
20964	3	107267	84.00
20964	4	104410	108.50
20964	5	101784	124.00
20964	6	105393	120.00
20964	7	105476	65.50
20965	1	108346	124.00
20965	2	104474	68.00
20965	3	101796	108.00
20965	4	103017	55.00
20965	5	101653	94.00
20965	6	102803	144.00
20965	7	104829	176.00
20965	8	105707	30.00
20965	9	104757	135.50
20965	10	106552	46.00
20965	11	101490	119.00
20966	1	106431	51.00
20966	2	105209	104.50
20966	3	104920	139.50
20966	4	106223	86.00
20966	5	105685	46.00
20966	6	106726	74.00
20966	7	106962	118.50
20966	8	106262	118.50
20966	9	101838	122.00
20966	10	107918	92.00
20966	11	102991	138.00
20966	12	105615	120.00
20966	13	106028	103.00
20966	14	107076	86.00
20966	15	107856	90.50
20966	16	104995	119.00
20966	17	108484	95.00
20966	18	105949	94.00
20966	19	107824	150.00
20966	20	108164	102.00
20966	21	105509	55.00
20966	22	103147	116.00
20967	1	108413	130.00
20967	2	104643	144.50
20967	3	103038	25.00
20967	4	102026	102.00
20967	5	102441	45.00
20967	6	105420	112.00
20967	7	107661	104.00
20967	8	108133	116.00
20967	9	101663	45.00
20967	10	104034	130.00
20967	11	101423	46.50
20967	12	107740	116.00
20968	1	106750	113.00
20968	2	107972	101.00
20968	3	104410	65.00
20968	4	107138	98.50
20968	5	108085	147.00
20969	1	102612	34.00
20969	2	104438	110.50
20969	3	103115	94.50
20969	4	106578	112.00
20969	5	103881	61.00
20969	6	101579	45.00
20969	7	103530	156.00
20969	8	107037	116.00
20969	9	108708	70.50
20969	10	108188	113.50
20969	11	105939	97.00
20969	12	102642	23.50
20969	13	104230	120.00
20969	14	107977	79.00
20969	15	102536	124.00
20969	16	102192	144.00
20969	17	101528	93.00
20969	18	100992	117.00
20969	19	101032	102.00
20970	1	106431	51.00
20970	2	105209	94.50
20970	3	104920	139.50
20970	4	106223	86.00
20970	5	105685	54.00
20970	6	106726	74.00
20970	7	106962	118.50
20970	8	106262	118.50
20970	9	101838	122.00
20970	10	107918	92.00
20970	11	102991	138.00
20970	12	105615	120.00
20970	13	106028	103.00
20970	14	107076	86.00
20970	15	107856	82.50
20970	16	104995	119.00
20970	17	108484	95.00
20970	18	105949	94.00
20970	19	107824	150.00
20970	20	108164	102.00
20970	21	105509	55.00
20970	22	103147	116.00
20971	1	106362	176.00
20971	2	106667	18.00
20972	1	105566	154.00
20972	2	106428	98.50
20972	3	107419	138.00
20972	4	101374	124.00
20972	5	105064	110.00
20972	6	101670	92.00
20972	7	102325	116.00
20972	8	105304	98.00
20972	9	104195	114.00
20972	10	102234	88.00
20972	11	108071	98.50
20972	12	108480	158.00
20972	13	107444	162.00
20972	14	105533	115.00
20972	15	105814	96.00
20972	16	103218	104.00
20973	1	106886	115.00
20973	2	101218	108.00
20973	3	103396	94.00
20973	4	103314	154.00
20974	1	100576	111.00
20974	2	106145	47.00
20974	3	107325	95.00
20974	4	108254	162.00
20974	5	103643	90.00
20974	6	105166	60.00
20974	7	107206	114.00
20974	8	106715	104.00
20974	9	106672	72.50
20974	10	107838	111.00
20975	1	102541	112.00
20975	2	104453	45.00
20975	3	106123	102.50
20975	4	105125	114.00
20975	5	106953	155.00
20975	6	100572	92.00
20975	7	103194	114.00
20975	8	103810	61.00
20975	9	103582	143.50
20975	10	101938	140.00
20975	11	104871	128.00
20975	12	105147	159.50
20976	1	106726	36.00
20976	2	106105	88.00
20976	3	106591	34.50
20976	4	100478	52.00
20976	5	104523	71.00
20976	6	102133	122.00
20976	7	100604	120.00
20977	1	108592	94.00
20977	2	103038	97.00
20977	3	103180	118.00
20977	4	100691	58.00
20977	5	108512	66.00
20977	6	106738	71.50
20977	7	102516	121.50
20977	8	103780	118.00
20977	9	107050	81.50
20977	10	106298	134.00
20977	11	107228	118.00
20977	12	106834	107.00
20977	13	106875	102.00
20977	14	104955	113.00
20978	1	106431	37.00
20978	2	106378	110.00
20978	3	105243	114.00
20978	4	107709	56.00
20978	5	101391	58.00
20978	6	102770	112.00
20978	7	106806	147.00
20978	8	105604	102.00
20978	9	108389	146.00
20978	10	104523	35.00
20978	11	101131	126.50
20979	1	106145	37.00
20979	2	102749	118.00
20979	3	103478	110.00
20979	4	102711	134.00
20979	5	101314	100.00
20979	6	102382	134.00
20979	7	106046	168.00
20979	8	108044	157.50
20979	9	105707	80.00
20979	10	100698	114.50
20979	11	106629	115.00
20980	1	106507	115.50
20980	2	102682	122.00
20980	3	103871	68.00
20980	4	105989	96.00
20980	5	102082	132.00
20980	6	105280	104.50
20980	7	102362	110.00
20980	8	100786	86.00
20980	9	101446	61.00
20980	10	104252	156.00
20980	11	101486	102.00
20980	12	106990	28.00
20980	13	100668	125.50
20980	14	107463	158.00
20980	15	108635	127.50
20980	16	107799	114.00
20980	17	100748	57.00
20980	18	103353	124.00
20980	19	106775	102.00
20980	20	101073	116.00
20981	1	106145	37.00
20981	2	102749	118.00
20981	3	103478	100.00
20981	4	102711	134.00
20981	5	101314	100.00
20981	6	102382	134.00
20981	7	106046	168.00
20981	8	108044	147.50
20981	9	105707	80.00
20981	10	100698	114.50
20981	11	106629	105.00
20982	1	105175	100.00
20982	2	107709	84.00
20982	3	103382	102.00
20982	4	103555	86.50
20982	5	107363	100.00
20982	6	101432	146.00
20982	7	104383	122.00
20982	8	103404	55.00
20982	9	104274	97.00
20983	1	103298	94.00
20983	2	105859	85.00
20983	3	102800	58.00
20984	1	104975	98.00
20984	2	107881	124.00
20984	3	101670	70.00
20984	4	108244	124.00
20984	5	104567	110.00
20984	6	106683	47.00
20985	1	102160	116.00
20985	2	107041	104.00
20985	3	101346	150.00
20985	4	103122	100.00
20985	5	101579	53.00
20985	6	107107	98.00
20985	7	104683	102.00
20985	8	100748	57.00
20986	1	105834	126.00
20986	2	103773	114.00
20986	3	106283	114.50
20986	4	108672	80.00
20986	5	103454	124.00
20986	6	101557	106.00
20986	7	103605	155.00
20986	8	106313	100.00
20986	9	107009	122.50
20986	10	106488	146.00
20986	11	105088	84.50
20987	1	103084	124.00
20987	2	102054	73.00
20987	3	107536	89.00
20987	4	104714	96.00
20987	5	102402	121.00
20987	6	104731	154.00
20987	7	104485	160.50
20987	8	108121	32.00
20987	9	101618	137.00
20987	10	104320	110.00
20987	11	105372	108.00
20987	12	103810	45.00
20987	13	106289	98.00
20987	14	108438	54.00
20987	15	106919	152.00
20987	16	102577	105.50
20987	17	102001	84.00
20987	18	101971	98.00
20987	19	108206	96.00
20988	1	104157	94.00
20988	2	103871	44.50
20988	3	101173	90.00
20988	4	107314	63.00
20988	5	103047	154.00
20988	6	103748	44.00
20988	7	102234	62.00
20988	8	105352	120.00
20988	9	107869	57.00
20988	10	103443	112.00
20988	11	106323	88.00
20988	12	104708	98.00
20988	13	102909	90.00
20988	14	103417	104.00
20988	15	104054	108.00
20988	16	105544	42.00
20988	17	100709	148.00
20988	18	100546	120.00
20988	19	106608	112.50
20988	20	108405	120.00
20989	1	103139	118.00
20989	2	107391	152.50
20989	3	100934	90.00
20989	4	103235	109.00
20989	5	102312	124.00
20989	6	107869	34.50
20989	7	104832	96.00
20990	1	107623	167.00
20990	2	104130	138.00
20990	3	104289	81.00
20990	4	103748	71.00
20990	5	106456	146.00
20990	6	106683	47.00
20990	7	106294	132.00
20990	8	102216	110.00
20990	9	101749	117.50
20991	1	100549	110.00
20991	2	104070	134.00
20991	3	107761	112.50
20991	4	105776	85.00
20991	5	101510	155.50
20991	6	104091	123.00
20991	7	106587	36.00
20991	8	100897	122.00
20991	9	105029	110.00
20991	10	105265	148.00
20991	11	102950	115.50
20991	12	107499	131.00
20991	13	103503	96.50
20991	14	101886	80.50
20991	15	106659	88.00
20991	16	105438	118.00
20991	17	100478	106.00
20991	18	108689	86.00
20991	19	100514	107.00
20991	20	108298	122.00
20991	21	105458	120.00
20991	22	103973	118.00
20991	23	105286	108.00
20991	24	103404	55.00
20991	25	105509	27.00
20991	26	100475	164.00
20991	27	100953	81.00
20991	28	102964	110.00
20992	1	100549	110.00
20992	2	104070	134.00
20992	3	107761	112.50
20992	4	105776	85.00
20992	5	101510	155.50
20992	6	104091	123.00
20992	7	106587	36.00
20992	8	100897	112.00
20992	9	105029	110.00
20992	10	105265	148.00
20992	11	102950	115.50
20992	12	107499	131.00
20992	13	103503	96.50
20992	14	101886	80.50
20992	15	106659	88.00
20992	16	105438	118.00
20992	17	100478	106.00
20992	18	108689	86.00
20992	19	100514	107.00
20992	20	108298	122.00
20992	21	105458	120.00
20992	22	103973	108.00
20992	23	105286	116.00
20992	24	103404	55.00
20992	25	105509	27.00
20992	26	100475	164.00
20992	27	100953	81.00
20992	28	102964	110.00
20993	1	105644	152.00
20993	2	104789	66.00
20993	3	100763	119.00
20993	4	107086	144.00
20993	5	107757	88.50
20993	6	105327	118.00
20993	7	101830	105.50
20993	8	104086	122.00
20993	9	100805	98.50
20993	10	106552	69.00
20993	11	107977	81.00
20993	12	100862	122.00
20993	13	107938	112.00
20994	1	106083	119.50
20994	2	107174	102.50
20994	3	108093	147.50
20994	4	102953	96.00
20994	5	101151	92.00
20994	6	103017	39.00
20994	7	100643	103.00
20994	8	106667	62.00
20994	9	101446	40.50
20994	10	103470	104.50
20994	11	108331	112.00
20994	12	105859	81.00
20994	13	104558	102.00
20994	14	104670	112.00
20994	15	101897	104.00
20994	16	106166	156.50
20994	17	107554	110.00
20994	18	107295	81.50
20994	19	102500	116.00
20994	20	106244	153.50
20994	21	100466	126.00
20994	22	106411	120.00
20995	1	105393	76.00
20995	2	105188	70.00
20995	3	105476	123.00
20996	1	100549	130.00
20996	2	108413	27.00
20996	3	104070	116.00
20996	4	105776	126.00
20996	5	101510	137.50
20996	6	106587	44.00
20996	7	100897	94.00
20996	8	100444	28.00
20996	9	105029	134.50
20996	10	105265	145.00
20996	11	102950	76.00
20996	12	107499	120.00
20996	13	103503	122.00
20996	14	101548	62.00
20996	15	101886	136.00
20996	16	105604	57.00
20996	17	105438	108.00
20996	18	100478	161.00
20996	19	108689	45.00
20996	20	100514	120.00
20996	21	103272	83.50
20996	22	108298	116.00
20996	23	105458	117.50
20996	24	103973	60.00
20996	25	105286	108.50
20996	26	100475	150.00
20996	27	100953	124.00
20996	28	102964	74.00
20997	1	106507	106.00
20997	2	102682	116.00
20997	3	103871	94.00
20997	4	105989	118.00
20997	5	106123	47.00
20997	6	102082	100.00
20997	7	105280	114.50
20997	8	102362	104.00
20997	9	103478	55.00
20997	10	100786	88.50
20997	11	101446	97.50
20997	12	104252	150.00
20997	13	101486	87.00
20997	14	108534	48.00
20997	15	106990	94.00
20997	16	100668	110.00
20997	17	107463	180.00
20997	18	108635	154.00
20997	19	107799	92.00
20997	20	100748	89.00
20997	21	103353	101.00
20997	22	106775	49.00
20997	23	101073	102.00
20998	1	106431	86.00
20998	2	106378	103.00
20998	3	105243	108.00
20998	4	107709	164.00
20998	5	102770	99.00
20998	6	108722	94.00
20998	7	106806	150.00
20998	8	105604	59.00
20998	9	108689	65.00
20998	10	108389	170.00
20998	11	101131	48.00
20999	1	102541	104.00
20999	2	106123	85.00
20999	3	108789	70.00
20999	4	101173	42.00
20999	5	105125	48.00
20999	6	106953	158.00
20999	7	100572	128.00
20999	8	103194	110.00
20999	9	103582	157.00
20999	10	101938	92.00
20999	11	104871	72.00
20999	12	105147	159.50
21000	1	104920	70.00
21000	2	106223	85.00
21000	3	105685	94.00
21000	4	106726	98.00
21000	5	106962	114.00
21000	6	101838	108.50
21000	7	101603	26.00
21000	8	107918	100.00
21000	9	102991	154.00
21000	10	103382	29.50
21000	11	105615	108.00
21000	12	105923	70.00
21000	13	107076	110.00
21000	14	107856	120.00
21000	15	104995	108.00
21000	16	108484	109.00
21000	17	105949	110.00
21000	18	103815	150.00
21000	19	107824	108.00
21000	20	103973	73.00
21000	21	103920	116.00
21000	22	108164	122.00
21000	23	102291	102.00
21000	24	103147	102.00
21001	1	104975	118.00
21001	2	107881	106.00
21001	3	108613	43.00
21001	4	108244	130.00
21001	5	108287	116.00
21001	6	101486	23.00
21001	7	104567	76.50
21001	8	106683	102.00
21002	1	104453	118.00
21002	2	108613	51.00
21002	3	105064	27.00
21002	4	108708	44.00
21002	5	102642	107.00
21002	6	101387	112.00
21002	7	101780	156.00
21003	1	103084	120.00
21003	2	102054	108.00
21003	3	107536	64.00
21003	4	104714	128.00
21003	5	102402	117.50
21003	6	104731	142.00
21003	7	104485	140.00
21003	8	106667	61.00
21003	9	108121	128.00
21003	10	101618	156.00
21003	11	104320	118.00
21003	12	105372	96.00
21003	13	104584	56.50
21003	14	106289	136.00
21003	15	108438	84.00
21003	16	106919	148.00
21003	17	102577	106.00
21003	18	102001	174.00
21003	19	101971	104.00
21003	20	108206	98.00
21004	1	101712	163.00
21004	2	108367	96.50
21004	3	108007	92.00
21004	4	102203	122.00
21004	5	104920	32.00
21004	6	101015	106.00
21004	7	101603	72.00
21004	8	104336	111.00
21004	9	102837	47.00
21004	10	101285	155.50
21004	11	103940	86.00
21004	12	106538	116.00
21004	13	102706	40.00
21004	14	104882	134.00
21004	15	101423	108.00
21004	16	101100	100.00
21005	1	104157	84.00
21005	2	101173	82.00
21005	3	107314	122.50
21005	4	103047	146.00
21005	5	105352	102.00
21005	6	107869	140.00
21005	7	103443	102.00
21005	8	106323	80.00
21005	9	104708	100.00
21005	10	102909	71.00
21005	11	103417	86.00
21005	12	104054	104.00
21005	13	105544	105.00
21005	14	100709	120.00
21005	15	100546	138.00
21005	16	106608	112.00
21005	17	103841	130.00
21005	18	108405	134.00
21005	19	108822	75.00
21006	1	107135	20.00
21006	2	106105	74.00
21006	3	106591	26.00
21006	4	104523	49.00
21006	5	102133	89.50
21006	6	100604	103.00
21007	1	103298	118.00
21007	2	102909	61.00
21007	3	103670	128.00
21008	1	106083	112.00
21008	2	107174	118.00
21008	3	108093	134.00
21008	4	102953	75.00
21008	5	101151	83.50
21008	6	100643	134.00
21008	7	106667	53.00
21008	8	103470	135.50
21008	9	108331	112.00
21008	10	105859	162.00
21008	11	104558	120.00
21008	12	104670	116.00
21008	13	101897	96.00
21008	14	106166	150.00
21008	15	100748	31.00
21008	16	107554	112.00
21008	17	107295	94.00
21008	18	102500	94.00
21008	19	106244	167.50
21008	20	100466	108.00
21008	21	106411	110.00
21009	1	100576	110.00
21009	2	108254	148.50
21009	3	108759	93.00
21009	4	103643	63.00
21009	5	105166	104.50
21009	6	107206	96.00
21009	7	106715	103.50
21009	8	101883	106.00
21009	9	106672	116.00
21009	10	107838	102.00
21010	1	108592	113.00
21010	2	103038	118.00
21010	3	106587	76.00
21010	4	103180	134.00
21010	5	100691	59.50
21010	6	108512	35.00
21010	7	101871	114.00
21010	8	106738	94.00
21010	9	102516	126.00
21010	10	106298	136.00
21010	11	107228	130.00
21010	12	106834	106.00
21010	13	106875	111.50
21010	14	104955	148.00
21010	15	101131	54.00
21011	1	106750	106.00
21011	2	107972	112.00
21011	3	104410	170.00
21011	4	107138	124.50
21011	5	108085	156.00
21011	6	105393	36.00
21011	7	103605	60.00
21012	1	105644	56.00
21012	2	104789	130.00
21012	3	100763	92.00
21012	4	105886	111.50
21012	5	107086	130.00
21012	6	107757	106.50
21012	7	105327	76.00
21012	8	104086	128.00
21012	9	104346	86.50
21012	10	100805	90.00
21012	11	106552	115.50
21012	12	107977	158.00
21012	13	100862	124.00
21012	14	107938	102.00
21013	1	102612	48.50
21013	2	104438	120.50
21013	3	103115	120.00
21013	4	106578	120.00
21013	5	101314	25.50
21013	6	103881	34.00
21013	7	101579	116.00
21013	8	103530	154.00
21013	9	107037	118.00
21013	10	108708	64.00
21013	11	108188	88.00
21013	12	104230	138.50
21013	13	102536	106.00
21013	14	102192	168.00
21013	15	100992	52.00
21013	16	101032	100.00
21014	1	104749	112.00
21014	2	108413	77.00
21014	3	104643	152.00
21014	4	102026	107.50
21014	5	102441	122.00
21014	6	105420	103.00
21014	7	107661	99.50
21014	8	108133	124.00
21014	9	101663	92.00
21014	10	104523	68.00
21014	11	104034	115.50
21014	12	107740	120.00
21015	1	108346	114.50
21015	2	104474	100.00
21015	3	101796	110.00
21015	4	103017	96.50
21015	5	101653	112.00
21015	6	102803	162.00
21015	7	104829	168.00
21015	8	104757	114.50
21015	9	106516	76.00
21015	10	101490	122.00
21016	1	104019	112.00
21016	2	105125	64.00
21016	3	104499	134.00
21017	1	101259	76.00
21017	2	106145	62.00
21017	3	102749	110.00
21017	4	103478	59.00
21017	5	102711	128.00
21017	6	101314	72.00
21017	7	102382	97.50
21017	8	106046	146.00
21017	9	108044	164.00
21017	10	105707	116.00
21017	11	100698	112.00
21017	12	106629	114.00
21018	1	107623	146.00
21018	2	104130	160.00
21018	3	104289	47.50
21018	4	103748	76.00
21018	5	106456	144.00
21018	6	106294	114.00
21018	7	102216	108.00
21018	8	101749	130.00
21018	9	108822	31.00
21019	1	105175	132.00
21019	2	107153	74.00
21019	3	107135	12.00
21019	4	108512	54.50
21019	5	100444	16.00
21019	6	102837	80.00
21019	7	103382	96.00
21019	8	103555	102.50
21019	9	107363	108.00
21019	10	101432	116.00
21019	11	104383	120.00
21019	12	107589	70.00
21019	13	102964	32.00
21019	14	104274	114.00
21020	1	107086	34.00
21020	2	103748	19.50
21020	3	106886	116.00
21020	4	101218	132.00
21020	5	103396	92.00
21020	6	103314	154.00
21021	1	106362	157.00
21021	2	106775	51.00
21022	1	105566	132.00
21022	2	106428	112.00
21022	3	107419	148.00
21022	4	101374	110.00
21022	5	105064	87.00
21022	6	101670	164.50
21022	7	102325	102.00
21022	8	105304	106.00
21022	9	104195	124.50
21022	10	102234	155.50
21022	11	108438	31.50
21022	12	108480	160.00
21022	13	107444	174.00
21022	14	105533	117.50
21022	15	105814	128.00
21022	16	104871	26.00
21022	17	103218	92.00
21023	1	106145	40.00
21023	2	107680	110.00
21023	3	102160	128.00
21023	4	107041	108.00
21023	5	101346	156.00
21023	6	103122	110.50
21023	7	107107	118.00
21024	1	105834	122.00
21024	2	103984	111.00
21024	3	103773	112.50
21024	4	106283	100.00
21024	5	108672	110.00
21024	6	103454	124.00
21024	7	101557	88.00
21024	8	103605	106.00
21024	9	106313	112.00
21024	10	107009	118.50
21024	11	106488	135.00
21024	12	105088	56.00
21025	1	105644	90.50
21025	2	103139	92.00
21025	3	107391	167.00
21025	4	100934	124.00
21025	5	103881	50.00
21025	6	103235	163.00
21025	7	102312	114.00
21025	8	104832	72.50
21026	1	104019	93.50
21026	2	104499	130.00
21027	1	102612	74.00
21027	2	102749	36.00
21027	3	104438	124.00
21027	4	103115	68.00
21027	5	106578	117.50
21027	6	103881	76.00
21027	7	101579	128.00
21027	8	103530	144.00
21027	9	107037	61.00
21027	10	108708	105.50
21027	11	108188	52.50
21027	12	104230	114.00
21027	13	102536	114.50
21027	14	102192	158.00
21027	15	100992	90.00
21027	16	101032	103.50
21028	1	104453	124.00
21028	2	103871	35.00
21028	3	108613	83.00
21028	4	102642	86.00
21028	5	101387	118.00
21028	6	101780	162.00
21029	1	106750	114.00
21029	2	107972	113.00
21029	3	104410	169.00
21029	4	107138	124.00
21029	5	108085	170.00
21029	6	106313	27.00
21030	1	103047	56.50
21030	2	107041	45.00
21030	3	106886	120.00
21030	4	101218	92.00
21030	5	103396	124.00
21030	6	103314	167.00
21031	1	108367	26.00
21031	2	108007	28.50
21031	3	105209	38.00
21031	4	106223	116.00
21031	5	105685	119.00
21031	6	106726	114.00
21031	7	106962	112.00
21031	8	106262	120.50
21031	9	101838	106.00
21031	10	107918	90.00
21031	11	102991	152.00
21031	12	105615	90.00
21031	13	105923	153.50
21031	14	106028	150.00
21031	15	108209	34.00
21031	16	107856	82.50
21031	17	104995	110.00
21031	18	108484	102.00
21031	19	105949	105.00
21031	20	103815	126.00
21031	21	108456	90.00
21031	22	108868	46.00
21031	23	107824	112.00
21031	24	103920	100.00
21031	25	108164	117.50
21031	26	105509	126.00
21031	27	102291	73.00
21031	28	103147	122.50
21032	1	101659	40.00
21032	2	101871	43.00
21032	3	108133	43.00
21032	4	106105	72.00
21032	5	106591	126.00
21032	6	104523	110.00
21032	7	102133	115.50
21032	8	100604	94.00
21033	1	108346	98.00
21033	2	104474	94.00
21033	3	101796	104.00
21033	4	103017	87.00
21033	5	101653	111.50
21033	6	102803	156.00
21033	7	104829	160.00
21033	8	104757	131.00
21033	9	101490	136.00
21034	1	107623	170.50
21034	2	103139	62.00
21034	3	107536	26.00
21034	4	104130	150.00
21034	5	104289	90.00
21034	6	101486	67.00
21034	7	103748	106.00
21034	8	106456	142.50
21034	9	106294	103.00
21034	10	102216	120.00
21034	11	101749	120.00
21035	1	102098	134.00
21035	2	101182	55.00
21035	3	105393	114.50
21035	4	105476	67.00
21036	1	108592	108.00
21036	2	103038	120.00
21036	3	103180	70.00
21036	4	100691	100.00
21036	5	108512	106.00
21036	6	101871	25.00
21036	7	106738	104.00
21036	8	102516	118.00
21036	9	103780	106.00
21036	10	107050	28.00
21036	11	101285	32.00
21036	12	106298	146.00
21036	13	107228	117.00
21036	14	108868	56.00
21036	15	106834	112.00
21036	16	106875	128.00
21036	17	104955	95.00
21037	1	105834	136.00
21037	2	103984	78.00
21037	3	103773	110.00
21037	4	101182	57.00
21037	5	106283	124.50
21037	6	108672	128.00
21037	7	103454	117.50
21037	8	104984	27.50
21037	9	101557	113.50
21037	10	103605	156.00
21037	11	106313	77.00
21037	12	107009	108.00
21037	13	106488	154.00
21037	14	105476	38.00
21037	15	105088	85.00
21038	1	104157	174.00
21038	2	108613	36.50
21038	3	101173	106.00
21038	4	108244	40.00
21038	5	107314	110.00
21038	6	103047	96.00
21038	7	108875	80.00
21038	8	105352	120.00
21038	9	107869	134.00
21038	10	106323	111.50
21038	11	104708	86.00
21038	12	102909	84.00
21038	13	103417	108.00
21038	14	104054	132.00
21038	15	105544	134.00
21038	16	100709	118.00
21038	17	100546	170.00
21038	18	106608	120.00
21038	19	103841	110.00
21038	20	108405	116.00
21038	21	108822	156.00
21039	1	105566	99.00
21039	2	106428	128.00
21039	3	101374	119.50
21039	4	105064	120.00
21039	5	102402	68.00
21039	6	101670	176.00
21039	7	102325	86.50
21039	8	105304	110.00
21039	9	104195	131.00
21039	10	105327	37.00
21039	11	103194	33.00
21039	12	102234	154.00
21039	13	108071	151.50
21039	14	108480	164.00
21039	15	107444	160.00
21039	16	105533	68.00
21039	17	105814	86.00
21039	18	103218	99.50
21040	1	100549	104.00
21040	2	104070	112.00
21040	3	105776	111.00
21040	4	101510	156.00
21040	5	104091	123.50
21040	6	106587	50.00
21040	7	100897	111.00
21040	8	105029	136.00
21040	9	105265	70.00
21040	10	102950	102.00
21040	11	107499	124.00
21040	12	103503	112.00
21040	13	101548	84.00
21040	14	106659	124.50
21040	15	105438	104.00
21040	16	100478	158.00
21040	17	108689	121.50
21040	18	100514	110.00
21040	19	103272	37.50
21040	20	108298	58.00
21040	21	105458	131.00
21040	22	103973	112.00
21040	23	105286	80.00
21040	24	103404	106.00
21040	25	100475	167.50
21040	26	102964	119.00
21041	1	106431	98.00
21041	2	106378	125.50
21041	3	105243	56.00
21041	4	107709	164.00
21041	5	102770	94.00
21041	6	108722	125.00
21041	7	106806	157.50
21041	8	108888	107.00
21041	9	105604	125.00
21041	10	108389	146.00
21041	11	101131	118.00
21042	1	102541	74.00
21042	2	106145	84.00
21042	3	106123	136.00
21042	4	108789	134.00
21042	5	105125	111.00
21042	6	106953	150.00
21042	7	100572	106.50
21042	8	103194	79.00
21042	9	103582	180.00
21042	10	101938	108.00
21042	11	104871	128.00
21042	12	105147	168.00
21043	1	102541	74.00
21043	2	106145	84.00
21043	3	106123	136.00
21043	4	108789	134.00
21043	5	105125	119.00
21043	6	106953	150.00
21043	7	100572	106.50
21043	8	103194	87.00
21043	9	103582	180.00
21043	10	101938	108.00
21043	11	104871	128.00
21043	12	105147	168.00
21044	1	101712	163.00
21044	2	108367	80.00
21044	3	101659	64.00
21044	4	108007	89.00
21044	5	102203	179.00
21044	6	107893	84.00
21044	7	101015	134.00
21044	8	101603	124.50
21044	9	104336	118.00
21044	10	102837	112.50
21044	11	106192	129.50
21044	12	107050	16.50
21044	13	101285	88.00
21044	14	103940	69.00
21044	15	104034	45.00
21044	16	101423	102.00
21044	17	101100	96.50
21045	1	103084	64.00
21045	2	107680	92.00
21045	3	102160	100.00
21045	4	107041	69.00
21045	5	101346	170.00
21045	6	103122	118.00
21045	7	107107	102.00
21045	8	104683	107.50
21046	1	103298	120.00
21047	1	105644	156.50
21047	2	104789	104.00
21047	3	105886	102.00
21047	4	107086	158.00
21047	5	107757	101.00
21047	6	105327	65.00
21047	7	101830	92.00
21047	8	104086	119.50
21047	9	100805	92.00
21047	10	106552	127.50
21047	11	107977	160.00
21047	12	106629	57.00
21047	13	100862	100.00
21047	14	107938	112.00
21048	1	103084	44.00
21048	2	102541	62.00
21048	3	102054	82.00
21048	4	107536	70.00
21048	5	104714	118.00
21048	6	102402	52.00
21048	7	104731	159.50
21048	8	104485	158.00
21048	9	108121	128.00
21048	10	102469	30.00
21048	11	101618	164.00
21048	12	104320	136.00
21048	13	105372	116.00
21048	14	104584	136.00
21048	15	103810	96.00
21048	16	106289	110.00
21048	17	108438	110.00
21048	18	106919	123.00
21048	19	102577	106.00
21048	20	102001	97.00
21048	21	101971	102.00
21048	22	108206	124.00
21048	23	100466	31.00
21049	1	101259	96.00
21049	2	106145	72.00
21049	3	102749	46.00
21049	4	103478	80.00
21049	5	102711	88.00
21049	6	101314	107.50
21049	7	102382	135.50
21049	8	106046	170.00
21049	9	106990	22.00
21049	10	108044	160.50
21049	11	105707	100.00
21049	12	100698	132.00
21049	13	106629	94.00
21049	14	106411	66.00
21050	1	103139	50.00
21050	2	107391	166.00
21050	3	100934	133.00
21050	4	103235	149.00
21050	5	102312	124.00
21050	6	104832	102.00
21051	1	105175	104.00
21051	2	107153	24.00
21051	3	103180	46.50
21051	4	103382	109.50
21051	5	103555	118.00
21051	6	107363	118.50
21051	7	101432	106.00
21051	8	104383	104.00
21051	9	107589	120.00
21051	10	105286	32.00
21051	11	104274	118.00
21052	1	106507	108.00
21052	2	102682	93.00
21052	3	103871	43.00
21052	4	105989	122.00
21052	5	102082	130.50
21052	6	105280	92.00
21052	7	102362	126.00
21052	8	100786	60.00
21052	9	101446	118.00
21052	10	104252	172.50
21052	11	101486	79.00
21052	12	108534	75.50
21052	13	106990	22.00
21052	14	100668	92.00
21052	15	107463	168.00
21052	16	108635	172.00
21052	17	107799	111.50
21052	18	100748	124.00
21052	19	103353	120.50
21052	20	106775	130.00
21052	21	101073	132.00
21053	1	100576	118.00
21053	2	107325	136.00
21053	3	108254	150.00
21053	4	108759	130.50
21053	5	103643	166.00
21053	6	105166	92.00
21053	7	106715	146.00
21053	8	107037	61.00
21053	9	106672	108.00
21053	10	107838	107.00
21054	1	106362	160.00
21054	2	103017	47.00
21054	3	103115	36.00
21054	4	105533	44.00
21055	1	105566	63.00
21055	2	107881	86.50
21055	3	108244	48.00
21055	4	108287	124.00
21055	5	104567	101.50
21055	6	106683	118.00
21055	7	102001	35.00
21056	1	106083	112.50
21056	2	107174	114.00
21056	3	108093	164.00
21056	4	102953	86.00
21056	5	101151	126.00
21056	6	100643	114.00
21056	7	106667	126.00
21056	8	103470	142.00
21056	9	108331	136.00
21056	10	105859	166.00
21056	11	104558	116.00
21056	12	104670	96.00
21056	13	101897	124.50
21056	14	108854	51.00
21056	15	106919	47.00
21056	16	106166	138.50
21056	17	107554	118.00
21056	18	107295	72.00
21056	19	102500	96.00
21056	20	106244	145.00
21056	21	100466	79.00
21056	22	106411	42.00
21057	1	108413	114.00
21057	2	104643	162.00
21057	3	106587	64.00
21057	4	102441	106.00
21057	5	105420	111.00
21057	6	107661	116.00
21057	7	108133	67.00
21057	8	105265	81.00
21057	9	101663	132.00
21057	10	108298	50.00
21057	11	104034	37.00
21057	12	107740	102.00
21057	13	102291	59.00
21058	1	108346	142.00
21058	2	104474	97.00
21058	3	101796	126.00
21058	4	103017	112.00
21058	5	101653	151.00
21058	6	102803	170.00
21058	7	104829	174.00
21058	8	106886	87.00
21058	9	104757	106.00
21058	10	108480	55.00
21058	11	102001	59.00
21058	12	101780	75.00
21058	13	106516	113.00
21058	14	101490	138.00
21058	15	104871	52.00
21059	1	101712	170.00
21059	2	108367	136.00
21059	3	105747	78.00
21059	4	101659	90.50
21059	5	108007	110.00
21059	6	104643	64.00
21059	7	102203	134.00
21059	8	101015	72.00
21059	9	101603	118.50
21059	10	104336	54.00
21059	11	102837	148.00
21059	12	106192	169.00
21059	13	101285	169.50
21059	14	106538	110.00
21059	15	106298	90.00
21059	16	104882	142.00
21059	17	101423	134.00
21059	18	101100	157.00
21059	19	100475	65.00
21060	1	106083	69.00
21060	2	107174	92.00
21060	3	108093	174.00
21060	4	102953	142.00
21060	5	101151	123.00
21060	6	100643	122.00
21060	7	106667	74.00
21060	8	103470	131.50
21060	9	108331	126.00
21060	10	105859	178.50
21060	11	104499	39.00
21060	12	104558	154.00
21060	13	104670	124.00
21060	14	101897	140.00
21060	15	108854	124.00
21060	16	106166	184.00
21060	17	107554	117.50
21060	18	107295	129.50
21060	19	105814	41.00
21060	20	102500	136.00
21060	21	106244	176.00
21060	22	100466	121.50
21060	23	106411	112.00
21061	1	103298	94.00
21062	1	103084	116.00
21062	2	102054	132.00
21062	3	107536	138.00
21062	4	104714	126.00
21062	5	102402	115.50
21062	6	104731	190.00
21062	7	104485	184.00
21062	8	106667	82.00
21062	9	101618	200.00
21062	10	104320	142.00
21062	11	105372	130.00
21062	12	104584	92.00
21062	13	106990	32.00
21062	14	103810	98.00
21062	15	106289	140.00
21062	16	108438	106.00
21062	17	106919	76.00
21062	18	102577	50.00
21062	19	102001	74.00
21062	20	108924	80.50
21062	21	101971	136.00
21062	22	108206	140.00
21063	1	100576	142.50
21063	2	107325	112.00
21063	3	108254	188.00
21063	4	108759	148.00
21063	5	103643	98.00
21063	6	105166	85.00
21063	7	107206	125.00
21063	8	106715	116.00
21063	9	101883	94.00
21063	10	106672	126.00
21063	11	107838	116.00
21063	12	100709	79.00
21063	13	103396	36.00
21064	1	105834	122.50
21064	2	103984	104.00
21064	3	103773	146.00
21064	4	106283	110.00
21064	5	108672	61.00
21064	6	103454	146.00
21064	7	101557	140.00
21064	8	103605	182.00
21064	9	106313	140.00
21064	10	107009	130.00
21064	11	106488	172.00
21064	12	105088	124.00
21065	1	108413	112.00
21065	2	104643	110.00
21065	3	102026	84.00
21065	4	102441	123.50
21065	5	105420	53.00
21065	6	107661	89.00
21065	7	108133	148.00
21065	8	105265	90.00
21065	9	108888	25.00
21065	10	101663	135.50
21065	11	108389	63.00
21065	12	104034	106.00
21065	13	107740	138.00
21066	1	103084	116.00
21066	2	102054	132.00
21066	3	107536	138.00
21066	4	104714	126.00
21066	5	102402	115.50
21066	6	104731	190.00
21066	7	104485	184.00
21066	8	106667	82.00
21066	9	101618	200.00
21066	10	104320	142.00
21066	11	105372	122.00
21066	12	104584	92.00
21066	13	106990	22.00
21066	14	103810	98.00
21066	15	106289	140.00
21066	16	108438	106.00
21066	17	106919	76.00
21066	18	102577	50.00
21066	19	102001	74.00
21066	20	108924	88.50
21066	21	101971	126.00
21066	22	108206	140.00
21067	1	104157	119.50
21067	2	101173	122.00
21067	3	107314	91.00
21067	4	103047	191.50
21067	5	108875	96.00
21067	6	105352	128.50
21067	7	107869	118.00
21067	8	106323	126.00
21067	9	104708	133.50
21067	10	102909	100.50
21067	11	103417	128.00
21067	12	104054	138.50
21067	13	105544	99.00
21067	14	100709	51.00
21067	15	100546	144.00
21067	16	106608	132.00
21067	17	103841	120.00
21067	18	108405	138.00
21067	19	108822	162.00
21068	1	101259	39.00
21068	2	104019	130.00
21068	3	104453	51.00
21068	4	107314	25.00
21068	5	104499	63.00
21069	1	102098	130.00
21069	2	101182	130.00
21069	3	107972	75.00
21069	4	101784	26.00
21069	5	105393	112.00
21069	6	105476	94.00
21070	1	100549	150.00
21070	2	104070	130.00
21070	3	105776	104.00
21070	4	101510	172.00
21070	5	104091	98.00
21070	6	100897	111.50
21070	7	105029	111.50
21070	8	105265	74.00
21070	9	102950	135.00
21070	10	107499	164.00
21070	11	106028	37.00
21070	12	103503	145.00
21070	13	101548	182.00
21070	14	101886	108.00
21070	15	106659	94.50
21070	16	105438	142.00
21070	17	100478	172.00
21070	18	108689	146.00
21070	19	100514	146.00
21070	20	108298	124.00
21070	21	105458	130.50
21070	22	103973	144.50
21070	23	105286	148.00
21070	24	103404	147.50
21070	25	100475	101.00
21070	26	100953	156.00
21070	27	102964	138.00
21071	1	106750	134.00
21071	2	107972	78.00
21071	3	104410	162.00
21071	4	108672	86.50
21071	5	107138	114.00
21071	6	108085	178.00
21072	1	104438	126.00
21072	2	103115	142.00
21072	3	106578	118.00
21072	4	103881	112.00
21072	5	101579	114.50
21072	6	103530	202.00
21072	7	107037	136.00
21072	8	108708	124.00
21072	9	108188	145.50
21072	10	105939	111.00
21072	11	106919	96.00
21072	12	104230	104.00
21072	13	102536	138.50
21072	14	102192	161.50
21072	15	100992	125.00
21072	16	101032	129.50
21073	1	107174	37.50
21073	2	104453	69.00
21073	3	108613	140.00
21073	4	102642	144.00
21073	5	101218	32.00
21073	6	101387	176.00
21073	7	101780	93.00
21074	1	107135	80.50
21074	2	106105	81.50
21074	3	102770	72.00
21074	4	101432	53.00
21074	5	106591	24.00
21074	6	104523	49.00
21074	7	102133	164.00
21074	8	100604	106.00
21074	9	108936	101.50
21075	1	101259	75.00
21075	2	106145	102.00
21075	3	102749	118.00
21075	4	103478	136.00
21075	5	102711	170.00
21075	6	101314	96.00
21075	7	100572	80.00
21075	8	102382	120.00
21075	9	106046	172.00
21075	10	108044	184.00
21075	11	105707	150.00
21075	12	100698	134.00
21075	13	106629	127.50
21076	1	106431	160.00
21076	2	103038	87.00
21076	3	106262	60.00
21076	4	106378	122.00
21076	5	105243	63.00
21076	6	107709	176.00
21076	7	102770	68.00
21076	8	108722	128.00
21076	9	106806	192.00
21076	10	108888	71.00
21076	11	105604	135.50
21076	12	108389	99.00
21076	13	101131	125.50
21077	1	106507	159.50
21077	2	102682	102.00
21077	3	103871	64.00
21077	4	105989	134.00
21077	5	102362	126.00
21077	6	100786	68.00
21077	7	104252	178.00
21077	8	101486	120.50
21077	9	108534	134.00
21077	10	106990	18.00
21077	11	100668	132.00
21077	12	107463	107.00
21077	13	108635	182.00
21077	14	107799	136.00
21077	15	100748	122.00
21077	16	103353	146.00
21077	17	106775	135.00
21077	18	101073	130.00
21078	1	105209	69.50
21078	2	104920	26.50
21078	3	102026	42.00
21078	4	106223	171.50
21078	5	106726	136.00
21078	6	106962	136.00
21078	7	100691	32.00
21078	8	106262	82.00
21078	9	101015	66.00
21078	10	105243	17.50
21078	11	104336	51.50
21078	12	107918	116.00
21078	13	102991	188.00
21078	14	105615	132.00
21078	15	105923	136.00
21078	16	106028	75.00
21078	17	107076	160.00
21078	18	107856	84.00
21078	19	104995	128.00
21078	20	108484	130.00
21078	21	105949	134.00
21078	22	108456	120.00
21078	23	108868	190.00
21078	24	107824	120.00
21078	25	103920	170.50
21078	26	108164	132.50
21078	27	105509	50.00
21078	28	102291	132.00
21078	29	103147	138.00
21079	1	106362	186.00
21080	1	107623	168.00
21080	2	105064	49.00
21080	3	104130	178.00
21080	4	103748	130.00
21080	5	106456	182.00
21080	6	106294	136.00
21080	7	102216	56.00
21080	8	101749	114.00
21081	1	107680	128.50
21081	2	102160	133.50
21081	3	107041	134.00
21081	4	101346	166.00
21081	5	103122	136.00
21081	6	104086	34.00
21081	7	107107	124.00
21081	8	104683	126.00
21081	9	104230	34.00
21082	1	105566	168.00
21082	2	106428	118.00
21082	3	107419	112.00
21082	4	101374	139.00
21082	5	105064	55.00
21082	6	101670	182.00
21082	7	102325	122.00
21082	8	105304	105.50
21082	9	104195	28.00
21082	10	102234	188.00
21082	11	108071	82.00
21082	12	108480	131.00
21082	13	107444	184.00
21082	14	102216	48.00
21082	15	105533	122.50
21082	16	105814	87.00
21082	17	103218	116.00
21083	1	108592	122.00
21083	2	103038	47.00
21083	3	103180	134.00
21083	4	100691	98.00
21083	5	108512	112.00
21083	6	105420	65.00
21083	7	107661	33.00
21083	8	101871	93.50
21083	9	106738	42.00
21083	10	102516	132.00
21083	11	104523	51.00
21083	12	103780	91.00
21083	13	107050	106.00
21083	14	106298	92.00
21083	15	107228	138.00
21083	16	106834	128.00
21083	17	106875	142.00
21083	18	104955	100.00
21084	1	102541	120.00
21084	2	106123	122.00
21084	3	108789	124.00
21084	4	105125	132.00
21084	5	106953	174.00
21084	6	100572	44.00
21084	7	103194	120.00
21084	8	105166	87.00
21084	9	103582	168.00
21084	10	101938	127.50
21084	11	104871	78.00
21084	12	105147	164.00
21085	1	104975	92.00
21085	2	107881	92.00
21085	3	103871	40.50
21085	4	108244	62.00
21085	5	108287	128.00
21085	6	104567	148.00
21085	7	106683	144.00
21085	8	102577	88.00
21086	1	105175	135.00
21086	2	103382	130.00
21086	3	103555	124.00
21086	4	107363	136.00
21086	5	101432	74.00
21086	6	106738	74.00
21086	7	106591	10.00
21086	8	104383	131.50
21086	9	107589	96.00
21086	10	104274	144.00
21087	1	105644	182.00
21087	2	104474	37.00
21087	3	104789	84.00
21087	4	105886	110.00
21087	5	107086	190.00
21087	6	107757	148.00
21087	7	105327	200.50
21087	8	101830	68.00
21087	9	104086	100.00
21087	10	104346	125.50
21087	11	100805	80.50
21087	12	106552	144.00
21087	13	107977	187.00
21087	14	100862	124.00
21087	15	107938	118.00
21088	1	106083	43.00
21088	2	107463	81.00
21088	3	106886	59.00
21088	4	101218	98.00
21088	5	103396	100.00
21088	6	103314	176.00
21089	1	107391	180.00
21089	2	100934	134.00
21089	3	103235	104.00
21089	4	102312	146.00
21089	5	104832	144.00
21090	1	105644	194.00
21090	2	104789	125.50
21090	3	105886	104.00
21090	4	107086	180.00
21090	5	107757	136.00
21090	6	102711	64.00
21090	7	105327	137.00
21090	8	101830	20.00
21090	9	104086	113.00
21090	10	104346	80.00
21090	11	100805	93.00
21090	12	106552	122.00
21090	13	107977	182.00
21090	14	103417	46.00
21090	15	107554	95.00
21090	16	100862	111.00
21090	17	107938	118.50
21091	1	106431	153.50
21091	2	106378	140.00
21091	3	105243	128.00
21091	4	107709	203.50
21091	5	102770	128.00
21091	6	108722	140.00
21091	7	106028	63.00
21091	8	106806	162.00
21091	9	108888	147.50
21091	10	105604	156.00
21091	11	108389	178.00
21091	12	101131	134.00
21092	1	104438	154.00
21092	2	103115	124.00
21092	3	106578	164.00
21092	4	103881	114.50
21092	5	101579	146.00
21092	6	103530	178.00
21092	7	107037	140.00
21092	8	108708	131.00
21092	9	108188	178.00
21092	10	105939	121.50
21092	11	104230	94.00
21092	12	102536	149.00
21092	13	102192	149.00
21092	14	100992	150.00
21092	15	101032	98.50
21093	1	105615	74.00
21093	2	106105	139.50
21093	3	106591	26.00
21093	4	101548	125.00
21093	5	104523	144.00
21093	6	102133	136.00
21093	7	100604	114.00
21093	8	108936	198.00
21094	1	108346	169.50
21094	2	104474	90.00
21094	3	101796	134.00
21094	4	103017	130.00
21094	5	103470	75.00
21094	6	103122	33.50
21094	7	101653	134.00
21094	8	102803	172.00
21094	9	104829	184.50
21094	10	104757	108.00
21094	11	106516	62.00
21094	12	101490	179.50
21094	13	104871	31.00
21095	1	107623	172.00
21095	2	101374	76.00
21095	3	104130	172.00
21095	4	101314	86.00
21095	5	103748	130.00
21095	6	104499	44.50
21095	7	106456	190.00
21095	8	106294	170.00
21095	9	102216	96.00
21095	10	101749	106.00
21096	1	106886	148.00
21096	2	101218	142.00
21096	3	103396	120.00
21096	4	101749	82.50
21096	5	103314	186.00
21097	1	105566	89.00
21097	2	106428	132.00
21097	3	108093	83.00
21097	4	107419	108.00
21097	5	101374	66.00
21097	6	105064	62.00
21097	7	101670	184.00
21097	8	102325	170.00
21097	9	108875	8.00
21097	10	105304	98.00
21097	11	102234	196.00
21097	12	108071	160.00
21097	13	108480	182.00
21097	14	107444	178.00
21097	15	105814	84.00
21098	1	102098	168.00
21098	2	101182	161.00
21098	3	103454	93.00
21098	4	101784	42.00
21098	5	105393	126.00
21099	1	106507	140.00
21099	2	102682	114.50
21099	3	107174	52.00
21099	4	103871	135.50
21099	5	105989	130.00
21099	6	102082	186.00
21099	7	105280	68.00
21099	8	109008	126.00
21099	9	100786	91.50
21099	10	101446	135.50
21099	11	104252	151.00
21099	12	101486	150.00
21099	13	106990	54.00
21099	14	107463	156.00
21099	15	108635	182.00
21099	16	107799	160.50
21099	17	100748	134.00
21099	18	103353	170.00
21099	19	106775	134.50
21099	20	101073	78.00
21100	1	106083	127.50
21100	2	107174	78.00
21100	3	108093	104.00
21100	4	102953	152.00
21100	5	101151	82.00
21100	6	100643	147.00
21100	7	106667	140.00
21100	8	103470	69.00
21100	9	108331	166.00
21100	10	105859	178.00
21100	11	104558	126.00
21100	12	104670	122.00
21100	13	101897	162.50
21100	14	108854	146.00
21100	15	106166	80.00
21100	16	107554	55.00
21100	17	107295	117.50
21100	18	102500	131.50
21100	19	106244	172.00
21100	20	106411	160.00
21101	1	106750	118.50
21101	2	108950	86.00
21101	3	107972	138.00
21101	4	104410	183.50
21101	5	108672	40.00
21101	6	107138	158.00
21101	7	108085	185.00
21102	1	108592	158.00
21102	2	108007	42.50
21102	3	103038	93.00
21102	4	103180	140.00
21102	5	100691	144.00
21102	6	108512	116.00
21102	7	101871	148.00
21102	8	108133	38.00
21102	9	103382	81.00
21102	10	106738	122.00
21102	11	105923	36.00
21102	12	102516	138.00
21102	13	107050	32.00
21102	14	106298	176.00
21102	15	107228	152.00
21102	16	106834	149.50
21102	17	106875	134.00
21102	18	104955	118.50
21102	19	102291	77.00
21103	1	100576	72.00
21103	2	103139	183.50
21103	3	107391	184.00
21103	4	100934	118.00
21103	5	103235	108.00
21103	6	102312	162.00
21103	7	104832	144.00
21104	1	100576	94.00
21104	2	107325	97.00
21104	3	108254	182.00
21104	4	108759	124.00
21104	5	105125	55.00
21104	6	103643	117.00
21104	7	105166	141.50
21104	8	107206	116.00
21104	9	106715	140.00
21104	10	104230	34.00
21104	11	106672	92.00
21104	12	107838	150.00
21105	1	106223	116.00
21105	2	105685	144.50
21105	3	106726	136.00
21105	4	106962	124.00
21105	5	106262	136.00
21105	6	107918	114.00
21105	7	102991	196.00
21105	8	105615	74.00
21105	9	105923	134.00
21105	10	106028	77.00
21105	11	108209	19.00
21105	12	107076	112.00
21105	13	109025	82.00
21105	14	107856	152.00
21105	15	104995	130.00
21105	16	108484	148.00
21105	17	105949	152.00
21105	18	108456	96.00
21105	19	108298	34.00
21105	20	108868	194.00
21105	21	107824	160.00
21105	22	103920	160.50
21105	23	108164	150.00
21105	24	105509	136.00
21105	25	102291	65.00
21105	26	103147	126.00
21106	1	106362	186.00
21107	1	104453	158.00
21107	2	105566	80.00
21107	3	108613	122.00
21107	4	101830	12.00
21107	5	102642	107.00
21107	6	101387	164.00
21107	7	101780	166.00
21108	1	104019	190.00
21108	2	107325	40.00
21108	3	104499	76.00
21108	4	106166	102.00
21108	5	101073	56.00
21109	1	100549	124.00
21109	2	104070	146.00
21109	3	105776	148.00
21109	4	101510	172.00
21109	5	104091	128.00
21109	6	100897	129.00
21109	7	105029	128.00
21109	8	105265	203.00
21109	9	102950	122.00
21109	10	107499	127.00
21109	11	109017	127.00
21109	12	103503	138.00
21109	13	108209	15.00
21109	14	101548	83.00
21109	15	106659	120.50
21109	16	109105	96.00
21109	17	105438	136.00
21109	18	100478	155.50
21109	19	108689	156.00
21109	20	100514	150.00
21109	21	103272	50.00
21109	22	108298	66.00
21109	23	105458	170.00
21109	24	103973	140.00
21109	25	105286	80.00
21109	26	103404	152.00
21109	27	100475	168.00
21109	28	100953	172.00
21109	29	102964	161.50
21110	1	105834	134.50
21110	2	103773	162.00
21110	3	106283	144.00
21110	4	108672	95.00
21110	5	103454	63.00
21110	6	101557	138.00
21110	7	103605	172.00
21110	8	106313	147.50
21110	9	107009	146.50
21110	10	106488	214.00
21111	1	102541	116.00
21111	2	106123	176.00
21111	3	108560	110.00
21111	4	108789	108.00
21111	5	105125	109.00
21111	6	106953	202.00
21111	7	100572	140.00
21111	8	103194	131.00
21111	9	103582	168.00
21111	10	101938	141.50
21111	11	104871	89.00
21111	12	105147	202.00
21112	1	104157	154.50
21112	2	101173	136.00
21112	3	107314	116.00
21112	4	103047	182.00
21112	5	108875	21.00
21112	6	101685	121.50
21112	7	105352	136.00
21112	8	107869	136.00
21112	9	106323	158.00
21112	10	104708	144.00
21112	11	102909	100.00
21112	12	103417	117.00
21112	13	104054	141.00
21112	14	105544	134.00
21112	15	100709	117.00
21112	16	100546	120.00
21112	17	106608	58.00
21112	18	103841	164.00
21112	19	108405	152.00
21112	20	108822	174.00
21113	1	101259	108.00
21113	2	106145	99.50
21113	3	102749	133.50
21113	4	103478	128.00
21113	5	102711	47.00
21113	6	101314	63.00
21113	7	102382	125.00
21113	8	106046	196.00
21113	9	108044	166.00
21113	10	108708	48.00
21113	11	105707	136.00
21113	12	100698	140.00
21113	13	106629	128.00
21114	1	105175	196.00
21114	2	107153	134.00
21114	3	103382	67.00
21114	4	103555	158.00
21114	5	107363	132.00
21114	6	101432	176.00
21114	7	107589	124.00
21114	8	104274	154.00
21115	1	107680	157.00
21115	2	102160	156.50
21115	3	105064	86.00
21115	4	107041	179.00
21115	5	101346	188.00
21115	6	103122	101.00
21115	7	100805	69.00
21115	8	107107	148.00
21115	9	104683	148.00
21115	10	102192	39.00
21116	1	103298	194.00
21116	2	108287	51.00
21116	3	108980	100.00
21116	4	108206	84.00
21117	1	101712	190.50
21117	2	108367	118.00
21117	3	101659	136.00
21117	4	108007	149.00
21117	5	102203	104.00
21117	6	107893	124.00
21117	7	101015	130.00
21117	8	102441	72.00
21117	9	101603	135.50
21117	10	104336	138.00
21117	11	102837	98.00
21117	12	106192	94.00
21117	13	101285	164.00
21117	14	103940	120.00
21117	15	106538	150.00
21117	16	104882	104.00
21117	17	101423	146.00
21117	18	101100	146.00
21118	1	104749	112.00
21118	2	108413	150.50
21118	3	104643	200.00
21118	4	102026	136.00
21118	5	102441	65.00
21118	6	105420	156.00
21118	7	107661	185.50
21118	8	108133	92.00
21118	9	101663	126.00
21118	10	104034	82.00
21118	11	107740	154.00
21119	1	103084	180.00
21119	2	102054	120.00
21119	3	107536	172.00
21119	4	104714	146.00
21119	5	102402	146.00
21119	6	104731	202.00
21119	7	104485	163.50
21119	8	101618	196.00
21119	9	104320	136.00
21119	10	105372	162.00
21119	11	104584	135.00
21119	12	103810	190.00
21119	13	106289	158.00
21119	14	108438	151.00
21119	15	106919	176.00
21119	16	102577	150.00
21119	17	102001	172.00
21119	18	108924	138.00
21119	19	100862	61.50
21119	20	101971	150.50
21119	21	108206	48.00
21120	1	104975	126.50
21120	2	107881	88.00
21120	3	108244	115.50
21120	4	108287	101.00
21120	5	104567	160.00
21120	6	106683	132.50
21120	7	106608	87.00
21121	1	102098	162.00
21121	2	101182	161.00
21121	3	105393	118.00
21121	4	105188	48.00
21121	5	106488	91.50
21121	6	105476	146.00
21121	7	105088	51.00
21122	1	108413	110.00
21122	2	104643	180.50
21122	3	102026	160.00
21122	4	105685	75.00
21122	5	102441	146.00
21122	6	105420	121.50
21122	7	107661	164.00
21122	8	108133	135.00
21122	9	101663	120.00
21123	1	105834	138.50
21123	2	103984	116.00
21123	3	103773	162.00
21123	4	106283	132.00
21123	5	108672	168.00
21123	6	103454	148.00
21123	7	104984	82.00
21123	8	101557	140.00
21123	9	103605	169.50
21123	10	106313	158.00
21123	11	107009	169.00
21123	12	106488	102.00
21123	13	105088	57.00
21124	1	104019	154.00
21124	2	104499	128.00
21124	3	102642	86.00
21125	1	108346	112.00
21125	2	104474	136.00
21125	3	101796	56.00
21125	4	101653	124.00
21125	5	102803	176.00
21125	6	104829	184.00
21125	7	104757	176.00
21125	8	106516	49.00
21125	9	101490	130.00
21126	1	106105	148.00
21126	2	106591	114.00
21126	3	108389	121.50
21126	4	102133	162.00
21126	5	101423	98.00
21126	6	100604	146.00
21126	7	108936	114.00
21127	1	103084	146.00
21127	2	102054	134.00
21127	3	107536	142.00
21127	4	104714	165.50
21127	5	102402	168.00
21127	6	104731	204.50
21127	7	104485	174.00
21127	8	101618	200.00
21127	9	104320	178.00
21127	10	105372	153.00
21127	11	103810	100.00
21127	12	106289	156.00
21127	13	108438	150.00
21127	14	106919	83.00
21127	15	102577	146.50
21127	16	102001	118.00
21127	17	108924	145.50
21127	18	101971	116.00
21127	19	108206	118.00
21128	1	106123	150.00
21128	2	108560	118.00
21128	3	108789	150.00
21128	4	105125	154.00
21128	5	106953	170.00
21128	6	100572	142.00
21128	7	103194	122.50
21128	8	103582	182.00
21128	9	101938	142.00
21128	10	100748	55.00
21128	11	107295	55.50
21128	12	104871	134.00
21128	13	105147	160.00
21129	1	109233	138.00
21129	2	103298	124.00
21129	3	107206	44.00
21129	4	106919	95.00
21129	5	102800	132.50
21130	1	101712	166.00
21130	2	108367	166.00
21130	3	105747	120.00
21130	4	101659	113.50
21130	5	108007	142.50
21130	6	107153	12.00
21130	7	102203	94.00
21130	8	107893	104.00
21130	9	101015	152.00
21130	10	101603	138.00
21130	11	104336	140.00
21130	12	102837	146.50
21130	13	106192	124.00
21130	14	101285	128.00
21130	15	103940	174.00
21130	16	106538	134.00
21130	17	104882	124.00
21130	18	101423	60.00
21130	19	101100	142.00
21131	1	105566	204.00
21131	2	106428	114.00
21131	3	108254	64.50
21131	4	101796	78.50
21131	5	101374	126.00
21131	6	105064	160.00
21131	7	101670	172.00
21131	8	102325	127.00
21131	9	105304	212.00
21131	10	102234	164.00
21131	11	108071	152.00
21131	12	104708	31.50
21131	13	106166	64.00
21131	14	108480	202.00
21131	15	107444	154.00
21131	16	105814	102.00
21131	17	103218	116.00
21132	1	101259	118.00
21132	2	109150	60.00
21132	3	106145	124.00
21132	4	102749	152.00
21132	5	103478	152.00
21132	6	106667	79.00
21132	7	102711	194.00
21132	8	101314	166.00
21132	9	102382	108.50
21132	10	106046	175.00
21132	11	108044	182.00
21132	12	105707	134.00
21132	13	109215	114.00
21132	14	100698	154.50
21132	15	106629	102.00
21133	1	107680	148.00
21133	2	102160	105.50
21133	3	107041	179.00
21133	4	101346	194.00
21133	5	103122	139.50
21133	6	107107	174.00
21133	7	104683	160.00
21133	8	108405	59.00
21134	1	106507	152.50
21134	2	102682	106.00
21134	3	103871	79.00
21134	4	105989	146.00
21134	5	102082	97.00
21134	6	105280	116.00
21134	7	102362	152.00
21134	8	109008	156.00
21134	9	100786	108.00
21134	10	109121	143.50
21134	11	101446	140.00
21134	12	104252	186.00
21134	13	101486	152.00
21134	14	100668	146.00
21134	15	107463	166.00
21134	16	108635	190.00
21134	17	107799	153.00
21134	18	100748	87.00
21134	19	103353	150.00
21134	20	106775	126.00
21134	21	101073	149.50
21135	1	109233	138.00
21135	2	103298	124.00
21135	3	107206	34.00
21135	4	106919	95.00
21135	5	102800	132.50
21136	1	106223	156.00
21136	2	105685	59.00
21136	3	106726	158.00
21136	4	106962	112.00
21136	5	106262	136.00
21136	6	109136	118.00
21136	7	107918	162.00
21136	8	102991	172.00
21136	9	105615	110.00
21136	10	105923	153.00
21136	11	106028	102.00
21136	12	108209	80.00
21136	13	107076	76.00
21136	14	109025	152.00
21136	15	107856	118.50
21136	16	104995	130.00
21136	17	108484	150.00
21136	18	105949	136.00
21136	19	103815	138.00
21136	20	108456	104.00
21136	21	108868	196.00
21136	22	103920	132.00
21136	23	108164	136.50
21136	24	105509	167.00
21136	25	102291	182.00
21136	26	103147	138.00
21137	1	103139	152.00
21137	2	107391	200.00
21137	3	100934	128.00
21137	4	102312	168.00
21137	5	109082	104.00
21137	6	104832	56.00
21138	1	105175	195.00
21138	2	107153	27.00
21138	3	106587	35.00
21138	4	100444	71.00
21138	5	103382	137.50
21138	6	103555	114.00
21138	7	107363	162.00
21138	8	101432	150.00
21138	9	106028	57.50
21138	10	104383	63.00
21138	11	107589	86.00
21138	12	104274	140.00
21139	1	106750	167.50
21139	2	108950	132.00
21139	3	107972	146.00
21139	4	104410	176.00
21139	5	107138	144.00
21139	6	108085	170.00
21140	1	100549	160.50
21140	2	104070	140.00
21140	3	105776	166.00
21140	4	101510	185.00
21140	5	104091	156.00
21140	6	106587	83.00
21140	7	100897	142.00
21140	8	101391	36.00
21140	9	105265	190.00
21140	10	102950	142.00
21140	11	107499	144.00
21140	12	109017	170.00
21140	13	103503	170.00
21140	14	109185	120.00
21140	15	101548	126.00
21140	16	101886	150.50
21140	17	109105	168.00
21140	18	105438	186.00
21140	19	100478	184.00
21140	20	108689	136.00
21140	21	100514	134.00
21140	22	108298	117.50
21140	23	105458	138.00
21140	24	103973	124.00
21140	25	105286	125.00
21140	26	103404	148.00
21140	27	100475	145.00
21140	28	100953	94.00
21140	29	102964	128.00
21141	1	102612	138.00
21141	2	104438	114.00
21141	3	103115	126.00
21141	4	106578	170.00
21141	5	103881	135.50
21141	6	101579	142.00
21141	7	103530	186.00
21141	8	107037	96.00
21141	9	108708	114.00
21141	10	108188	120.00
21141	11	105939	126.00
21141	12	104230	110.00
21141	13	102536	132.00
21141	14	102192	195.00
21141	15	100992	170.00
21141	16	101032	136.00
21142	1	107623	180.00
21142	2	104130	192.00
21142	3	104289	46.00
21142	4	103748	136.00
21142	5	106456	198.00
21142	6	106294	102.00
21142	7	102216	124.00
21142	8	101749	163.00
21143	1	106362	164.00
21144	1	108592	130.00
21144	2	108413	56.00
21144	3	103038	112.50
21144	4	103180	144.00
21144	5	100691	142.50
21144	6	101871	164.00
21144	7	106738	150.50
21144	8	102516	134.00
21144	9	104383	85.00
21144	10	107050	40.00
21144	11	106298	170.00
21144	12	107228	146.00
21144	13	106834	144.00
21144	14	106875	126.00
21144	15	104955	92.00
21145	1	105644	196.00
21145	2	105886	36.00
21145	3	107086	182.00
21145	4	107757	157.50
21145	5	105327	140.50
21145	6	104086	116.00
21145	7	100805	95.00
21145	8	106552	164.00
21145	9	107977	212.00
21145	10	100862	161.50
21145	11	107938	108.00
21146	1	104453	160.50
21146	2	108613	158.00
21146	3	102082	55.50
21146	4	104438	40.50
21146	5	102642	60.00
21146	6	101387	118.00
21146	7	101780	160.00
21147	1	104157	156.50
21147	2	101173	97.00
21147	3	107314	142.00
21147	4	103047	194.00
21147	5	105352	146.00
21147	6	107869	138.00
21147	7	106323	162.00
21147	8	104708	96.00
21147	9	102909	88.50
21147	10	103417	141.00
21147	11	104054	69.00
21147	12	105544	132.50
21147	13	100709	129.00
21147	14	100546	144.00
21147	15	106608	147.00
21147	16	103841	151.50
21147	17	108405	89.00
21147	18	108822	190.00
21148	1	104975	110.00
21148	2	107881	133.00
21148	3	101173	41.00
21148	4	108287	148.00
21148	5	104567	128.00
21148	6	106683	150.00
21148	7	104054	80.00
21148	8	106516	71.00
21148	9	109223	134.00
21149	1	106431	146.00
21149	2	106378	174.50
21149	3	100444	33.00
21149	4	105243	151.50
21149	5	107709	192.00
21149	6	101391	20.00
21149	7	102770	132.50
21149	8	108722	146.00
21149	9	106806	194.00
21149	10	108888	100.00
21149	11	105604	176.00
21149	12	108389	82.00
21149	13	108936	100.00
21149	14	100475	37.00
21149	15	101131	138.00
21150	1	106083	150.00
21150	2	107174	122.00
21150	3	108093	180.00
21150	4	102953	116.00
21150	5	101151	150.00
21150	6	100643	146.00
21150	7	106667	53.00
21150	8	103470	164.00
21150	9	108331	172.00
21150	10	105859	130.00
21150	11	104558	133.00
21150	12	104670	59.00
21150	13	107037	48.00
21150	14	101897	156.00
21150	15	108854	142.50
21150	16	106166	132.00
21150	17	107554	126.00
21150	18	107295	60.00
21150	19	102500	164.00
21150	20	106244	184.00
21150	21	106411	169.00
21151	1	100576	150.50
21151	2	107325	162.00
21151	3	108254	123.00
21151	4	108759	146.50
21151	5	103643	130.00
21151	6	105166	111.50
21151	7	107206	115.00
21151	8	106715	152.50
21151	9	101883	64.00
21151	10	106672	134.00
21151	11	107838	140.00
21152	1	105859	41.50
21152	2	104670	63.00
21152	3	106886	142.00
21152	4	101218	128.00
21152	5	103396	158.00
21152	6	103314	184.00
21153	1	107174	71.00
21153	2	102612	122.00
21153	3	102054	92.00
21153	4	104438	158.00
21153	5	103115	142.00
21153	6	106578	170.00
21153	7	103881	86.00
21153	8	101579	144.00
21153	9	103530	188.00
21153	10	107037	150.50
21153	11	108188	89.00
21153	12	105939	179.00
21153	13	104230	122.50
21153	14	102536	83.00
21153	15	102192	194.00
21153	16	100992	146.00
21153	17	101032	120.00
21154	1	107623	181.00
21154	2	104130	200.00
21154	3	103748	144.00
21154	4	106456	174.00
21154	5	106294	114.00
21154	6	101749	188.00
21155	1	104749	38.00
21155	2	108413	169.50
21155	3	104643	176.50
21155	4	102026	101.00
21155	5	102441	90.00
21155	6	105420	136.50
21155	7	107661	144.00
21155	8	108133	178.00
21155	9	101663	188.00
21155	10	104034	114.00
21155	11	107740	114.00
21156	1	104453	148.00
21156	2	108613	153.00
21156	3	102642	170.00
21156	4	101387	113.50
21156	5	101780	197.00
21157	1	108592	127.50
21157	2	103038	148.00
21157	3	103180	148.00
21157	4	100897	82.00
21157	5	100691	115.50
21157	6	106262	70.00
21157	7	108512	154.00
21157	8	104336	94.50
21157	9	101871	134.00
21157	10	106738	83.50
21157	11	102516	134.00
21157	12	106659	31.00
21157	13	103780	34.00
21157	14	107050	92.00
21157	15	106298	202.00
21157	16	107228	142.00
21157	17	106834	162.00
21157	18	106875	158.00
21157	19	104955	126.00
21158	1	101712	189.00
21158	2	108367	158.00
21158	3	105747	78.00
21158	4	101659	152.00
21158	5	108007	120.00
21158	6	102203	112.00
21158	7	107893	146.00
21158	8	101015	102.00
21158	9	101603	114.00
21158	10	104336	80.00
21158	11	102837	144.00
21158	12	103382	36.00
21158	13	106192	76.00
21158	14	101285	138.00
21158	15	103940	160.00
21158	16	106538	135.00
21158	17	104882	152.00
21158	18	101423	126.00
21158	19	101100	142.00
21159	1	104975	128.00
21159	2	107881	158.00
21159	3	109250	90.00
21159	4	108244	142.00
21159	5	108287	166.00
21159	6	104567	184.00
21159	7	106683	130.00
21159	8	109223	172.50
21160	1	101259	128.00
21160	2	109150	159.00
21160	3	106145	150.00
21160	4	102749	122.00
21160	5	103478	138.50
21160	6	106667	77.00
21160	7	102711	148.00
21160	8	101314	170.50
21160	9	102382	156.00
21160	10	103194	55.50
21160	11	106046	200.00
21160	12	108044	192.00
21160	13	105707	132.00
21160	14	100698	98.00
21160	15	106629	107.00
21160	16	106411	80.00
21161	1	100549	154.00
21161	2	104070	146.00
21161	3	105776	148.00
21161	4	102026	66.00
21161	5	101510	192.00
21161	6	104091	160.00
21161	7	106587	134.00
21161	8	100897	50.00
21161	9	105029	162.00
21161	10	105265	172.00
21161	11	102950	132.00
21161	12	107499	140.00
21161	13	109017	194.00
21161	14	103503	176.00
21161	15	109185	152.00
21161	16	101548	100.00
21161	17	106806	116.00
21161	18	101886	112.00
21161	19	106659	96.00
21161	20	109105	111.50
21161	21	105438	119.00
21161	22	100478	166.00
21161	23	108689	91.00
21161	24	100514	152.00
21161	25	103815	51.00
21161	26	103272	112.00
21161	27	108298	170.00
21161	28	105458	55.00
21161	29	103973	136.00
21161	30	105286	160.00
21161	31	103404	166.00
21161	32	100475	166.00
21161	33	100953	142.00
21161	34	102964	163.50
21162	1	107680	128.00
21162	2	102160	150.00
21162	3	104714	51.00
21162	4	107041	152.00
21162	5	101346	192.00
21162	6	103122	109.00
21162	7	107107	117.00
21162	8	104683	112.00
21163	1	103773	26.00
21163	2	106750	140.00
21163	3	108950	112.00
21163	4	107972	120.00
21163	5	104410	183.50
21163	6	107138	150.50
21163	7	108085	179.00
21163	8	106313	115.00
21164	1	106507	148.00
21164	2	102682	76.00
21164	3	103871	162.50
21164	4	105989	97.00
21164	5	105280	136.00
21164	6	102362	138.00
21164	7	109008	168.00
21164	8	100786	132.00
21164	9	109121	114.00
21164	10	101446	133.50
21164	11	104252	180.00
21164	12	101486	148.00
21164	13	106990	130.00
21164	14	100668	63.00
21164	15	107463	184.00
21164	16	108635	195.00
21164	17	107799	61.00
21164	18	100748	150.00
21164	19	103353	146.00
21164	20	106775	156.50
21164	21	101073	142.00
21165	1	105644	174.00
21165	2	107086	166.00
21165	3	107757	85.00
21165	4	105327	83.00
21165	5	104499	80.00
21165	6	101830	28.00
21165	7	104086	154.00
21165	8	104346	96.00
21165	9	100805	96.00
21165	10	107977	184.00
21165	11	100862	181.00
21165	12	107938	110.00
21166	1	105175	120.00
21166	2	109303	45.00
21166	3	107918	49.00
21166	4	103382	88.00
21166	5	103555	94.00
21166	6	107363	149.50
21166	7	101432	132.00
21166	8	106192	92.50
21166	9	104383	152.50
21166	10	107589	30.00
21166	11	104274	120.00
\.


--
-- Name: posting_run_run_id_seq; Type: SEQUENCE SET; Schema: hb; Owner: -
--

SELECT pg_catalog.setval('hb.posting_run_run_id_seq', 229, true);


--
-- Name: employer employer_pkey; Type: CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.employer
    ADD CONSTRAINT employer_pkey PRIMARY KEY (employer_id);


--
-- Name: hour_adjustment hour_adjustment_pkey; Type: CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.hour_adjustment
    ADD CONSTRAINT hour_adjustment_pkey PRIMARY KEY (adj_id);


--
-- Name: hour_bank_ledger hour_bank_ledger_pkey; Type: CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.hour_bank_ledger
    ADD CONSTRAINT hour_bank_ledger_pkey PRIMARY KEY (run_id, member_id);


--
-- Name: member member_pkey; Type: CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.member
    ADD CONSTRAINT member_pkey PRIMARY KEY (member_id);


--
-- Name: plan plan_pkey; Type: CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.plan
    ADD CONSTRAINT plan_pkey PRIMARY KEY (plan_code);


--
-- Name: plan_rate plan_rate_pkey; Type: CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.plan_rate
    ADD CONSTRAINT plan_rate_pkey PRIMARY KEY (plan_code, effective_month);


--
-- Name: posting_run posting_run_pkey; Type: CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.posting_run
    ADD CONSTRAINT posting_run_pkey PRIMARY KEY (run_id);


--
-- Name: remittance_line remittance_line_pkey; Type: CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.remittance_line
    ADD CONSTRAINT remittance_line_pkey PRIMARY KEY (remit_id, line_no);


--
-- Name: remittance remittance_pkey; Type: CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.remittance
    ADD CONSTRAINT remittance_pkey PRIMARY KEY (remit_id);


--
-- Name: hour_bank_ledger_member; Type: INDEX; Schema: hb; Owner: -
--

CREATE INDEX hour_bank_ledger_member ON hb.hour_bank_ledger USING btree (member_id);


--
-- Name: posting_run_one_live; Type: INDEX; Schema: hb; Owner: -
--

CREATE UNIQUE INDEX posting_run_one_live ON hb.posting_run USING btree (work_month) WHERE (status = 'P'::bpchar);


--
-- Name: remittance_line_member; Type: INDEX; Schema: hb; Owner: -
--

CREATE INDEX remittance_line_member ON hb.remittance_line USING btree (member_id);


--
-- Name: hour_adjustment hour_adjustment_member_id_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.hour_adjustment
    ADD CONSTRAINT hour_adjustment_member_id_fkey FOREIGN KEY (member_id) REFERENCES hb.member(member_id);


--
-- Name: hour_adjustment hour_adjustment_posted_run_id_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.hour_adjustment
    ADD CONSTRAINT hour_adjustment_posted_run_id_fkey FOREIGN KEY (posted_run_id) REFERENCES hb.posting_run(run_id);


--
-- Name: hour_bank_ledger hour_bank_ledger_member_id_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.hour_bank_ledger
    ADD CONSTRAINT hour_bank_ledger_member_id_fkey FOREIGN KEY (member_id) REFERENCES hb.member(member_id);


--
-- Name: hour_bank_ledger hour_bank_ledger_run_id_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.hour_bank_ledger
    ADD CONSTRAINT hour_bank_ledger_run_id_fkey FOREIGN KEY (run_id) REFERENCES hb.posting_run(run_id);


--
-- Name: member member_plan_code_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.member
    ADD CONSTRAINT member_plan_code_fkey FOREIGN KEY (plan_code) REFERENCES hb.plan(plan_code);


--
-- Name: plan_rate plan_rate_plan_code_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.plan_rate
    ADD CONSTRAINT plan_rate_plan_code_fkey FOREIGN KEY (plan_code) REFERENCES hb.plan(plan_code);


--
-- Name: remittance remittance_employer_id_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.remittance
    ADD CONSTRAINT remittance_employer_id_fkey FOREIGN KEY (employer_id) REFERENCES hb.employer(employer_id);


--
-- Name: remittance_line remittance_line_member_id_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.remittance_line
    ADD CONSTRAINT remittance_line_member_id_fkey FOREIGN KEY (member_id) REFERENCES hb.member(member_id);


--
-- Name: remittance_line remittance_line_remit_id_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.remittance_line
    ADD CONSTRAINT remittance_line_remit_id_fkey FOREIGN KEY (remit_id) REFERENCES hb.remittance(remit_id);


--
-- Name: remittance remittance_posted_run_id_fkey; Type: FK CONSTRAINT; Schema: hb; Owner: -
--

ALTER TABLE ONLY hb.remittance
    ADD CONSTRAINT remittance_posted_run_id_fkey FOREIGN KEY (posted_run_id) REFERENCES hb.posting_run(run_id);


--
-- PostgreSQL database dump complete
--


