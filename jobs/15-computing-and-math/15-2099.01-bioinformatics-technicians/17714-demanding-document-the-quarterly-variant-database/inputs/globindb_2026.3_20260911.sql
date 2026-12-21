--
-- PostgreSQL database dump
--

\restrict E7IlHHka84Qzja23y4IzrGwS3NsCjMNIh3s5RZ5zqBMS1M2VjnsRVjGHsng1hvJ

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
-- Name: fn_variant_audit(); Type: FUNCTION; Schema: public; Owner: globin_owner
--

CREATE FUNCTION public.fn_variant_audit() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
-- one audit row per changed column; also stamps updated_at / updated_by on the record
DECLARE
  k text; o jsonb; n jsonb;
BEGIN
  IF TG_OP = 'INSERT' THEN
    INSERT INTO public.audit_log(changed_at, db_user, op, variant_id) VALUES (now(), session_user, 'INSERT', NEW.variant_id);
    RETURN NEW;
  ELSIF TG_OP = 'DELETE' THEN
    INSERT INTO public.audit_log(changed_at, db_user, op, variant_id, old_value) VALUES (now(), session_user, 'DELETE', OLD.variant_id, to_jsonb(OLD)::text);
    RETURN OLD;
  END IF;
  o := to_jsonb(OLD); n := to_jsonb(NEW);
  FOR k IN SELECT jsonb_object_keys(n) LOOP
    IF k NOT IN ('updated_at','updated_by') AND (o -> k) IS DISTINCT FROM (n -> k) THEN
      INSERT INTO public.audit_log(changed_at, db_user, op, variant_id, column_name, old_value, new_value)
      VALUES (now(), session_user, 'UPDATE', NEW.variant_id, k, o ->> k, n ->> k);
    END IF;
  END LOOP;
  NEW.updated_at := now();
  NEW.updated_by := session_user;
  RETURN NEW;
END;
$$;


ALTER FUNCTION public.fn_variant_audit() OWNER TO globin_owner;

--
-- Name: load_variant(text, text, text, text, text, text, integer, integer, text, text); Type: FUNCTION; Schema: public; Owner: globin_owner
--

CREATE FUNCTION public.load_variant(p_gene text, p_transcript text, p_hgvs_c text, p_hgvs_p text, p_name text, p_chrom text, p_start integer, p_end integer, p_class text, p_comment text) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO public.variant(variant_id, gene, transcript, hgvs_c, hgvs_p, common_name, chrom, g_start, g_end, beta_class, comment_code)
  VALUES (public.next_free_id(), p_gene, p_transcript, p_hgvs_c, p_hgvs_p, p_name, p_chrom, p_start, p_end, p_class, p_comment);
END;
$$;


ALTER FUNCTION public.load_variant(p_gene text, p_transcript text, p_hgvs_c text, p_hgvs_p text, p_name text, p_chrom text, p_start integer, p_end integer, p_class text, p_comment text) OWNER TO globin_owner;

--
-- Name: next_free_id(); Type: FUNCTION; Schema: public; Owner: globin_owner
--

CREATE FUNCTION public.next_free_id() RETURNS text
    LANGUAGE sql
    AS $$
  SELECT 'HBV-' || lpad(min(n)::text, 4, '0')
  FROM generate_series(1, 9999) AS n
  WHERE NOT EXISTS (SELECT 1 FROM public.variant v WHERE v.variant_id = 'HBV-' || lpad(n::text, 4, '0'));
$$;


ALTER FUNCTION public.next_free_id() OWNER TO globin_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: analyte_threshold; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.analyte_threshold (
    analyte text NOT NULL,
    units text NOT NULL,
    flag_low numeric(5,2),
    flag_high numeric(5,2),
    flag_text text
);


ALTER TABLE public.analyte_threshold OWNER TO globin_owner;

--
-- Name: audit_log; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.audit_log (
    audit_id bigint NOT NULL,
    changed_at timestamp with time zone NOT NULL,
    db_user text NOT NULL,
    op text NOT NULL,
    variant_id text NOT NULL,
    column_name text,
    old_value text,
    new_value text
);


ALTER TABLE public.audit_log OWNER TO globin_owner;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE; Schema: public; Owner: globin_owner
--

CREATE SEQUENCE public.audit_log_audit_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.audit_log_audit_id_seq OWNER TO globin_owner;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: globin_owner
--

ALTER SEQUENCE public.audit_log_audit_id_seq OWNED BY public.audit_log.audit_id;


--
-- Name: comment_code; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.comment_code (
    code text NOT NULL,
    report_text text NOT NULL
);


ALTER TABLE public.comment_code OWNER TO globin_owner;

--
-- Name: report; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.report (
    report_no text NOT NULL,
    issued_at timestamp without time zone NOT NULL,
    client_code text NOT NULL,
    test_code text NOT NULL,
    hba2_pct numeric(4,1),
    a2_flag character(1),
    amends text
);


ALTER TABLE public.report OWNER TO globin_owner;

--
-- Name: COLUMN report.issued_at; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report.issued_at IS 'written by the LIMS, local clock (America/New_York)';


--
-- Name: COLUMN report.a2_flag; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report.a2_flag IS 'Y when hba2_pct >= analyte_threshold.flag_high at time of issue';


--
-- Name: COLUMN report.amends; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report.amends IS 'corrected report: number of the report it replaces';


--
-- Name: report_finding; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.report_finding (
    finding_id integer NOT NULL,
    report_no text NOT NULL,
    variant_id text NOT NULL,
    zygosity text NOT NULL,
    reported_as text NOT NULL
);


ALTER TABLE public.report_finding OWNER TO globin_owner;

--
-- Name: COLUMN report_finding.reported_as; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.report_finding.reported_as IS 'hgvs_c text as printed on the report. Class and comment are not kept here';


--
-- Name: report_finding_finding_id_seq; Type: SEQUENCE; Schema: public; Owner: globin_owner
--

CREATE SEQUENCE public.report_finding_finding_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.report_finding_finding_id_seq OWNER TO globin_owner;

--
-- Name: report_finding_finding_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: globin_owner
--

ALTER SEQUENCE public.report_finding_finding_id_seq OWNED BY public.report_finding.finding_id;


--
-- Name: variant; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.variant (
    variant_id text NOT NULL,
    gene text NOT NULL,
    transcript text NOT NULL,
    hgvs_c text NOT NULL,
    hgvs_p text,
    common_name text,
    chrom text NOT NULL,
    g_start integer NOT NULL,
    g_end integer NOT NULL,
    genome_build text DEFAULT 'GRCh38'::text NOT NULL,
    beta_class text NOT NULL,
    comment_code text NOT NULL,
    status text DEFAULT 'active'::text NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by text DEFAULT SESSION_USER NOT NULL,
    superseded_by text,
    CONSTRAINT variant_beta_class_check CHECK ((beta_class = ANY (ARRAY['b0'::text, 'b+'::text, 'b++'::text, 'var'::text, 'alpha'::text])))
);


ALTER TABLE public.variant OWNER TO globin_owner;

--
-- Name: COLUMN variant.genome_build; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.variant.genome_build IS 'assembly for g_start / g_end';


--
-- Name: COLUMN variant.beta_class; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.variant.beta_class IS 'b0 / b+ / b++ for thalassemia alleles, var = structural variant, alpha = HBA2. Read live by the LIMS when a report is issued';


--
-- Name: COLUMN variant.comment_code; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON COLUMN public.variant.comment_code IS 'interpretive comment printed on the report, read live by the LIMS';


--
-- Name: variant_citation; Type: TABLE; Schema: public; Owner: globin_owner
--

CREATE TABLE public.variant_citation (
    citation_id integer NOT NULL,
    variant_id text NOT NULL,
    lit_ref text NOT NULL,
    note text,
    added_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE public.variant_citation OWNER TO globin_owner;

--
-- Name: TABLE variant_citation; Type: COMMENT; Schema: public; Owner: globin_owner
--

COMMENT ON TABLE public.variant_citation IS 'soft link to variant, no FK (loaded by the literature script)';


--
-- Name: variant_citation_citation_id_seq; Type: SEQUENCE; Schema: public; Owner: globin_owner
--

CREATE SEQUENCE public.variant_citation_citation_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.variant_citation_citation_id_seq OWNER TO globin_owner;

--
-- Name: variant_citation_citation_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: globin_owner
--

ALTER SEQUENCE public.variant_citation_citation_id_seq OWNED BY public.variant_citation.citation_id;


--
-- Name: audit_log audit_id; Type: DEFAULT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.audit_log ALTER COLUMN audit_id SET DEFAULT nextval('public.audit_log_audit_id_seq'::regclass);


--
-- Name: report_finding finding_id; Type: DEFAULT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.report_finding ALTER COLUMN finding_id SET DEFAULT nextval('public.report_finding_finding_id_seq'::regclass);


--
-- Name: variant_citation citation_id; Type: DEFAULT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.variant_citation ALTER COLUMN citation_id SET DEFAULT nextval('public.variant_citation_citation_id_seq'::regclass);


--
-- Data for Name: analyte_threshold; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.analyte_threshold (analyte, units, flag_low, flag_high, flag_text) FROM stdin;
HbF	%	\N	2.00	HbF raised
HbS	%	\N	0.10	HbS present
HbA2	%	1.80	3.80	HbA2 raised, consider beta-thalassemia trait
\.


--
-- Data for Name: audit_log; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.audit_log (audit_id, changed_at, db_user, op, variant_id, column_name, old_value, new_value) FROM stdin;
1	2026-04-14 17:22:10+00	bpatel	UPDATE	HBV-0098	common_name	Hb Osu-Christiansborg	Hb Osu Christiansborg
2	2026-04-14 17:22:17+00	bpatel	UPDATE	HBV-0092	common_name	Hb Riverdale Bronx	Hb Riverdale-Bronx
3	2026-04-14 17:22:24+00	bpatel	UPDATE	HBV-0180	common_name	Hb N Baltimore	Hb N-Baltimore
4	2026-05-06 13:07:31+00	bpatel	UPDATE	HBV-0196	comment_code	C02	C05
5	2026-05-06 13:08:31+00	bpatel	UPDATE	HBV-0169	comment_code	C02	C03
6	2026-05-06 13:09:31+00	bpatel	UPDATE	HBV-0179	comment_code	C02	C03
7	2026-05-06 13:10:31+00	bpatel	UPDATE	HBV-0068	comment_code	C02	C04
8	2026-05-06 13:11:31+00	bpatel	UPDATE	HBV-0076	comment_code	C02	C04
9	2026-05-27 18:38:02+00	bpatel	UPDATE	HBV-0006	beta_class	b+	b++
10	2026-05-27 18:39:02+00	bpatel	UPDATE	HBV-0027	beta_class	b+	b++
11	2026-06-29 18:41:17.40281+00	bpatel	INSERT	HBV-0199	\N	\N	\N
12	2026-06-29 18:41:17.40281+00	bpatel	INSERT	HBV-0200	\N	\N	\N
13	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0001	hgvs_p	p.Glu7Val	p.(Glu7Val)
14	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0002	hgvs_p	p.Glu7Lys	p.(Glu7Lys)
15	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0003	hgvs_p	p.Glu27Lys	p.(Glu27Lys)
16	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0004	hgvs_p	p.Glu122Gln	p.(Glu122Gln)
17	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0005	hgvs_p	p.Glu122Lys	p.(Glu122Lys)
18	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0008	hgvs_p	p.Glu122Ter	p.(Glu122Ter)
19	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0009	hgvs_p	p.Met1?	p.(Met1?)
20	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0011	hgvs_p	p.Gly17Asp	p.(Gly17Asp)
21	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0013	hgvs_p	p.His93Tyr	p.(His93Tyr)
22	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0014	hgvs_p	p.Phe42LeufsTer19	p.(Phe42LeufsTer19)
23	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0016	hgvs_p	p.Gly30=	p.(Gly30=)
24	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0017	hgvs_p	p.Ser10ValfsTer14	p.(Ser10ValfsTer14)
25	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0018	hgvs_p	p.Ala71Asp	p.(Ala71Asp)
26	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0020	hgvs_p	p.Pro6ArgfsTer17	p.(Pro6ArgfsTer17)
27	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0021	hgvs_p	p.Val68Glu	p.(Val68Glu)
28	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0022	hgvs_p	p.Trp16Ter	p.(Trp16Ter)
29	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0023	hgvs_p	p.Trp16Ter	p.(Trp16Ter)
30	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0024	hgvs_p	p.Leu29ProfsTer16	p.(Leu29ProfsTer16)
31	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0029	hgvs_p	p.Lys62Glu	p.(Lys62Glu)
32	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0030	hgvs_p	p.Lys18ArgfsTer2	p.(Lys18ArgfsTer2)
33	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0032	hgvs_p	p.Glu27Ter	p.(Glu27Ter)
34	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0033	hgvs_p	p.Trp38Ter	p.(Trp38Ter)
35	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0034	hgvs_p	p.Asp100Asn	p.(Asp100Asn)
36	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0037	hgvs_p	p.Gly47Glu	p.(Gly47Glu)
37	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0040	hgvs_p	p.Met1?	p.(Met1?)
38	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0044	hgvs_p	p.His147Pro	p.(His147Pro)
39	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0046	hgvs_p	p.Tyr146His	p.(Tyr146His)
40	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0047	hgvs_p	p.Asn103Ser	p.(Asn103Ser)
41	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0048	hgvs_p	p.Gly120Asp	p.(Gly120Asp)
42	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0053	hgvs_p	p.Leu142Arg	p.(Leu142Arg)
43	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0054	hgvs_p	p.Met1?	p.(Met1?)
44	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0056	hgvs_p	p.Gly75Val	p.(Gly75Val)
45	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0057	hgvs_p	p.Leu89Pro	p.(Leu89Pro)
46	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0058	hgvs_p	p.Leu97AlafsTer6	p.(Leu97AlafsTer6)
47	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0059	hgvs_p	p.Val68Ala	p.(Val68Ala)
48	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0060	hgvs_p	p.Asn58Lys	p.(Asn58Lys)
49	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0061	hgvs_p	p.Ser73LysfsTer2	p.(Ser73LysfsTer2)
50	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0062	hgvs_p	p.Ter143TyrextTer32	p.(Ter143TyrextTer32)
51	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0064	hgvs_p	p.Glu23Ter	p.(Glu23Ter)
52	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0065	hgvs_p	p.Glu122Val	p.(Glu122Val)
53	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0069	hgvs_p	p.Tyr36Phe	p.(Tyr36Phe)
54	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0072	hgvs_p	p.Leu89Arg	p.(Leu89Arg)
55	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0073	hgvs_p	p.Gln40Lys	p.(Gln40Lys)
56	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0074	hgvs_p	p.Val114Glu	p.(Val114Glu)
57	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0078	hgvs_p	p.Met1?	p.(Met1?)
58	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0080	hgvs_p	p.Val68AlafsTer5	p.(Val68AlafsTer5)
59	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0081	hgvs_p	p.Gly25=	p.(Gly25=)
60	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0082	hgvs_p	p.Ser90Asn	p.(Ser90Asn)
61	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0083	hgvs_p	p.Lys18Ter	p.(Lys18Ter)
62	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0084	hgvs_p	p.His78Asp	p.(His78Asp)
63	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0085	hgvs_p	p.Glu8Gly	p.(Glu8Gly)
64	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0088	hgvs_p	p.Glu8del	p.(Glu8del)
65	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0089	hgvs_p	p.Phe43Ser	p.(Phe43Ser)
66	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0090	hgvs_p	p.Leu82Arg	p.(Leu82Arg)
67	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0091	hgvs_p	p.Asp100Ala	p.(Asp100Ala)
68	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0093	hgvs_p	p.Asp74Val	p.(Asp74Val)
69	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0094	hgvs_p	p.Ala28Asp	p.(Ala28Asp)
70	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0095	hgvs_p	p.Phe43Leu	p.(Phe43Leu)
71	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0096	hgvs_p	p.Val99Gly	p.(Val99Gly)
72	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0097	hgvs_p	p.His147Leu	p.(His147Leu)
73	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0099	hgvs_p	p.Pro125Arg	p.(Pro125Arg)
74	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0100	hgvs_p	p.Phe104Leu	p.(Phe104Leu)
75	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0101	hgvs_p	p.Leu15Arg	p.(Leu15Arg)
76	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0102	hgvs_p	p.Ala28Ser	p.(Ala28Ser)
77	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0103	hgvs_p	p.His147Asp	p.(His147Asp)
78	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0104	hgvs_p	p.Gln40Ter	p.(Gln40Ter)
79	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0105	hgvs_p	p.His98Leu	p.(His98Leu)
80	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0106	hgvs_p	p.Glu23Ala	p.(Glu23Ala)
81	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0108	hgvs_p	p.Ala77Asp	p.(Ala77Asp)
82	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0092	hgvs_p	p.Gly25Arg	p.(Gly25Arg)
83	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0068	hgvs_p	p.Gly75Asp	p.(Gly75Asp)
84	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0076	hgvs_p	p.Ala116Pro	p.(Ala116Pro)
85	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0109	hgvs_p	p.Phe46LeufsTer16	p.(Phe46LeufsTer16)
86	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0110	hgvs_p	p.Trp38GlyfsTer24	p.(Trp38GlyfsTer24)
87	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0111	hgvs_p	p.Ala139Pro	p.(Ala139Pro)
88	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0112	hgvs_p	p.Asn109Lys	p.(Asn109Lys)
89	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0113	hgvs_p	p.Gly57Arg	p.(Gly57Arg)
90	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0115	hgvs_p	p.Asp95Asn	p.(Asp95Asn)
91	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0116	hgvs_p	p.Val112Phe	p.(Val112Phe)
92	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0117	hgvs_p	p.Asn103Thr	p.(Asn103Thr)
93	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0118	hgvs_p	p.Ser10ValfsTer14	p.(Ser10ValfsTer14)
94	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0119	hgvs_p	p.Ala143Asp	p.(Ala143Asp)
95	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0120	hgvs_p	p.Thr88Lys	p.(Thr88Lys)
96	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0121	hgvs_p	p.Val110Met	p.(Val110Met)
97	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0122	hgvs_p	p.Asn69Lys	p.(Asn69Lys)
98	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0123	hgvs_p	p.His144Gln	p.(His144Gln)
99	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0126	hgvs_p	p.His64Arg	p.(His64Arg)
100	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0127	hgvs_p	p.Tyr146Asn	p.(Tyr146Asn)
101	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0129	hgvs_p	p.Gly70Ser	p.(Gly70Ser)
102	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0130	hgvs_p	p.Glu91Lys	p.(Glu91Lys)
103	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0131	hgvs_p	p.Phe42LeufsTer19	p.(Phe42LeufsTer19)
104	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0132	hgvs_p	p.Gly60Asp	p.(Gly60Asp)
105	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0133	hgvs_p	p.Asp74Asn	p.(Asp74Asn)
106	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0134	hgvs_p	p.Gly57Asp	p.(Gly57Asp)
107	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0135	hgvs_p	p.Asp48Asn	p.(Asp48Asn)
108	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0136	hgvs_p	p.Gly84Asp	p.(Gly84Asp)
109	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0138	hgvs_p	p.Arg105Ser	p.(Arg105Ser)
110	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0139	hgvs_p	p.Cys94Arg	p.(Cys94Arg)
111	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0140	hgvs_p	p.His93Pro	p.(His93Pro)
112	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0142	hgvs_p	p.Arg41Lys	p.(Arg41Lys)
113	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0143	hgvs_p	p.His118Arg	p.(His118Arg)
114	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0144	hgvs_p	p.Glu7GlyfsTer13	p.(Glu7GlyfsTer13)
115	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0145	hgvs_p	p.Asn81Lys	p.(Asn81Lys)
116	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0147	hgvs_p	p.Ter143SerextTer32	p.(Ter143SerextTer32)
117	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0148	hgvs_p	p.Gly84AlafsTer6	p.(Gly84AlafsTer6)
118	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0149	hgvs_p	p.Glu8del	p.(Glu8del)
119	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0150	hgvs_p	p.Leu126Pro	p.(Leu126Pro)
120	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0151	hgvs_p	p.Val99Met	p.(Val99Met)
121	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0152	hgvs_p	p.Asp48His	p.(Asp48His)
122	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0153	hgvs_p	p.Asn109Asp	p.(Asn109Asp)
123	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0154	hgvs_p	p.Leu29Pro	p.(Leu29Pro)
124	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0155	hgvs_p	p.Ter143GluextTer32	p.(Ter143GluextTer32)
125	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0156	hgvs_p	p.Leu92Pro	p.(Leu92Pro)
126	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0157	hgvs_p	p.Ter143LysextTer32	p.(Ter143LysextTer32)
127	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0158	hgvs_p	p.Glu44Ala	p.(Glu44Ala)
128	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0159	hgvs_p	p.Leu15Pro	p.(Leu15Pro)
129	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0160	hgvs_p	p.Lys121Glu	p.(Lys121Glu)
130	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0162	hgvs_p	p.Lys9ValfsTer14	p.(Lys9ValfsTer14)
131	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0163	hgvs_p	p.Ter143GlnextTer32	p.(Ter143GlnextTer32)
132	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0164	hgvs_p	p.Phe43LeufsTer19	p.(Phe43LeufsTer19)
133	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0165	hgvs_p	p.Val127Glu	p.(Val127Glu)
134	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0166	hgvs_p	p.Ser10Cys	p.(Ser10Cys)
135	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0167	hgvs_p	p.Glu23Lys	p.(Glu23Lys)
136	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0168	hgvs_p	p.Pro52Arg	p.(Pro52Arg)
137	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0170	hgvs_p	p.His144Pro	p.(His144Pro)
138	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0171	hgvs_p	p.Ala141Asp	p.(Ala141Asp)
139	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0172	hgvs_p	p.Thr13LeufsTer7	p.(Thr13LeufsTer7)
140	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0174	hgvs_p	p.Arg31Ser	p.(Arg31Ser)
141	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0175	hgvs_p	p.Asp95His	p.(Asp95His)
142	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0176	hgvs_p	p.Ser73LysfsTer2	p.(Ser73LysfsTer2)
143	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0177	hgvs_p	p.Lys83Asn	p.(Lys83Asn)
144	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0178	hgvs_p	p.Trp38Ser	p.(Trp38Ser)
145	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0181	hgvs_p	p.Gly65Asp	p.(Gly65Asp)
146	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0182	hgvs_p	p.Lys62Asn	p.(Lys62Asn)
147	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0183	hgvs_p	p.Tyr146Cys	p.(Tyr146Cys)
148	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0184	hgvs_p	p.Asp100His	p.(Asp100His)
149	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0185	hgvs_p	p.His144Arg	p.(His144Arg)
150	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0186	hgvs_p	p.His98Gln	p.(His98Gln)
151	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0187	hgvs_p	p.Phe72Ser	p.(Phe72Ser)
152	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0188	hgvs_p	p.Glu7Ala	p.(Glu7Ala)
153	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0189	hgvs_p	p.Leu29Gln	p.(Leu29Gln)
154	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0194	hgvs_p	p.His64Tyr	p.(His64Tyr)
155	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0195	hgvs_p	p.Gly137Asp	p.(Gly137Asp)
156	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0197	hgvs_p	p.Arg31Thr	p.(Arg31Thr)
157	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0199	hgvs_p	p.Gln132Glu	p.(Gln132Glu)
158	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0200	hgvs_p	p.Lys133Gln	p.(Lys133Gln)
159	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0098	hgvs_p	p.Asp53Asn	p.(Asp53Asn)
160	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0180	hgvs_p	p.Lys96Glu	p.(Lys96Glu)
161	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0196	hgvs_p	p.Lys83Thr	p.(Lys83Thr)
162	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0169	hgvs_p	p.Trp38Arg	p.(Trp38Arg)
163	2026-07-09 20:03:41.11883+00	mprice	UPDATE	HBV-0179	hgvs_p	p.Gly108Arg	p.(Gly108Arg)
164	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0007	g_end	5248388	5227158
165	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0007	g_start	5248388	5227158
166	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0007	genome_build	GRCh37	GRCh38
167	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0010	g_end	5248155	5226925
168	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0010	g_start	5248155	5226925
169	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0010	genome_build	GRCh37	GRCh38
170	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0012	g_end	5248388	5227158
171	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0012	g_start	5248388	5227158
172	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0012	genome_build	GRCh37	GRCh38
173	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0015	g_end	5248329	5227099
174	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0015	g_start	5248329	5227099
175	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0015	genome_build	GRCh37	GRCh38
176	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0019	g_end	5247806	5226576
177	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0019	g_start	5247806	5226576
178	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0019	genome_build	GRCh37	GRCh38
179	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0025	g_end	5247062	5225832
180	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0025	g_start	5247062	5225832
181	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0025	genome_build	GRCh37	GRCh38
182	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0026	g_end	5248329	5227099
183	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0026	g_start	5248329	5227099
184	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0026	genome_build	GRCh37	GRCh38
185	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0028	g_end	5246718	5225488
186	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0028	g_start	5246718	5225488
187	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0028	genome_build	GRCh37	GRCh38
188	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0031	g_end	5246718	5225488
189	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0031	g_start	5246718	5225488
190	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0031	genome_build	GRCh37	GRCh38
191	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0035	g_end	5247153	5225923
192	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0035	g_start	5247153	5225923
193	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0035	genome_build	GRCh37	GRCh38
194	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0036	g_end	5248402	5227172
195	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0036	g_start	5248402	5227172
196	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0036	genome_build	GRCh37	GRCh38
197	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0038	g_end	5248387	5227157
198	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0038	g_start	5248387	5227157
199	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0038	genome_build	GRCh37	GRCh38
200	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0039	g_end	5248050	5226820
201	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0039	g_start	5248050	5226820
202	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0039	genome_build	GRCh37	GRCh38
203	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0041	g_end	5246957	5225727
204	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0041	g_start	5246957	5225727
205	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0041	genome_build	GRCh37	GRCh38
206	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0042	g_end	5248331	5227101
207	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0042	g_start	5248331	5227101
208	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0042	genome_build	GRCh37	GRCh38
209	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0043	g_end	5246970	5225740
210	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0043	g_start	5246970	5225740
211	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0043	genome_build	GRCh37	GRCh38
212	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0045	g_end	5246715	5225485
213	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0045	g_start	5246715	5225485
214	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0045	genome_build	GRCh37	GRCh38
215	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0049	g_end	5248158	5226928
216	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0049	g_start	5248158	5226928
217	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0049	genome_build	GRCh37	GRCh38
218	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0050	g_end	5248389	5227159
219	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0050	g_start	5248389	5227159
220	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0050	genome_build	GRCh37	GRCh38
221	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0051	g_end	5248158	5226928
222	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0051	g_start	5248158	5226928
223	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0051	genome_build	GRCh37	GRCh38
224	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0052	g_end	5246958	5225728
225	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0052	g_start	5246958	5225728
226	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0052	genome_build	GRCh37	GRCh38
227	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0001	g_end	5248232	5227002
228	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0001	g_start	5248232	5227002
229	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0001	genome_build	GRCh37	GRCh38
230	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0027	g_end	5248269	5227039
231	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0027	g_start	5248269	5227039
232	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0027	genome_build	GRCh37	GRCh38
233	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0055	g_end	5248393	5227163
234	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0055	g_start	5248393	5227163
235	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0055	genome_build	GRCh37	GRCh38
236	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0063	g_end	5248331	5227101
237	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0063	g_start	5248331	5227101
238	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0063	genome_build	GRCh37	GRCh38
239	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0066	g_end	5248158	5226928
240	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0066	g_start	5248158	5226928
241	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0066	genome_build	GRCh37	GRCh38
242	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0067	g_end	5246717	5225487
243	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0067	g_start	5246717	5225487
244	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0067	genome_build	GRCh37	GRCh38
245	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0070	g_end	5246959	5225729
246	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0070	g_start	5246959	5225729
247	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0070	genome_build	GRCh37	GRCh38
248	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0071	g_end	5246958	5225728
249	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0071	g_start	5246958	5225728
250	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0071	genome_build	GRCh37	GRCh38
251	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0075	g_end	5248280	5227050
252	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0075	g_start	5248280	5227050
253	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0075	genome_build	GRCh37	GRCh38
254	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0077	g_end	5248332	5227102
255	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0077	g_start	5248332	5227102
256	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0077	genome_build	GRCh37	GRCh38
257	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0079	g_end	5248155	5226925
258	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0079	g_start	5248155	5226925
259	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0079	genome_build	GRCh37	GRCh38
260	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0086	g_end	5248155	5226925
261	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0086	g_start	5248155	5226925
262	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0086	genome_build	GRCh37	GRCh38
263	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0107	g_end	5248389	5227159
264	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0107	g_start	5248389	5227159
265	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0107	genome_build	GRCh37	GRCh38
266	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0056	g_end	5247898	5226668
267	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0056	g_start	5247898	5226668
268	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0056	genome_build	GRCh37	GRCh38
269	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0114	g_end	5246959	5225729
270	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0114	g_start	5246959	5225729
271	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0114	genome_build	GRCh37	GRCh38
272	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0124	g_end	5248330	5227100
273	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0124	g_start	5248330	5227100
274	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0124	genome_build	GRCh37	GRCh38
275	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0125	g_end	5246963	5225733
276	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0125	g_start	5246963	5225733
277	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0125	genome_build	GRCh37	GRCh38
278	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0128	g_end	5248159	5226929
279	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0128	g_start	5248159	5226929
280	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0128	genome_build	GRCh37	GRCh38
281	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0137	g_end	5248044	5226814
282	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0137	g_start	5248044	5226814
283	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0137	genome_build	GRCh37	GRCh38
284	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0141	g_end	5248154	5226924
285	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0141	g_start	5248154	5226924
286	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0141	genome_build	GRCh37	GRCh38
287	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0146	g_end	5247102	5225872
288	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0146	g_start	5247102	5225872
289	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0146	genome_build	GRCh37	GRCh38
290	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0161	g_end	5248030	5226800
291	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0161	g_start	5248030	5226800
292	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0161	genome_build	GRCh37	GRCh38
293	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0173	g_end	5248031	5226801
294	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0173	g_start	5248031	5226801
295	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0173	genome_build	GRCh37	GRCh38
296	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0190	g_end	5248030	5226800
297	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0190	g_start	5248030	5226800
298	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0190	genome_build	GRCh37	GRCh38
299	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0191	g_end	5248388	5227158
300	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0191	g_start	5248388	5227158
301	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0191	genome_build	GRCh37	GRCh38
302	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0192	g_end	5248391	5227161
303	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0192	g_start	5248391	5227161
304	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0192	genome_build	GRCh37	GRCh38
305	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0198	g_end	5248159	5226929
306	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0198	g_start	5248159	5226929
307	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0198	genome_build	GRCh37	GRCh38
308	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0002	g_end	5248233	5227003
309	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0002	g_start	5248233	5227003
310	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0002	genome_build	GRCh37	GRCh38
311	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0003	g_end	5248173	5226943
312	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0003	g_start	5248173	5226943
313	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0003	genome_build	GRCh37	GRCh38
314	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0004	g_end	5246908	5225678
315	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0004	g_start	5246908	5225678
316	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0004	genome_build	GRCh37	GRCh38
317	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0005	g_end	5246908	5225678
318	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0005	g_start	5246908	5225678
319	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0005	genome_build	GRCh37	GRCh38
320	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0006	g_end	5248301	5227071
321	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0006	g_start	5248301	5227071
322	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0006	genome_build	GRCh37	GRCh38
323	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0008	g_end	5246908	5225678
324	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0008	g_start	5246908	5225678
325	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0008	genome_build	GRCh37	GRCh38
326	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0009	g_end	5248251	5227021
327	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0009	g_start	5248251	5227021
328	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0009	genome_build	GRCh37	GRCh38
329	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0011	g_end	5248202	5226972
330	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0011	g_start	5248202	5226972
331	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0011	genome_build	GRCh37	GRCh38
332	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0013	g_end	5247845	5226615
333	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0013	g_start	5247845	5226615
334	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0013	genome_build	GRCh37	GRCh38
335	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0014	g_end	5247998	5226768
336	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0014	g_start	5247995	5226765
337	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0014	genome_build	GRCh37	GRCh38
338	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0016	g_end	5248162	5226932
339	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0016	g_start	5248162	5226932
340	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0016	genome_build	GRCh37	GRCh38
341	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0017	g_end	5248225	5226995
342	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0017	g_start	5248225	5226995
343	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0017	genome_build	GRCh37	GRCh38
344	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0018	g_end	5247910	5226680
345	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0018	g_start	5247910	5226680
346	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0018	genome_build	GRCh37	GRCh38
347	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0020	g_end	5248235	5227005
348	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0020	g_start	5248234	5227004
349	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0020	genome_build	GRCh37	GRCh38
350	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0021	g_end	5247919	5226689
351	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0021	g_start	5247919	5226689
352	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0021	genome_build	GRCh37	GRCh38
353	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0022	g_end	5248205	5226975
354	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0022	g_start	5248205	5226975
355	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0022	genome_build	GRCh37	GRCh38
356	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0023	g_end	5248204	5226974
357	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0023	g_start	5248204	5226974
358	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0023	genome_build	GRCh37	GRCh38
359	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0024	g_end	5248167	5226937
360	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0024	g_start	5248167	5226937
361	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0024	genome_build	GRCh37	GRCh38
362	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0029	g_end	5247938	5226708
363	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0029	g_start	5247938	5226708
364	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0029	genome_build	GRCh37	GRCh38
365	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0030	g_end	5248201	5226971
366	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0030	g_start	5248201	5226971
367	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0030	genome_build	GRCh37	GRCh38
368	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0032	g_end	5248173	5226943
369	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0032	g_start	5248173	5226943
370	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0032	genome_build	GRCh37	GRCh38
371	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0033	g_end	5248009	5226779
372	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0033	g_start	5248009	5226779
373	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0033	genome_build	GRCh37	GRCh38
374	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0034	g_end	5247824	5226594
375	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0034	g_start	5247824	5226594
376	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0034	genome_build	GRCh37	GRCh38
377	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0037	g_end	5247982	5226752
378	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0037	g_start	5247982	5226752
379	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0037	genome_build	GRCh37	GRCh38
380	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0040	g_end	5248249	5227019
381	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0040	g_start	5248249	5227019
382	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0040	genome_build	GRCh37	GRCh38
383	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0044	g_end	5246832	5225602
384	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0044	g_start	5246832	5225602
385	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0044	genome_build	GRCh37	GRCh38
386	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0046	g_end	5246836	5225606
387	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0046	g_start	5246836	5225606
388	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0046	genome_build	GRCh37	GRCh38
389	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0047	g_end	5247814	5226584
390	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0047	g_start	5247814	5226584
391	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0047	genome_build	GRCh37	GRCh38
392	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0048	g_end	5246913	5225683
393	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0048	g_start	5246913	5225683
394	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0048	genome_build	GRCh37	GRCh38
395	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0053	g_end	5246847	5225617
396	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0053	g_start	5246847	5225617
397	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0053	genome_build	GRCh37	GRCh38
398	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0057	g_end	5247856	5226626
399	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0057	g_start	5247856	5226626
400	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0057	genome_build	GRCh37	GRCh38
401	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0058	g_end	5247837	5226607
402	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0058	g_start	5247836	5226606
403	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0058	genome_build	GRCh37	GRCh38
404	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0059	g_end	5247919	5226689
405	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0059	g_start	5247919	5226689
406	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0059	genome_build	GRCh37	GRCh38
407	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0060	g_end	5247948	5226718
408	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0060	g_start	5247948	5226718
409	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0060	genome_build	GRCh37	GRCh38
410	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0061	g_end	5247906	5226676
411	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0061	g_start	5247905	5226675
412	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0061	genome_build	GRCh37	GRCh38
413	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0064	g_end	5248185	5226955
414	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0064	g_start	5248185	5226955
415	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0064	genome_build	GRCh37	GRCh38
416	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0065	g_end	5246907	5225677
417	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0065	g_start	5246907	5225677
418	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0065	genome_build	GRCh37	GRCh38
419	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0069	g_end	5248015	5226785
420	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0069	g_start	5248015	5226785
421	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0069	genome_build	GRCh37	GRCh38
422	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0072	g_end	5247856	5226626
423	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0072	g_start	5247856	5226626
424	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0072	genome_build	GRCh37	GRCh38
425	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0073	g_end	5248004	5226774
426	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0073	g_start	5248004	5226774
427	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0073	genome_build	GRCh37	GRCh38
428	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0074	g_end	5246931	5225701
429	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0074	g_start	5246931	5225701
430	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0074	genome_build	GRCh37	GRCh38
431	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0078	g_end	5248250	5227020
432	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0078	g_start	5248250	5227020
433	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0078	genome_build	GRCh37	GRCh38
434	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0080	g_end	5247919	5226689
435	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0080	g_start	5247918	5226688
436	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0080	genome_build	GRCh37	GRCh38
437	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0081	g_end	5248177	5226947
438	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0081	g_start	5248177	5226947
439	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0081	genome_build	GRCh37	GRCh38
440	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0082	g_end	5247853	5226623
441	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0082	g_start	5247853	5226623
442	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0082	genome_build	GRCh37	GRCh38
443	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0083	g_end	5248200	5226970
444	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0083	g_start	5248200	5226970
445	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0083	genome_build	GRCh37	GRCh38
446	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0084	g_end	5247890	5226660
447	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0084	g_start	5247890	5226660
448	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0084	genome_build	GRCh37	GRCh38
449	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0085	g_end	5248229	5226999
450	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0085	g_start	5248229	5226999
451	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0085	genome_build	GRCh37	GRCh38
452	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0088	g_end	5248233	5227003
453	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0088	g_start	5248231	5227001
454	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0088	genome_build	GRCh37	GRCh38
455	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0089	g_end	5247994	5226764
456	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0089	g_start	5247994	5226764
457	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0089	genome_build	GRCh37	GRCh38
458	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0090	g_end	5247877	5226647
459	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0090	g_start	5247877	5226647
460	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0090	genome_build	GRCh37	GRCh38
461	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0091	g_end	5247823	5226593
462	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0091	g_start	5247823	5226593
463	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0091	genome_build	GRCh37	GRCh38
464	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0093	g_end	5247901	5226671
465	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0093	g_start	5247901	5226671
466	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0093	genome_build	GRCh37	GRCh38
467	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0094	g_end	5248169	5226939
468	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0094	g_start	5248169	5226939
469	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0094	genome_build	GRCh37	GRCh38
470	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0095	g_end	5247995	5226765
471	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0095	g_start	5247995	5226765
472	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0095	genome_build	GRCh37	GRCh38
473	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0096	g_end	5247826	5226596
474	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0096	g_start	5247826	5226596
475	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0096	genome_build	GRCh37	GRCh38
476	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0097	g_end	5246832	5225602
477	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0097	g_start	5246832	5225602
478	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0097	genome_build	GRCh37	GRCh38
479	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0099	g_end	5246898	5225668
480	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0099	g_start	5246898	5225668
481	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0099	genome_build	GRCh37	GRCh38
482	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0100	g_end	5247812	5226582
483	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0100	g_start	5247812	5226582
484	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0100	genome_build	GRCh37	GRCh38
485	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0101	g_end	5248208	5226978
486	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0101	g_start	5248208	5226978
487	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0101	genome_build	GRCh37	GRCh38
488	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0102	g_end	5248170	5226940
489	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0102	g_start	5248170	5226940
490	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0102	genome_build	GRCh37	GRCh38
491	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0103	g_end	5246833	5225603
492	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0103	g_start	5246833	5225603
493	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0103	genome_build	GRCh37	GRCh38
494	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0104	g_end	5248004	5226774
495	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0104	g_start	5248004	5226774
496	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0104	genome_build	GRCh37	GRCh38
497	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0105	g_end	5247829	5226599
498	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0105	g_start	5247829	5226599
499	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0105	genome_build	GRCh37	GRCh38
500	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0106	g_end	5248184	5226954
501	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0106	g_start	5248184	5226954
502	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0106	genome_build	GRCh37	GRCh38
503	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0108	g_end	5247892	5226662
504	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0108	g_start	5247892	5226662
505	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0108	genome_build	GRCh37	GRCh38
506	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0092	g_end	5248179	5226949
507	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0092	g_start	5248179	5226949
508	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0092	genome_build	GRCh37	GRCh38
509	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0068	g_end	5247898	5226668
510	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0068	g_start	5247898	5226668
511	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0068	genome_build	GRCh37	GRCh38
512	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0076	g_end	5246926	5225696
513	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0076	g_start	5246926	5225696
514	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0076	genome_build	GRCh37	GRCh38
515	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0109	g_end	5247988	5226758
516	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0109	g_start	5247988	5226758
517	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0109	genome_build	GRCh37	GRCh38
518	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0110	g_end	5248011	5226781
519	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0110	g_start	5248011	5226781
520	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0110	genome_build	GRCh37	GRCh38
521	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0111	g_end	5246857	5225627
522	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0111	g_start	5246857	5225627
523	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0111	genome_build	GRCh37	GRCh38
524	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0112	g_end	5246945	5225715
525	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0112	g_start	5246945	5225715
526	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0112	genome_build	GRCh37	GRCh38
527	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0113	g_end	5247953	5226723
528	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0113	g_start	5247953	5226723
529	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0113	genome_build	GRCh37	GRCh38
530	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0115	g_end	5247839	5226609
531	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0115	g_start	5247839	5226609
532	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0115	genome_build	GRCh37	GRCh38
533	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0116	g_end	5246938	5225708
534	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0116	g_start	5246938	5225708
535	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0116	genome_build	GRCh37	GRCh38
536	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0117	g_end	5247814	5226584
537	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0117	g_start	5247814	5226584
538	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0117	genome_build	GRCh37	GRCh38
539	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0118	g_end	5248225	5226995
540	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0118	g_start	5248224	5226994
541	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0118	genome_build	GRCh37	GRCh38
542	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0119	g_end	5246844	5225614
543	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0119	g_start	5246844	5225614
544	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0119	genome_build	GRCh37	GRCh38
545	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0120	g_end	5247859	5226629
546	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0120	g_start	5247859	5226629
547	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0120	genome_build	GRCh37	GRCh38
548	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0121	g_end	5246944	5225714
549	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0121	g_start	5246944	5225714
550	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0121	genome_build	GRCh37	GRCh38
551	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0123	g_end	5246840	5225610
552	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0123	g_start	5246840	5225610
553	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0123	genome_build	GRCh37	GRCh38
554	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0126	g_end	5247931	5226701
555	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0126	g_start	5247931	5226701
556	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0126	genome_build	GRCh37	GRCh38
557	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0127	g_end	5246836	5225606
558	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0127	g_start	5246836	5225606
559	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0127	genome_build	GRCh37	GRCh38
560	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0129	g_end	5247914	5226684
561	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0129	g_start	5247914	5226684
562	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0129	genome_build	GRCh37	GRCh38
563	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0130	g_end	5247851	5226621
564	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0130	g_start	5247851	5226621
565	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0130	genome_build	GRCh37	GRCh38
566	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0131	g_end	5247996	5226766
567	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0131	g_start	5247993	5226763
568	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0131	genome_build	GRCh37	GRCh38
569	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0133	g_end	5247902	5226672
570	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0133	g_start	5247902	5226672
571	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0133	genome_build	GRCh37	GRCh38
572	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0134	g_end	5247952	5226722
573	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0134	g_start	5247952	5226722
574	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0134	genome_build	GRCh37	GRCh38
575	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0135	g_end	5247980	5226750
576	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0135	g_start	5247980	5226750
577	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0135	genome_build	GRCh37	GRCh38
578	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0136	g_end	5247871	5226641
579	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0136	g_start	5247871	5226641
580	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0136	genome_build	GRCh37	GRCh38
581	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0138	g_end	5247807	5226577
582	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0138	g_start	5247807	5226577
583	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0138	genome_build	GRCh37	GRCh38
584	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0139	g_end	5247842	5226612
585	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0139	g_start	5247842	5226612
586	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0139	genome_build	GRCh37	GRCh38
587	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0140	g_end	5247844	5226614
588	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0140	g_start	5247844	5226614
589	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0140	genome_build	GRCh37	GRCh38
590	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0142	g_end	5248000	5226770
591	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0142	g_start	5248000	5226770
592	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0142	genome_build	GRCh37	GRCh38
593	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0143	g_end	5246919	5225689
594	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0143	g_start	5246919	5225689
595	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0143	genome_build	GRCh37	GRCh38
596	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0144	g_end	5248232	5227002
597	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0144	g_start	5248232	5227002
598	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0144	genome_build	GRCh37	GRCh38
599	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0145	g_end	5247879	5226649
600	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0145	g_start	5247879	5226649
601	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0145	genome_build	GRCh37	GRCh38
602	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0148	g_end	5247871	5226641
603	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0148	g_start	5247871	5226641
604	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0148	genome_build	GRCh37	GRCh38
605	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0149	g_end	5248230	5227000
606	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0149	g_start	5248228	5226998
607	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0149	genome_build	GRCh37	GRCh38
608	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0151	g_end	5247827	5226597
609	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0151	g_start	5247827	5226597
610	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0151	genome_build	GRCh37	GRCh38
611	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0153	g_end	5246947	5225717
612	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0153	g_start	5246947	5225717
613	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0153	genome_build	GRCh37	GRCh38
614	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0154	g_end	5248166	5226936
615	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0154	g_start	5248166	5226936
616	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0154	genome_build	GRCh37	GRCh38
617	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0156	g_end	5247847	5226617
618	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0156	g_start	5247847	5226617
619	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0156	genome_build	GRCh37	GRCh38
620	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0158	g_end	5247991	5226761
621	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0158	g_start	5247991	5226761
622	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0158	genome_build	GRCh37	GRCh38
623	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0159	g_end	5248208	5226978
624	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0159	g_start	5248208	5226978
625	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0159	genome_build	GRCh37	GRCh38
626	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0160	g_end	5246911	5225681
627	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0160	g_start	5246911	5225681
628	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0160	genome_build	GRCh37	GRCh38
629	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0162	g_end	5248227	5226997
630	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0162	g_start	5248226	5226996
631	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0162	genome_build	GRCh37	GRCh38
632	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0164	g_end	5247996	5226766
633	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0164	g_start	5247996	5226766
634	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0164	genome_build	GRCh37	GRCh38
635	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0165	g_end	5246892	5225662
636	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0165	g_start	5246892	5225662
637	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0165	genome_build	GRCh37	GRCh38
638	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0166	g_end	5248223	5226993
639	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0166	g_start	5248223	5226993
640	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0166	genome_build	GRCh37	GRCh38
641	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0167	g_end	5248185	5226955
642	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0167	g_start	5248185	5226955
643	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0167	genome_build	GRCh37	GRCh38
644	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0168	g_end	5247967	5226737
645	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0168	g_start	5247967	5226737
646	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0168	genome_build	GRCh37	GRCh38
647	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0170	g_end	5246841	5225611
648	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0170	g_start	5246841	5225611
649	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0170	genome_build	GRCh37	GRCh38
650	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0171	g_end	5246850	5225620
651	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0171	g_start	5246850	5225620
652	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0171	genome_build	GRCh37	GRCh38
653	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0172	g_end	5248217	5226987
654	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0172	g_start	5248217	5226987
655	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0172	genome_build	GRCh37	GRCh38
656	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0174	g_end	5248029	5226799
657	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0174	g_start	5248029	5226799
658	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0174	genome_build	GRCh37	GRCh38
659	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0175	g_end	5247839	5226609
660	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0175	g_start	5247839	5226609
661	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0175	genome_build	GRCh37	GRCh38
662	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0176	g_end	5247905	5226675
663	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0176	g_start	5247905	5226675
664	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0176	genome_build	GRCh37	GRCh38
665	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0177	g_end	5247873	5226643
666	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0177	g_start	5247873	5226643
667	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0177	genome_build	GRCh37	GRCh38
668	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0178	g_end	5248009	5226779
669	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0178	g_start	5248009	5226779
670	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0178	genome_build	GRCh37	GRCh38
671	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0181	g_end	5247928	5226698
672	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0181	g_start	5247928	5226698
673	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0181	genome_build	GRCh37	GRCh38
674	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0182	g_end	5247936	5226706
675	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0182	g_start	5247936	5226706
676	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0182	genome_build	GRCh37	GRCh38
677	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0183	g_end	5246835	5225605
678	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0183	g_start	5246835	5225605
679	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0183	genome_build	GRCh37	GRCh38
680	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0184	g_end	5247824	5226594
681	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0184	g_start	5247824	5226594
682	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0184	genome_build	GRCh37	GRCh38
683	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0185	g_end	5246841	5225611
684	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0185	g_start	5246841	5225611
685	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0185	genome_build	GRCh37	GRCh38
686	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0186	g_end	5247828	5226598
687	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0186	g_start	5247828	5226598
688	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0186	genome_build	GRCh37	GRCh38
689	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0187	g_end	5247907	5226677
690	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0187	g_start	5247907	5226677
691	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0187	genome_build	GRCh37	GRCh38
692	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0188	g_end	5248232	5227002
693	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0188	g_start	5248232	5227002
694	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0188	genome_build	GRCh37	GRCh38
695	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0189	g_end	5248166	5226936
696	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0189	g_start	5248166	5226936
697	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0189	genome_build	GRCh37	GRCh38
698	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0194	g_end	5247932	5226702
699	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0194	g_start	5247932	5226702
700	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0194	genome_build	GRCh37	GRCh38
701	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0195	g_end	5246862	5225632
702	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0195	g_start	5246862	5225632
703	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0195	genome_build	GRCh37	GRCh38
704	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0197	g_end	5248160	5226930
705	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0197	g_start	5248160	5226930
706	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0197	genome_build	GRCh37	GRCh38
707	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0199	g_end	5246878	5225648
708	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0199	g_start	5246878	5225648
709	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0199	genome_build	GRCh37	GRCh38
710	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0200	g_end	5246875	5225645
711	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0200	g_start	5246875	5225645
712	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0200	genome_build	GRCh37	GRCh38
713	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0098	g_end	5247965	5226735
714	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0098	g_start	5247965	5226735
715	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0098	genome_build	GRCh37	GRCh38
716	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0180	g_end	5247836	5226606
717	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0180	g_start	5247836	5226606
718	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0180	genome_build	GRCh37	GRCh38
719	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0196	g_end	5247874	5226644
720	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0196	g_start	5247874	5226644
721	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0196	genome_build	GRCh37	GRCh38
722	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0169	g_end	5248010	5226780
723	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0169	g_start	5248010	5226780
724	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0169	genome_build	GRCh37	GRCh38
725	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0179	g_end	5246950	5225720
726	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0179	g_start	5246950	5225720
727	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0179	genome_build	GRCh37	GRCh38
728	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0087	g_end	223693	173694
729	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0087	g_start	223693	173694
730	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0087	genome_build	GRCh37	GRCh38
731	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0193	g_end	223012	173013
732	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0193	g_start	223008	173009
733	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0193	genome_build	GRCh37	GRCh38
734	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0054	g_end	222913	172914
735	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0054	g_start	222913	172914
736	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0054	genome_build	GRCh37	GRCh38
737	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0062	g_end	223599	173600
738	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0062	g_start	223599	173600
739	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0062	genome_build	GRCh37	GRCh38
740	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0122	g_end	223235	173236
741	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0122	g_start	223235	173236
742	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0122	genome_build	GRCh37	GRCh38
743	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0132	g_end	223207	173208
744	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0132	g_start	223207	173208
745	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0132	genome_build	GRCh37	GRCh38
746	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0147	g_end	223598	173599
747	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0147	g_start	223598	173599
748	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0147	genome_build	GRCh37	GRCh38
749	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0150	g_end	223547	173548
750	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0150	g_start	223547	173548
751	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0150	genome_build	GRCh37	GRCh38
752	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0152	g_end	223170	173171
753	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0152	g_start	223170	173171
754	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0152	genome_build	GRCh37	GRCh38
755	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0155	g_end	223597	173598
756	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0155	g_start	223597	173598
757	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0155	genome_build	GRCh37	GRCh38
758	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0157	g_end	223597	173598
759	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0157	g_start	223597	173598
760	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0157	genome_build	GRCh37	GRCh38
761	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0163	g_end	223597	173598
762	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0163	g_start	223597	173598
763	2026-07-14 21:42:26.902117+00	mprice	UPDATE	HBV-0163	genome_build	GRCh37	GRCh38
764	2026-07-16 18:05:11.310452+00	bpatel	UPDATE	HBV-0126	common_name	Hb Zurich	Hb Zürich
765	2026-07-16 18:07:18.319625+00	bpatel	UPDATE	HBV-0151	common_name	Hb Koln	Hb Köln
766	2026-07-16 18:09:25.328798+00	bpatel	UPDATE	HBV-0186	common_name	Hb Malmo	Hb Malmö
767	2026-07-16 18:11:32.337971+00	bpatel	UPDATE	HBV-0072	common_name	Hb Boras	Hb Borås
768	2026-07-16 18:13:39.347144+00	bpatel	UPDATE	HBV-0082	common_name	Hb Creteil	Hb Créteil
769	2026-07-16 18:15:46.356317+00	bpatel	UPDATE	HBV-0085	common_name	Hb G-San Jose	Hb G-San José
770	2026-07-21 22:10:04.113276+00	mprice	UPDATE	HBV-0128	beta_class	b+	b0
771	2026-07-21 22:10:04.113276+00	mprice	UPDATE	HBV-0198	beta_class	b+	b0
772	2026-07-21 22:10:04.113276+00	mprice	UPDATE	HBV-0049	beta_class	b+	b0
773	2026-07-21 22:10:04.113276+00	mprice	UPDATE	HBV-0051	beta_class	b+	b0
774	2026-07-21 22:10:04.113276+00	mprice	UPDATE	HBV-0066	beta_class	b+	b0
775	2026-07-21 22:10:04.113276+00	mprice	UPDATE	HBV-0086	beta_class	b+	b0
776	2026-07-21 22:10:04.113276+00	mprice	UPDATE	HBV-0079	beta_class	b+	b0
777	2026-07-21 22:10:04.113276+00	mprice	UPDATE	HBV-0010	beta_class	b+	b0
778	2026-07-21 22:10:04.113276+00	mprice	UPDATE	HBV-0141	beta_class	b+	b0
779	2026-07-23 13:52:10.604915+00	mmurray	UPDATE	HBV-0002	hgvs_c	c.19G>A	c.19G>T
780	2026-07-23 14:31:44.087326+00	mmurray	UPDATE	HBV-0002	hgvs_c	c.19G>T	c.19G>A
781	2026-08-03 13:05:22.731408+00	mprice	UPDATE	HBV-0141	beta_class	b0	b+
\.


--
-- Data for Name: comment_code; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.comment_code (code, report_text) FROM stdin;
C01	Beta-thalassemia allele. Class (b0, b+ or b++) is shown with the variant; partner testing is advised.
C02	Hemoglobin variant not expected to cause clinical disease in the heterozygote or with Hb S.
C03	Variant with reduced oxygen affinity. May present with cyanosis or mild anemia.
C05	High oxygen affinity variant. May present with erythrocytosis.
C06	M hemoglobin. Expect cyanosis from birth (alpha) or from about 3 to 6 months (beta).
C07	Causes a sickling disorder when inherited with Hb S. Partner testing and genetic counselling are advised.
C08	Structural variant with a thalassemia phenotype. Significant when inherited with a beta-thalassemia allele.
C09	Alpha-globin variant. Interpret with the alpha-globin deletion result.
C04	Unstable hemoglobin variant. Hemolysis possible, especially with infection or oxidant drugs.
\.


--
-- Data for Name: report; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.report (report_no, issued_at, client_code, test_code, hba2_pct, a2_flag, amends) FROM stdin;
R26-0001	2026-01-05 11:42:01	C-121	HPLC+DNA	2.7	N	\N
R26-0002	2026-01-05 12:49:47	C-131	HPLC	2.4	N	\N
R26-0003	2026-01-05 14:40:36	C-135	DNA	\N	\N	\N
R26-0004	2026-01-05 16:02:55	C-127	HPLC+DNA	\N	\N	\N
R26-0005	2026-01-06 09:13:02	C-107	HPLC	2.4	N	\N
R26-0006	2026-01-06 10:40:31	C-109	HPLC+DNA	3.0	N	\N
R26-0007	2026-01-06 12:50:25	C-140	DNA	\N	\N	\N
R26-0008	2026-01-06 14:35:00	C-103	HPLC	2.4	N	\N
R26-0009	2026-01-07 11:22:52	C-121	HPLC+DNA	4.4	Y	\N
R26-0010	2026-01-07 12:58:46	C-104	HPLC+DNA	4.5	Y	\N
R26-0011	2026-01-07 13:40:44	C-112	HPLC	3.2	N	\N
R26-0012	2026-01-07 14:25:06	C-126	DNA	\N	\N	\N
R26-0013	2026-01-07 16:10:20	C-118	DNA	\N	\N	\N
R26-0014	2026-01-08 13:15:59	C-126	HPLC+DNA	2.7	N	\N
R26-0015	2026-01-08 13:23:01	C-109	DNA	\N	\N	\N
R26-0016	2026-01-08 15:54:49	C-131	HPLC+DNA	2.8	N	\N
R26-0017	2026-01-09 09:02:01	C-140	HPLC+DNA	4.7	Y	\N
R26-0018	2026-01-09 10:23:38	C-107	HPLC+DNA	4.2	Y	\N
R26-0019	2026-01-09 10:52:23	C-135	HPLC+DNA	\N	\N	\N
R26-0020	2026-01-09 14:09:12	C-126	HPLC+DNA	2.7	N	\N
R26-0021	2026-01-09 14:33:12	C-118	DNA	\N	\N	\N
R26-0022	2026-01-12 09:48:43	C-118	HPLC+DNA	4.2	Y	\N
R26-0023	2026-01-12 11:00:37	C-112	HPLC+DNA	\N	\N	\N
R26-0024	2026-01-12 12:11:52	C-109	HPLC+DNA	3.1	N	\N
R26-0025	2026-01-12 13:43:40	C-121	HPLC+DNA	2.2	N	\N
R26-0026	2026-01-13 09:21:12	C-107	HPLC+DNA	2.9	N	\N
R26-0027	2026-01-13 10:38:12	C-135	HPLC+DNA	5.7	Y	\N
R26-0028	2026-01-13 11:46:25	C-126	HPLC+DNA	2.6	N	\N
R26-0029	2026-01-13 12:32:13	C-131	HPLC+DNA	2.7	N	\N
R26-0030	2026-01-14 09:38:15	C-112	HPLC+DNA	2.6	N	\N
R26-0031	2026-01-14 12:17:58	C-127	HPLC+DNA	5.0	Y	\N
R26-0032	2026-01-14 16:00:20	C-101	HPLC+DNA	3.1	N	\N
R26-0033	2026-01-14 16:20:37	C-107	HPLC	2.3	N	\N
R26-0034	2026-01-14 16:29:38	C-127	HPLC+DNA	5.6	Y	\N
R26-0035	2026-01-15 10:48:35	C-104	HPLC+DNA	5.0	Y	\N
R26-0036	2026-01-15 10:59:49	C-135	HPLC+DNA	4.2	Y	\N
R26-0037	2026-01-15 11:19:08	C-118	HPLC	2.2	N	\N
R26-0038	2026-01-15 15:34:17	C-126	HPLC	2.8	N	\N
R26-0039	2026-01-15 15:38:26	C-107	DNA	\N	\N	\N
R26-0040	2026-01-16 10:37:40	C-107	HPLC+DNA	2.4	N	\N
R26-0041	2026-01-16 11:41:57	C-135	DNA	\N	\N	\N
R26-0042	2026-01-16 11:43:02	C-107	DNA	\N	\N	\N
R26-0043	2026-01-16 12:59:30	C-112	HPLC	2.5	N	\N
R26-0044	2026-01-16 14:15:33	C-103	HPLC	2.7	N	\N
R26-0045	2026-01-16 15:42:56	C-118	HPLC+DNA	4.8	Y	\N
R26-0046	2026-01-20 10:53:48	C-114	DNA	\N	\N	\N
R26-0047	2026-01-20 11:35:44	C-114	HPLC+DNA	3.2	N	\N
R26-0048	2026-01-20 13:24:43	C-107	DNA	\N	\N	\N
R26-0049	2026-01-20 16:26:20	C-127	DNA	\N	\N	\N
R26-0050	2026-01-20 16:53:44	C-107	HPLC	3.0	N	\N
R26-0051	2026-01-21 09:16:17	C-104	DNA	\N	\N	\N
R26-0052	2026-01-21 09:50:40	C-103	HPLC+DNA	2.7	N	\N
R26-0053	2026-01-21 12:08:02	C-103	HPLC+DNA	2.7	N	\N
R26-0054	2026-01-21 13:26:21	C-103	HPLC+DNA	2.4	N	\N
R26-0055	2026-01-21 14:01:49	C-112	HPLC+DNA	4.2	Y	\N
R26-0056	2026-01-21 15:02:21	C-118	HPLC+DNA	5.1	Y	\N
R26-0057	2026-01-22 09:12:12	C-107	HPLC+DNA	3.1	N	\N
R26-0058	2026-01-22 10:47:34	C-118	HPLC+DNA	2.6	N	\N
R26-0059	2026-01-22 12:24:22	C-140	DNA	\N	\N	\N
R26-0060	2026-01-22 13:50:46	C-121	HPLC+DNA	2.3	N	\N
R26-0061	2026-01-22 14:07:01	C-126	HPLC+DNA	4.7	Y	\N
R26-0062	2026-01-22 14:44:41	C-112	HPLC	2.3	N	\N
R26-0063	2026-01-23 09:10:29	C-127	HPLC+DNA	\N	\N	\N
R26-0064	2026-01-23 13:48:57	C-118	HPLC+DNA	4.3	Y	\N
R26-0065	2026-01-23 14:17:19	C-126	DNA	\N	\N	\N
R26-0066	2026-01-26 10:22:03	C-112	HPLC	2.1	N	\N
R26-0067	2026-01-26 12:10:00	C-131	DNA	\N	\N	\N
R26-0068	2026-01-26 14:24:42	C-114	DNA	\N	\N	\N
R26-0069	2026-01-26 14:44:33	C-112	DNA	\N	\N	\N
R26-0070	2026-01-26 15:13:12	C-121	HPLC+DNA	2.4	N	\N
R26-0071	2026-01-26 16:24:13	C-114	DNA	\N	\N	\N
R26-0072	2026-01-27 11:07:18	C-118	HPLC+DNA	3.0	N	\N
R26-0073	2026-01-27 12:00:39	C-127	HPLC+DNA	4.8	Y	\N
R26-0074	2026-01-27 12:45:16	C-118	HPLC+DNA	4.1	Y	\N
R26-0075	2026-01-27 13:44:57	C-118	HPLC+DNA	\N	\N	\N
R26-0076	2026-01-27 16:06:04	C-127	HPLC+DNA	4.4	Y	\N
R26-0077	2026-01-28 11:17:35	C-103	DNA	\N	\N	\N
R26-0078	2026-01-28 13:25:49	C-107	HPLC	2.2	N	\N
R26-0079	2026-01-28 13:50:50	C-131	HPLC+DNA	4.6	Y	\N
R26-0080	2026-01-28 15:44:15	C-109	HPLC+DNA	4.0	Y	\N
R26-0081	2026-01-29 09:54:01	C-103	HPLC	2.6	N	\N
R26-0082	2026-01-29 09:57:29	C-127	HPLC+DNA	3.1	N	\N
R26-0083	2026-01-29 13:14:53	C-126	HPLC+DNA	\N	\N	\N
R26-0084	2026-01-29 13:56:51	C-118	HPLC+DNA	4.2	Y	\N
R26-0085	2026-01-29 14:50:05	C-101	HPLC+DNA	2.7	N	\N
R26-0086	2026-01-30 10:32:25	C-101	HPLC+DNA	3.0	N	\N
R26-0087	2026-01-30 11:21:36	C-135	HPLC+DNA	\N	\N	\N
R26-0088	2026-01-30 11:33:08	C-131	HPLC+DNA	2.8	N	\N
R26-0089	2026-01-30 15:43:34	C-104	HPLC+DNA	\N	\N	\N
R26-0090	2026-01-30 16:17:05	C-101	HPLC+DNA	2.7	N	\N
R26-0091	2026-01-30 16:29:59	C-103	DNA	\N	\N	\N
R26-0092	2026-02-02 10:48:02	C-112	HPLC+DNA	\N	\N	\N
R26-0093	2026-02-02 16:33:55	C-107	HPLC	2.7	N	\N
R26-0094	2026-02-03 10:12:22	C-118	HPLC	3.6	Y	\N
R26-0095	2026-02-03 10:46:36	C-135	DNA	\N	\N	\N
R26-0096	2026-02-03 11:59:37	C-109	DNA	\N	\N	\N
R26-0097	2026-02-03 12:06:41	C-114	HPLC+DNA	5.0	Y	\N
R26-0098	2026-02-03 13:30:27	C-121	HPLC	3.1	N	\N
R26-0099	2026-02-03 14:17:43	C-103	HPLC+DNA	2.5	N	\N
R26-0100	2026-02-03 15:24:21	C-131	HPLC+DNA	4.4	Y	\N
R26-0101	2026-02-04 14:04:29	C-127	HPLC+DNA	2.6	N	\N
R26-0102	2026-02-04 16:47:02	C-109	HPLC+DNA	2.9	N	\N
R26-0103	2026-02-05 13:12:55	C-114	HPLC+DNA	5.0	Y	\N
R26-0104	2026-02-05 13:48:23	C-121	HPLC+DNA	4.1	Y	\N
R26-0105	2026-02-06 12:07:11	C-107	HPLC	2.4	N	\N
R26-0106	2026-02-06 12:56:36	C-101	HPLC+DNA	3.3	N	\N
R26-0107	2026-02-06 14:24:55	C-131	HPLC	3.1	N	\N
R26-0108	2026-02-06 15:16:35	C-127	HPLC	2.7	N	\N
R26-0109	2026-02-09 09:23:55	C-135	HPLC	2.7	N	\N
R26-0110	2026-02-09 09:54:29	C-135	DNA	\N	\N	\N
R26-0332	2026-05-01 11:24:57	C-109	HPLC+DNA	\N	\N	\N
R26-0111	2026-02-10 09:57:32	C-127	HPLC+DNA	5.4	Y	\N
R26-0112	2026-02-10 10:14:10	C-127	DNA	\N	\N	\N
R26-0113	2026-02-10 10:25:01	C-118	DNA	\N	\N	\N
R26-0114	2026-02-10 12:38:22	C-126	DNA	\N	\N	\N
R26-0115	2026-02-10 14:27:55	C-103	DNA	\N	\N	\N
R26-0116	2026-02-10 16:31:29	C-109	HPLC+DNA	\N	\N	\N
R26-0117	2026-02-11 10:20:50	C-118	HPLC+DNA	5.5	Y	\N
R26-0118	2026-02-11 11:21:21	C-140	DNA	\N	\N	\N
R26-0119	2026-02-11 11:59:22	C-121	HPLC+DNA	5.5	Y	\N
R26-0120	2026-02-11 12:22:00	C-131	HPLC+DNA	\N	\N	\N
R26-0121	2026-02-11 13:22:11	C-104	HPLC+DNA	3.0	N	\N
R26-0122	2026-02-11 13:33:10	C-112	HPLC+DNA	5.3	Y	\N
R26-0123	2026-02-12 11:19:00	C-135	HPLC+DNA	2.2	N	\N
R26-0124	2026-02-12 14:02:24	C-140	DNA	\N	\N	\N
R26-0125	2026-02-12 15:56:08	C-114	HPLC+DNA	\N	\N	\N
R26-0126	2026-02-13 11:57:49	C-118	DNA	\N	\N	\N
R26-0127	2026-02-13 14:22:09	C-135	HPLC+DNA	2.6	N	\N
R26-0128	2026-02-13 16:12:23	C-131	HPLC+DNA	2.4	N	\N
R26-0129	2026-02-17 11:45:23	C-114	HPLC+DNA	2.7	N	\N
R26-0130	2026-02-17 16:03:20	C-112	HPLC	2.1	N	\N
R26-0131	2026-02-18 09:15:45	C-104	HPLC+DNA	2.5	N	\N
R26-0132	2026-02-18 09:39:30	C-135	DNA	\N	\N	\N
R26-0133	2026-02-18 10:28:01	C-103	HPLC	2.3	N	\N
R26-0134	2026-02-18 12:22:30	C-127	HPLC+DNA	3.2	N	\N
R26-0135	2026-02-18 15:37:36	C-104	HPLC+DNA	3.1	N	\N
R26-0136	2026-02-18 16:27:45	C-104	HPLC	2.7	N	\N
R26-0137	2026-02-19 09:30:10	C-112	HPLC+DNA	2.9	N	\N
R26-0138	2026-02-19 15:20:49	C-112	HPLC+DNA	4.4	Y	\N
R26-0139	2026-02-20 11:54:59	C-104	HPLC+DNA	5.2	Y	\N
R26-0140	2026-02-20 15:52:40	C-101	HPLC	3.0	N	\N
R26-0141	2026-02-23 11:52:54	C-107	HPLC	2.5	N	\N
R26-0142	2026-02-23 16:35:32	C-140	HPLC+DNA	2.5	N	\N
R26-0143	2026-02-24 09:46:02	C-103	HPLC	2.5	N	\N
R26-0144	2026-02-24 10:30:17	C-101	DNA	\N	\N	\N
R26-0145	2026-02-24 11:13:53	C-109	HPLC	2.6	N	\N
R26-0146	2026-02-24 12:37:31	C-140	HPLC	2.9	N	\N
R26-0147	2026-02-24 16:45:51	C-131	HPLC+DNA	\N	\N	\N
R26-0148	2026-02-25 10:44:00	C-101	HPLC+DNA	2.7	N	\N
R26-0149	2026-02-25 12:16:49	C-140	HPLC+DNA	5.8	Y	\N
R26-0150	2026-02-26 13:20:44	C-107	HPLC+DNA	4.6	Y	\N
R26-0151	2026-02-26 14:57:33	C-135	DNA	\N	\N	\N
R26-0152	2026-02-26 15:25:18	C-135	HPLC+DNA	4.0	Y	\N
R26-0153	2026-02-26 15:25:53	C-127	DNA	\N	\N	\N
R26-0154	2026-02-27 09:24:36	C-140	DNA	\N	\N	\N
R26-0155	2026-02-27 11:39:32	C-107	HPLC	3.0	N	\N
R26-0156	2026-02-27 12:18:40	C-114	DNA	\N	\N	\N
R26-0157	2026-02-27 12:20:12	C-109	HPLC	2.6	N	\N
R26-0158	2026-03-02 10:06:39	C-118	HPLC+DNA	\N	\N	\N
R26-0159	2026-03-02 10:27:38	C-126	HPLC	2.7	N	\N
R26-0160	2026-03-02 16:43:25	C-135	HPLC	3.0	N	\N
R26-0161	2026-03-03 11:03:27	C-140	HPLC+DNA	\N	\N	\N
R26-0162	2026-03-03 12:09:41	C-140	HPLC+DNA	5.3	Y	\N
R26-0163	2026-03-03 13:22:26	C-107	HPLC+DNA	2.9	N	\N
R26-0164	2026-03-03 16:45:38	C-107	HPLC+DNA	4.5	Y	\N
R26-0165	2026-03-04 11:23:18	C-109	DNA	\N	\N	\N
R26-0166	2026-03-04 14:11:26	C-109	HPLC+DNA	6.2	Y	\N
R26-0167	2026-03-04 15:53:16	C-112	DNA	\N	\N	\N
R26-0168	2026-03-05 09:05:22	C-135	HPLC+DNA	2.8	N	\N
R26-0169	2026-03-05 09:22:07	C-131	DNA	\N	\N	\N
R26-0170	2026-03-05 10:18:31	C-112	HPLC+DNA	\N	\N	\N
R26-0171	2026-03-05 12:56:00	C-135	DNA	\N	\N	\N
R26-0172	2026-03-05 16:40:28	C-131	HPLC+DNA	4.8	Y	\N
R26-0173	2026-03-06 12:09:19	C-140	HPLC+DNA	2.2	N	\N
R26-0174	2026-03-06 13:44:41	C-126	HPLC	2.7	N	\N
R26-0175	2026-03-06 13:58:06	C-101	HPLC	2.1	N	\N
R26-0176	2026-03-06 15:52:27	C-114	DNA	\N	\N	\N
R26-0177	2026-03-09 09:44:06	C-103	HPLC	2.6	N	\N
R26-0178	2026-03-09 12:26:12	C-118	HPLC+DNA	4.9	Y	\N
R26-0179	2026-03-09 12:59:58	C-103	HPLC	2.2	N	\N
R26-0180	2026-03-09 14:55:42	C-107	HPLC	3.0	N	\N
R26-0181	2026-03-09 15:55:36	C-114	HPLC+DNA	2.3	N	\N
R26-0182	2026-03-10 09:25:05	C-126	HPLC	2.5	N	\N
R26-0183	2026-03-10 10:26:41	C-135	HPLC	2.8	N	\N
R26-0184	2026-03-10 10:55:17	C-104	HPLC	2.4	N	\N
R26-0185	2026-03-10 14:54:05	C-135	HPLC	2.9	N	\N
R26-0186	2026-03-10 16:20:45	C-104	HPLC+DNA	2.9	N	\N
R26-0187	2026-03-11 10:46:33	C-121	HPLC+DNA	3.0	N	\N
R26-0188	2026-03-11 16:18:50	C-112	HPLC+DNA	3.0	N	\N
R26-0189	2026-03-12 10:41:28	C-140	HPLC+DNA	2.7	N	\N
R26-0190	2026-03-12 13:36:28	C-112	HPLC+DNA	2.9	N	\N
R26-0191	2026-03-12 14:18:19	C-127	HPLC	2.2	N	\N
R26-0192	2026-03-12 15:15:22	C-101	HPLC+DNA	\N	\N	\N
R26-0193	2026-03-13 09:48:53	C-112	HPLC+DNA	5.8	Y	\N
R26-0194	2026-03-13 13:51:22	C-140	HPLC	2.8	N	\N
R26-0195	2026-03-13 14:39:00	C-112	HPLC+DNA	\N	\N	\N
R26-0196	2026-03-13 15:47:02	C-127	HPLC	2.1	N	\N
R26-0197	2026-03-13 16:15:46	C-127	HPLC	2.8	N	\N
R26-0198	2026-03-16 10:57:55	C-103	HPLC+DNA	2.8	N	\N
R26-0199	2026-03-16 11:18:08	C-103	HPLC+DNA	\N	\N	\N
R26-0200	2026-03-16 11:50:10	C-127	HPLC+DNA	2.7	N	\N
R26-0201	2026-03-16 11:50:38	C-126	HPLC	3.1	N	\N
R26-0202	2026-03-16 13:11:46	C-126	HPLC	3.0	N	\N
R26-0203	2026-03-16 15:52:38	C-127	HPLC+DNA	5.4	Y	\N
R26-0204	2026-03-17 09:24:48	C-103	HPLC+DNA	2.4	N	\N
R26-0205	2026-03-17 09:33:22	C-135	DNA	\N	\N	\N
R26-0206	2026-03-17 09:54:24	C-112	HPLC+DNA	5.7	Y	\N
R26-0207	2026-03-18 09:15:07	C-121	HPLC	2.9	N	\N
R26-0208	2026-03-18 10:50:12	C-131	HPLC+DNA	2.1	N	\N
R26-0209	2026-03-18 12:00:50	C-101	HPLC	2.1	N	\N
R26-0210	2026-03-18 14:57:10	C-109	HPLC	3.1	N	\N
R26-0211	2026-03-19 11:56:25	C-121	DNA	\N	\N	\N
R26-0212	2026-03-19 15:02:46	C-126	HPLC+DNA	2.4	N	\N
R26-0213	2026-03-20 09:21:56	C-127	HPLC	3.2	N	\N
R26-0214	2026-03-20 13:11:03	C-127	HPLC+DNA	5.8	Y	\N
R26-0215	2026-03-20 13:52:18	C-107	DNA	\N	\N	\N
R26-0216	2026-03-20 16:29:03	C-121	HPLC+DNA	2.3	N	\N
R26-0217	2026-03-23 09:03:33	C-135	HPLC	3.0	N	\N
R26-0218	2026-03-23 12:03:16	C-112	DNA	\N	\N	\N
R26-0219	2026-03-23 12:48:47	C-135	HPLC	2.4	N	\N
R26-0220	2026-03-23 13:35:34	C-104	HPLC+DNA	\N	\N	\N
R26-0333	2026-05-01 12:08:02	C-140	DNA	\N	\N	\N
R26-0221	2026-03-24 09:08:13	C-140	HPLC+DNA	2.5	N	\N
R26-0222	2026-03-24 09:38:56	C-140	HPLC+DNA	4.6	Y	\N
R26-0223	2026-03-24 10:38:24	C-127	HPLC+DNA	3.3	N	\N
R26-0224	2026-03-24 11:12:49	C-112	HPLC+DNA	2.4	N	\N
R26-0225	2026-03-25 12:06:40	C-101	HPLC	2.2	N	\N
R26-0226	2026-03-25 16:51:24	C-127	HPLC	3.0	N	\N
R26-0227	2026-03-26 11:12:31	C-107	HPLC+DNA	2.8	N	\N
R26-0228	2026-03-26 11:53:41	C-118	HPLC+DNA	3.1	N	\N
R26-0229	2026-03-26 14:32:37	C-140	HPLC+DNA	2.4	N	\N
R26-0230	2026-03-26 14:38:07	C-118	DNA	\N	\N	\N
R26-0231	2026-03-26 15:04:10	C-101	HPLC+DNA	2.9	N	\N
R26-0232	2026-03-27 09:24:47	C-114	HPLC+DNA	4.1	Y	\N
R26-0233	2026-03-27 12:48:10	C-127	HPLC	2.1	N	\N
R26-0234	2026-03-30 12:58:57	C-126	HPLC+DNA	5.6	Y	\N
R26-0235	2026-03-30 13:04:29	C-104	HPLC+DNA	2.8	N	\N
R26-0236	2026-03-30 13:56:08	C-101	HPLC+DNA	2.8	N	\N
R26-0237	2026-03-30 13:58:33	C-127	HPLC+DNA	\N	\N	\N
R26-0238	2026-03-31 11:56:45	C-127	HPLC+DNA	\N	\N	\N
R26-0239	2026-03-31 12:17:07	C-107	DNA	\N	\N	\N
R26-0240	2026-03-31 13:56:23	C-104	HPLC+DNA	5.6	Y	\N
R26-0241	2026-04-01 12:21:58	C-127	HPLC+DNA	\N	\N	\N
R26-0242	2026-04-01 14:41:12	C-107	HPLC	2.2	N	\N
R26-0243	2026-04-01 16:03:45	C-131	DNA	\N	\N	\N
R26-0244	2026-04-02 09:20:07	C-103	HPLC+DNA	4.9	Y	\N
R26-0245	2026-04-02 09:28:34	C-109	HPLC	2.2	N	\N
R26-0246	2026-04-02 14:58:45	C-109	HPLC+DNA	\N	\N	\N
R26-0247	2026-04-03 11:12:07	C-114	HPLC+DNA	4.4	Y	\N
R26-0248	2026-04-03 12:53:46	C-131	DNA	\N	\N	\N
R26-0249	2026-04-03 14:57:31	C-104	HPLC	2.2	N	\N
R26-0250	2026-04-03 15:04:05	C-114	HPLC+DNA	\N	\N	\N
R26-0251	2026-04-06 10:40:51	C-114	HPLC	3.1	N	\N
R26-0252	2026-04-06 12:51:55	C-104	DNA	\N	\N	\N
R26-0253	2026-04-06 14:40:42	C-140	DNA	\N	\N	\N
R26-0254	2026-04-07 09:25:17	C-126	HPLC+DNA	\N	\N	\N
R26-0255	2026-04-07 09:51:50	C-118	DNA	\N	\N	\N
R26-0256	2026-04-07 11:43:35	C-127	DNA	\N	\N	\N
R26-0257	2026-04-07 16:40:40	C-103	HPLC+DNA	2.9	N	\N
R26-0258	2026-04-07 16:50:10	C-121	HPLC+DNA	2.7	N	\N
R26-0259	2026-04-08 13:59:50	C-127	DNA	\N	\N	\N
R26-0260	2026-04-08 14:31:05	C-114	HPLC+DNA	6.3	Y	\N
R26-0261	2026-04-08 15:46:32	C-126	HPLC	2.7	N	\N
R26-0262	2026-04-08 15:59:32	C-121	HPLC	2.6	N	\N
R26-0263	2026-04-08 16:46:09	C-140	HPLC	2.9	N	\N
R26-0264	2026-04-09 11:34:39	C-140	HPLC+DNA	\N	\N	\N
R26-0265	2026-04-09 11:51:31	C-101	DNA	\N	\N	\N
R26-0266	2026-04-09 13:45:44	C-104	HPLC+DNA	2.4	N	\N
R26-0267	2026-04-09 14:04:14	C-118	HPLC	3.0	N	\N
R26-0268	2026-04-09 15:46:28	C-118	HPLC	2.7	N	\N
R26-0269	2026-04-10 09:14:50	C-121	HPLC+DNA	4.8	Y	\N
R26-0270	2026-04-10 14:34:05	C-107	HPLC+DNA	4.8	Y	\N
R26-0271	2026-04-10 15:26:41	C-103	HPLC+DNA	3.0	N	\N
R26-0272	2026-04-10 16:50:54	C-107	DNA	\N	\N	\N
R26-0273	2026-04-13 10:46:31	C-107	HPLC+DNA	5.9	Y	\N
R26-0274	2026-04-13 10:58:45	C-140	HPLC+DNA	\N	\N	\N
R26-0275	2026-04-13 13:18:35	C-109	HPLC+DNA	4.1	Y	\N
R26-0276	2026-04-13 13:38:10	C-112	DNA	\N	\N	\N
R26-0277	2026-04-14 10:34:12	C-101	HPLC+DNA	5.9	Y	\N
R26-0278	2026-04-14 12:46:20	C-118	DNA	\N	\N	\N
R26-0279	2026-04-14 14:48:41	C-112	HPLC+DNA	2.6	N	\N
R26-0280	2026-04-14 16:20:07	C-109	DNA	\N	\N	\N
R26-0281	2026-04-14 16:40:33	C-101	HPLC	3.1	N	\N
R26-0282	2026-04-15 13:09:23	C-131	HPLC+DNA	3.2	N	\N
R26-0283	2026-04-15 15:44:14	C-101	HPLC+DNA	3.1	N	\N
R26-0284	2026-04-15 16:15:54	C-140	HPLC+DNA	4.9	Y	\N
R26-0285	2026-04-15 16:16:07	C-112	HPLC	2.8	N	\N
R26-0286	2026-04-16 10:44:01	C-127	HPLC+DNA	4.4	Y	\N
R26-0287	2026-04-16 11:21:36	C-126	HPLC	3.6	Y	\N
R26-0288	2026-04-16 13:38:11	C-109	HPLC	2.2	N	\N
R26-0289	2026-04-17 10:36:16	C-118	HPLC+DNA	3.3	N	\N
R26-0290	2026-04-17 14:00:00	C-104	HPLC	2.7	N	\N
R26-0291	2026-04-17 15:22:14	C-127	DNA	\N	\N	\N
R26-0292	2026-04-17 15:27:57	C-109	DNA	\N	\N	\N
R26-0293	2026-04-21 10:10:41	C-103	HPLC+DNA	6.2	Y	\N
R26-0294	2026-04-21 10:25:14	C-140	HPLC	2.7	N	\N
R26-0295	2026-04-21 11:35:18	C-114	HPLC+DNA	5.5	Y	\N
R26-0296	2026-04-21 15:21:22	C-135	HPLC	2.4	N	\N
R26-0297	2026-04-22 09:26:08	C-140	HPLC	2.8	N	\N
R26-0298	2026-04-22 11:41:14	C-118	HPLC	2.5	N	\N
R26-0299	2026-04-22 12:31:02	C-135	DNA	\N	\N	\N
R26-0300	2026-04-22 12:50:06	C-131	HPLC+DNA	2.9	N	\N
R26-0301	2026-04-22 13:19:16	C-109	HPLC+DNA	2.3	N	\N
R26-0302	2026-04-22 15:24:23	C-127	HPLC+DNA	5.1	Y	\N
R26-0303	2026-04-23 10:44:10	C-103	HPLC	3.1	N	\N
R26-0304	2026-04-23 14:24:45	C-114	HPLC+DNA	5.7	Y	\N
R26-0305	2026-04-24 09:16:36	C-112	HPLC+DNA	5.4	Y	\N
R26-0306	2026-04-24 10:24:47	C-127	HPLC+DNA	\N	\N	\N
R26-0307	2026-04-24 10:33:26	C-104	HPLC+DNA	4.9	Y	\N
R26-0308	2026-04-24 13:13:03	C-114	HPLC+DNA	2.9	N	\N
R26-0309	2026-04-24 13:48:04	C-101	HPLC	3.0	N	\N
R26-0310	2026-04-24 14:50:33	C-131	DNA	\N	\N	\N
R26-0311	2026-04-27 11:00:06	C-109	HPLC	2.7	N	\N
R26-0312	2026-04-27 11:00:50	C-107	DNA	\N	\N	\N
R26-0313	2026-04-27 11:09:55	C-140	HPLC+DNA	3.2	N	\N
R26-0314	2026-04-27 13:02:11	C-103	HPLC+DNA	5.2	Y	\N
R26-0315	2026-04-27 15:49:52	C-127	HPLC+DNA	4.9	Y	\N
R26-0316	2026-04-28 09:53:42	C-118	HPLC+DNA	5.9	Y	\N
R26-0317	2026-04-28 13:21:02	C-104	HPLC+DNA	\N	\N	\N
R26-0318	2026-04-28 13:35:48	C-101	HPLC	2.6	N	\N
R26-0319	2026-04-28 14:07:09	C-126	HPLC+DNA	\N	\N	\N
R26-0320	2026-04-29 09:50:44	C-135	DNA	\N	\N	\N
R26-0321	2026-04-29 10:05:08	C-107	DNA	\N	\N	\N
R26-0322	2026-04-29 11:56:18	C-140	HPLC	2.8	N	\N
R26-0323	2026-04-29 13:01:08	C-101	HPLC+DNA	\N	\N	\N
R26-0324	2026-04-29 14:26:47	C-109	HPLC	2.9	N	\N
R26-0325	2026-04-29 15:55:57	C-126	HPLC+DNA	2.3	N	\N
R26-0326	2026-04-30 10:07:03	C-112	DNA	\N	\N	\N
R26-0327	2026-04-30 12:20:20	C-112	HPLC+DNA	2.8	N	\N
R26-0328	2026-04-30 12:49:11	C-114	HPLC+DNA	2.3	N	\N
R26-0329	2026-04-30 14:12:03	C-135	DNA	\N	\N	\N
R26-0330	2026-05-01 10:42:05	C-131	HPLC+DNA	3.2	N	\N
R26-0331	2026-05-01 11:22:13	C-140	HPLC+DNA	\N	\N	\N
R26-0334	2026-05-01 12:09:57	C-121	HPLC+DNA	5.3	Y	\N
R26-0335	2026-05-01 12:27:32	C-107	HPLC+DNA	5.4	Y	\N
R26-0336	2026-05-04 09:45:49	C-118	HPLC	3.1	N	\N
R26-0337	2026-05-04 10:51:24	C-127	HPLC+DNA	3.0	N	\N
R26-0338	2026-05-04 11:48:04	C-126	HPLC+DNA	4.1	Y	\N
R26-0339	2026-05-04 12:22:02	C-103	HPLC+DNA	4.6	Y	\N
R26-0340	2026-05-04 12:42:33	C-135	HPLC+DNA	\N	\N	\N
R26-0341	2026-05-04 16:42:55	C-103	HPLC+DNA	2.6	N	\N
R26-0342	2026-05-05 10:10:02	C-107	HPLC	2.4	N	\N
R26-0343	2026-05-05 10:29:56	C-107	HPLC	2.6	N	\N
R26-0344	2026-05-05 11:51:37	C-126	HPLC+DNA	3.1	N	\N
R26-0345	2026-05-05 16:49:43	C-109	HPLC+DNA	4.3	Y	\N
R26-0346	2026-05-06 14:58:01	C-107	HPLC+DNA	2.5	N	\N
R26-0347	2026-05-06 15:35:43	C-109	DNA	\N	\N	\N
R26-0348	2026-05-07 13:22:22	C-109	HPLC	2.4	N	\N
R26-0349	2026-05-07 13:37:11	C-131	HPLC	3.5	Y	\N
R26-0350	2026-05-07 14:47:05	C-118	HPLC+DNA	2.8	N	\N
R26-0351	2026-05-08 11:27:52	C-127	DNA	\N	\N	\N
R26-0352	2026-05-08 11:53:15	C-107	HPLC+DNA	5.6	Y	\N
R26-0353	2026-05-11 10:58:23	C-101	DNA	\N	\N	\N
R26-0354	2026-05-11 11:56:22	C-107	HPLC+DNA	3.1	N	\N
R26-0355	2026-05-11 14:37:50	C-131	HPLC+DNA	\N	\N	\N
R26-0356	2026-05-11 15:47:37	C-101	HPLC+DNA	2.1	N	\N
R26-0357	2026-05-12 11:19:28	C-112	HPLC	2.8	N	\N
R26-0358	2026-05-12 12:46:06	C-121	DNA	\N	\N	\N
R26-0359	2026-05-12 13:59:19	C-104	DNA	\N	\N	\N
R26-0360	2026-05-12 14:08:32	C-131	DNA	\N	\N	\N
R26-0361	2026-05-12 16:09:11	C-140	HPLC	2.3	N	\N
R26-0362	2026-05-13 09:02:06	C-107	DNA	\N	\N	\N
R26-0363	2026-05-13 11:23:11	C-131	DNA	\N	\N	\N
R26-0364	2026-05-13 13:40:03	C-118	HPLC+DNA	2.4	N	\N
R26-0365	2026-05-13 13:40:57	C-109	HPLC	2.3	N	\N
R26-0366	2026-05-13 15:03:19	C-127	HPLC+DNA	3.0	N	\N
R26-0367	2026-05-13 16:37:21	C-109	HPLC+DNA	4.5	Y	\N
R26-0368	2026-05-14 10:37:24	C-118	HPLC+DNA	\N	\N	\N
R26-0369	2026-05-14 13:27:31	C-114	DNA	\N	\N	\N
R26-0370	2026-05-15 09:09:30	C-104	HPLC	2.4	N	\N
R26-0371	2026-05-15 11:51:38	C-107	HPLC+DNA	2.6	N	\N
R26-0372	2026-05-15 12:08:36	C-118	HPLC+DNA	2.5	N	\N
R26-0373	2026-05-15 12:53:45	C-104	HPLC	2.8	N	\N
R26-0374	2026-05-15 14:20:10	C-135	HPLC+DNA	3.1	N	\N
R26-0375	2026-05-15 16:40:46	C-107	HPLC+DNA	6.1	Y	\N
R26-0376	2026-05-18 09:24:00	C-103	HPLC	2.2	N	\N
R26-0377	2026-05-18 12:05:31	C-118	HPLC+DNA	2.2	N	\N
R26-0378	2026-05-18 12:22:25	C-127	HPLC+DNA	3.1	N	\N
R26-0379	2026-05-18 13:36:26	C-101	HPLC+DNA	\N	\N	\N
R26-0380	2026-05-18 13:59:32	C-103	HPLC+DNA	\N	\N	\N
R26-0381	2026-05-18 15:32:15	C-140	HPLC+DNA	\N	\N	\N
R26-0382	2026-05-19 11:36:14	C-118	HPLC	2.7	N	\N
R26-0383	2026-05-19 11:57:13	C-101	DNA	\N	\N	\N
R26-0384	2026-05-19 13:01:24	C-135	DNA	\N	\N	\N
R26-0385	2026-05-19 15:13:21	C-104	DNA	\N	\N	\N
R26-0386	2026-05-19 16:37:25	C-140	DNA	\N	\N	\N
R26-0387	2026-05-20 09:27:08	C-127	HPLC	3.2	N	\N
R26-0388	2026-05-20 10:39:15	C-101	HPLC+DNA	4.6	Y	\N
R26-0389	2026-05-20 12:07:50	C-131	HPLC	2.8	N	\N
R26-0390	2026-05-20 13:09:11	C-104	HPLC	3.0	N	\N
R26-0391	2026-05-20 15:17:02	C-126	HPLC+DNA	2.6	N	\N
R26-0392	2026-05-20 16:31:13	C-103	HPLC+DNA	3.2	N	\N
R26-0393	2026-05-21 11:22:59	C-112	HPLC	3.1	N	\N
R26-0394	2026-05-21 12:27:56	C-114	HPLC+DNA	2.2	N	\N
R26-0395	2026-05-21 14:28:48	C-131	HPLC	2.6	N	\N
R26-0396	2026-05-21 14:55:08	C-135	HPLC	2.4	N	\N
R26-0397	2026-05-21 15:02:44	C-140	HPLC+DNA	5.9	Y	\N
R26-0398	2026-05-22 09:58:24	C-114	HPLC+DNA	3.1	N	\N
R26-0399	2026-05-22 10:28:23	C-104	HPLC	2.5	N	\N
R26-0400	2026-05-22 11:32:17	C-107	HPLC	2.5	N	\N
R26-0401	2026-05-22 14:35:26	C-127	DNA	\N	\N	\N
R26-0402	2026-05-22 16:40:29	C-126	HPLC+DNA	4.5	Y	\N
R26-0403	2026-05-26 10:59:33	C-127	HPLC	2.6	N	\N
R26-0404	2026-05-26 11:08:40	C-103	HPLC+DNA	2.6	N	\N
R26-0405	2026-05-26 11:23:21	C-118	HPLC	2.8	N	\N
R26-0406	2026-05-26 16:13:49	C-135	HPLC	3.1	N	\N
R26-0407	2026-05-27 10:58:56	C-140	HPLC+DNA	4.7	Y	\N
R26-0408	2026-05-27 13:27:03	C-126	HPLC+DNA	4.7	Y	\N
R26-0409	2026-05-27 13:44:12	C-114	HPLC+DNA	2.6	N	\N
R26-0410	2026-05-27 13:57:33	C-118	HPLC	2.2	N	\N
R26-0411	2026-05-27 16:08:37	C-104	HPLC+DNA	3.1	N	\N
R26-0412	2026-05-28 10:15:03	C-103	DNA	\N	\N	\N
R26-0413	2026-05-28 12:09:19	C-118	HPLC+DNA	\N	\N	\N
R26-0414	2026-05-28 13:11:36	C-140	DNA	\N	\N	\N
R26-0415	2026-05-28 15:53:48	C-103	HPLC+DNA	2.1	N	\N
R26-0416	2026-05-29 10:52:26	C-135	HPLC+DNA	2.9	N	\N
R26-0417	2026-05-29 15:41:11	C-126	HPLC	3.0	N	\N
R26-0418	2026-06-01 09:28:34	C-114	DNA	\N	\N	\N
R26-0419	2026-06-01 11:11:06	C-104	HPLC+DNA	5.1	Y	\N
R26-0420	2026-06-02 09:10:03	C-127	HPLC+DNA	\N	\N	\N
R26-0421	2026-06-02 11:00:30	C-121	DNA	\N	\N	\N
R26-0422	2026-06-02 11:30:57	C-112	HPLC+DNA	5.7	Y	\N
R26-0423	2026-06-02 11:46:04	C-126	HPLC+DNA	3.1	N	\N
R26-0424	2026-06-02 12:36:33	C-140	HPLC+DNA	4.9	Y	\N
R26-0425	2026-06-02 16:14:44	C-107	HPLC+DNA	4.9	Y	\N
R26-0426	2026-06-03 09:54:05	C-104	HPLC	2.9	N	\N
R26-0427	2026-06-03 09:56:28	C-131	HPLC	2.3	N	\N
R26-0428	2026-06-03 11:12:22	C-135	HPLC+DNA	5.8	Y	\N
R26-0429	2026-06-03 12:08:15	C-121	HPLC+DNA	2.3	N	\N
R26-0430	2026-06-03 14:09:44	C-101	HPLC+DNA	\N	\N	\N
R26-0431	2026-06-04 11:45:40	C-126	DNA	\N	\N	\N
R26-0432	2026-06-04 12:13:03	C-104	HPLC+DNA	2.3	N	\N
R26-0433	2026-06-04 12:51:53	C-112	HPLC+DNA	3.1	N	\N
R26-0434	2026-06-04 13:29:48	C-118	DNA	\N	\N	\N
R26-0435	2026-06-04 16:45:32	C-126	HPLC	2.6	N	\N
R26-0436	2026-06-05 10:23:35	C-114	HPLC+DNA	3.4	N	\N
R26-0437	2026-06-05 10:45:34	C-131	HPLC	2.1	N	\N
R26-0438	2026-06-05 13:31:59	C-112	HPLC+DNA	6.2	Y	\N
R26-0439	2026-06-05 13:51:33	C-131	HPLC+DNA	2.9	N	\N
R26-0440	2026-06-05 15:10:43	C-103	HPLC	2.4	N	\N
R26-0441	2026-06-05 16:48:45	C-118	HPLC	3.2	N	\N
R26-0442	2026-06-08 10:59:02	C-121	HPLC	2.9	N	\N
R26-0443	2026-06-08 11:29:32	C-103	HPLC+DNA	2.2	N	\N
R26-0444	2026-06-08 11:42:53	C-114	HPLC+DNA	2.8	N	\N
R26-0445	2026-06-08 13:15:49	C-103	DNA	\N	\N	\N
R26-0446	2026-06-08 13:48:28	C-103	HPLC+DNA	2.7	N	\N
R26-0447	2026-06-09 11:09:29	C-126	HPLC	2.5	N	\N
R26-0448	2026-06-09 13:26:35	C-140	DNA	\N	\N	\N
R26-0449	2026-06-09 15:02:52	C-126	HPLC+DNA	6.3	Y	\N
R26-0450	2026-06-10 09:39:52	C-140	DNA	\N	\N	\N
R26-0451	2026-06-10 11:41:42	C-112	DNA	\N	\N	\N
R26-0452	2026-06-10 13:00:27	C-127	HPLC+DNA	2.2	N	\N
R26-0453	2026-06-10 13:19:21	C-131	HPLC+DNA	6.3	Y	\N
R26-0454	2026-06-10 15:36:59	C-104	DNA	\N	\N	\N
R26-0455	2026-06-11 10:03:42	C-114	DNA	\N	\N	\N
R26-0456	2026-06-11 14:49:10	C-112	HPLC+DNA	2.9	N	\N
R26-0457	2026-06-11 16:45:27	C-135	HPLC	2.8	N	\N
R26-0458	2026-06-11 16:51:04	C-101	HPLC+DNA	4.8	Y	\N
R26-0459	2026-06-12 09:38:48	C-103	HPLC+DNA	\N	\N	\N
R26-0460	2026-06-12 12:30:38	C-126	HPLC+DNA	2.9	N	\N
R26-0461	2026-06-12 14:14:53	C-127	HPLC	3.0	N	\N
R26-0462	2026-06-12 14:40:26	C-107	HPLC	2.1	N	\N
R26-0463	2026-06-12 14:51:51	C-104	HPLC+DNA	4.7	Y	\N
R26-0464	2026-06-12 15:02:25	C-140	DNA	\N	\N	\N
R26-0465	2026-06-15 09:37:40	C-121	HPLC+DNA	4.2	Y	\N
R26-0466	2026-06-15 10:16:08	C-114	HPLC	2.5	N	\N
R26-0467	2026-06-15 10:54:43	C-140	HPLC+DNA	3.1	N	\N
R26-0468	2026-06-15 11:33:27	C-131	HPLC+DNA	2.3	N	\N
R26-0469	2026-06-15 14:34:35	C-101	HPLC	2.2	N	\N
R26-0470	2026-06-15 16:25:17	C-118	HPLC	3.2	N	\N
R26-0471	2026-06-16 09:32:08	C-127	DNA	\N	\N	\N
R26-0472	2026-06-16 10:08:46	C-114	HPLC+DNA	\N	\N	\N
R26-0473	2026-06-16 11:00:28	C-127	HPLC	2.8	N	\N
R26-0474	2026-06-16 11:50:04	C-135	HPLC+DNA	\N	\N	\N
R26-0475	2026-06-17 09:38:15	C-104	HPLC+DNA	3.2	N	\N
R26-0476	2026-06-17 10:24:51	C-118	HPLC+DNA	2.2	N	\N
R26-0477	2026-06-17 10:49:17	C-103	DNA	\N	\N	\N
R26-0478	2026-06-17 11:26:06	C-114	HPLC+DNA	3.0	N	\N
R26-0479	2026-06-17 13:58:58	C-114	HPLC+DNA	2.7	N	\N
R26-0480	2026-06-17 15:30:26	C-104	DNA	\N	\N	\N
R26-0481	2026-06-18 09:12:22	C-101	DNA	\N	\N	\N
R26-0482	2026-06-18 09:22:50	C-126	HPLC+DNA	\N	\N	\N
R26-0483	2026-06-18 10:55:31	C-135	DNA	\N	\N	\N
R26-0484	2026-06-18 14:15:54	C-121	HPLC	2.1	N	\N
R26-0485	2026-06-18 15:01:08	C-109	HPLC+DNA	2.5	N	\N
R26-0486	2026-06-22 09:09:48	C-103	HPLC	2.3	N	\N
R26-0487	2026-06-22 11:11:04	C-114	DNA	\N	\N	\N
R26-0488	2026-06-22 15:13:35	C-127	HPLC+DNA	2.1	N	\N
R26-0489	2026-06-22 15:31:12	C-109	HPLC+DNA	2.6	N	\N
R26-0490	2026-06-22 16:05:32	C-127	DNA	\N	\N	\N
R26-0491	2026-06-23 11:18:47	C-101	HPLC+DNA	\N	\N	\N
R26-0492	2026-06-23 13:10:06	C-109	DNA	\N	\N	\N
R26-0493	2026-06-23 14:12:07	C-112	HPLC	2.3	N	\N
R26-0494	2026-06-23 14:58:55	C-121	HPLC+DNA	2.7	N	\N
R26-0495	2026-06-24 14:56:18	C-140	HPLC+DNA	2.6	N	\N
R26-0496	2026-06-24 16:15:55	C-135	HPLC+DNA	5.3	Y	\N
R26-0497	2026-06-25 11:21:14	C-109	HPLC	2.3	N	\N
R26-0498	2026-06-25 11:53:57	C-103	HPLC+DNA	\N	\N	\N
R26-0499	2026-06-25 12:53:41	C-118	HPLC+DNA	6.1	Y	\N
R26-0500	2026-06-25 13:22:53	C-126	HPLC+DNA	5.6	Y	\N
R26-0501	2026-06-25 15:30:42	C-135	DNA	\N	\N	\N
R26-0502	2026-06-26 09:48:17	C-104	HPLC+DNA	3.1	N	\N
R26-0503	2026-06-26 10:40:05	C-104	HPLC+DNA	2.2	N	\N
R26-0504	2026-06-26 12:19:02	C-135	HPLC+DNA	6.2	Y	\N
R26-0505	2026-06-29 09:31:44	C-112	HPLC	2.8	N	\N
R26-0506	2026-06-29 10:10:11	C-126	HPLC+DNA	3.2	N	\N
R26-0507	2026-06-29 15:49:08	C-135	HPLC	2.3	N	\N
R26-0508	2026-06-29 16:33:38	C-107	HPLC+DNA	5.8	Y	\N
R26-0509	2026-06-29 16:58:59	C-107	DNA	\N	\N	\N
R26-0510	2026-06-30 10:26:22	C-131	HPLC	2.4	N	\N
R26-0511	2026-06-30 10:40:14	C-131	HPLC+DNA	\N	\N	\N
R26-0512	2026-06-30 16:42:39	C-121	HPLC+DNA	2.9	N	\N
R26-0513	2026-07-01 09:21:50	C-104	HPLC+DNA	4.1	Y	\N
R26-0514	2026-07-01 10:53:50	C-131	HPLC	2.3	N	\N
R26-0515	2026-07-01 13:50:14	C-104	HPLC+DNA	3.2	N	\N
R26-0516	2026-07-01 16:01:38	C-121	DNA	\N	\N	\N
R26-0517	2026-07-02 13:30:44	C-114	HPLC	2.2	N	\N
R26-0518	2026-07-02 16:35:45	C-109	DNA	\N	\N	\N
R26-0519	2026-07-02 16:45:01	C-118	HPLC+DNA	4.2	Y	\N
R26-0520	2026-07-02 16:50:36	C-131	HPLC+DNA	2.2	N	\N
R26-0521	2026-07-06 09:08:05	C-126	DNA	\N	\N	\N
R26-0522	2026-07-06 09:32:47	C-114	HPLC	2.3	N	\N
R26-0523	2026-07-06 11:02:40	C-126	HPLC+DNA	2.8	N	\N
R26-0524	2026-07-06 12:00:25	C-104	HPLC	2.4	N	\N
R26-0525	2026-07-06 15:26:29	C-101	HPLC	2.6	N	\N
R26-0526	2026-07-07 12:07:11	C-127	HPLC	2.6	N	\N
R26-0527	2026-07-07 14:32:50	C-140	HPLC	3.2	N	\N
R26-0528	2026-07-08 11:27:51	C-121	DNA	\N	\N	\N
R26-0529	2026-07-08 13:22:48	C-107	HPLC+DNA	4.0	Y	\N
R26-0530	2026-07-08 15:43:31	C-118	HPLC+DNA	2.9	N	\N
R26-0531	2026-07-08 16:12:03	C-118	HPLC+DNA	3.1	N	\N
R26-0532	2026-07-09 09:11:47	C-121	DNA	\N	\N	\N
R26-0533	2026-07-09 11:17:54	C-135	HPLC+DNA	2.8	N	\N
R26-0534	2026-07-09 13:32:03	C-109	HPLC+DNA	2.6	N	\N
R26-0535	2026-07-09 15:23:28	C-104	HPLC+DNA	\N	\N	\N
R26-0536	2026-07-09 16:29:13	C-118	HPLC+DNA	4.8	Y	\N
R26-0537	2026-07-09 16:32:51	C-103	HPLC+DNA	4.7	Y	\N
R26-0538	2026-07-10 12:12:17	C-135	HPLC+DNA	\N	\N	\N
R26-0539	2026-07-10 13:07:44	C-114	DNA	\N	\N	\N
R26-0540	2026-07-10 14:24:31	C-140	HPLC	2.4	N	\N
R26-0541	2026-07-10 16:39:16	C-118	HPLC	2.1	N	\N
R26-0542	2026-07-13 09:44:40	C-131	HPLC	2.2	N	\N
R26-0543	2026-07-13 09:49:33	C-121	HPLC+DNA	2.5	N	\N
R26-0544	2026-07-13 10:01:33	C-127	HPLC	3.0	N	\N
R26-0545	2026-07-13 13:43:33	C-140	HPLC	2.6	N	\N
R26-0546	2026-07-14 10:48:08	C-103	DNA	\N	\N	\N
R26-0547	2026-07-14 11:12:37	C-135	HPLC+DNA	3.3	N	\N
R26-0548	2026-07-14 12:04:27	C-101	HPLC+DNA	2.8	N	\N
R26-0549	2026-07-14 12:39:46	C-135	DNA	\N	\N	\N
R26-0550	2026-07-15 09:09:12	C-104	DNA	\N	\N	\N
R26-0551	2026-07-15 10:02:04	C-135	HPLC+DNA	3.1	N	\N
R26-0552	2026-07-16 10:07:09	C-109	DNA	\N	\N	\N
R26-0553	2026-07-16 10:56:15	C-118	HPLC	2.3	N	\N
R26-0554	2026-07-16 11:20:35	C-101	HPLC+DNA	5.6	Y	\N
R26-0555	2026-07-17 09:55:17	C-114	HPLC+DNA	4.7	Y	\N
R26-0556	2026-07-17 11:01:28	C-104	HPLC+DNA	3.2	N	\N
R26-0557	2026-07-17 12:26:50	C-107	HPLC+DNA	2.9	N	\N
R26-0558	2026-07-17 13:33:38	C-101	DNA	\N	\N	\N
R26-0559	2026-07-17 16:09:43	C-126	HPLC+DNA	2.2	N	\N
R26-0560	2026-07-20 11:39:34	C-127	HPLC+DNA	5.6	Y	\N
R26-0561	2026-07-20 12:22:32	C-140	HPLC	2.8	N	\N
R26-0562	2026-07-20 13:07:44	C-101	DNA	\N	\N	\N
R26-0563	2026-07-21 09:52:48	C-114	HPLC+DNA	3.1	N	\N
R26-0564	2026-07-21 09:56:38	C-118	HPLC	2.7	N	\N
R26-0565	2026-07-21 11:15:54	C-140	HPLC	2.5	N	\N
R26-0566	2026-07-21 15:21:27	C-126	DNA	\N	\N	\N
R26-0567	2026-07-21 16:09:51	C-121	HPLC+DNA	5.2	Y	\N
R26-0568	2026-07-21 16:49:15	C-118	HPLC+DNA	6.2	Y	\N
R26-0569	2026-07-21 18:34:23	C-112	HPLC+DNA	4.6	Y	\N
R26-0570	2026-07-21 19:07:50	C-107	DNA	\N	\N	\N
R26-0571	2026-07-22 09:58:38	C-126	HPLC+DNA	4.5	Y	\N
R26-0572	2026-07-22 10:22:18	C-118	HPLC+DNA	2.3	N	\N
R26-0573	2026-07-22 10:32:00	C-103	DNA	\N	\N	\N
R26-0574	2026-07-22 11:28:11	C-112	HPLC+DNA	4.7	Y	\N
R26-0575	2026-07-22 13:40:47	C-109	HPLC+DNA	5.3	Y	\N
R26-0576	2026-07-22 14:01:39	C-114	HPLC+DNA	\N	\N	\N
R26-0577	2026-07-22 15:08:37	C-140	HPLC+DNA	3.2	N	\N
R26-0578	2026-07-23 10:22:12	C-140	HPLC+DNA	\N	\N	\N
R26-0579	2026-07-23 11:36:08	C-131	HPLC+DNA	\N	\N	\N
R26-0580	2026-07-23 14:06:48	C-140	DNA	\N	\N	\N
R26-0581	2026-07-23 14:35:47	C-127	HPLC+DNA	3.4	N	\N
R26-0582	2026-07-23 14:38:50	C-135	HPLC	2.2	N	\N
R26-0583	2026-07-23 15:58:48	C-104	HPLC+DNA	3.1	N	\N
R26-0584	2026-07-23 15:59:29	C-114	HPLC+DNA	3.1	N	\N
R26-0585	2026-07-24 09:08:25	C-114	DNA	\N	\N	\N
R26-0586	2026-07-24 11:06:39	C-112	HPLC+DNA	5.8	Y	\N
R26-0587	2026-07-24 12:27:35	C-107	HPLC	2.2	N	\N
R26-0588	2026-07-24 13:20:52	C-101	HPLC+DNA	4.2	Y	\N
R26-0589	2026-07-27 10:13:23	C-114	HPLC+DNA	6.1	Y	\N
R26-0590	2026-07-27 11:38:27	C-109	DNA	\N	\N	\N
R26-0591	2026-07-27 16:23:28	C-112	HPLC	4.7	Y	\N
R26-0592	2026-07-28 09:17:18	C-112	HPLC+DNA	3.1	N	\N
R26-0593	2026-07-28 10:32:27	C-114	HPLC+DNA	6.2	Y	\N
R26-0594	2026-07-28 14:25:16	C-114	HPLC+DNA	2.8	N	\N
R26-0595	2026-07-28 16:51:34	C-101	HPLC+DNA	6.1	Y	\N
R26-0596	2026-07-29 09:14:07	C-126	DNA	\N	\N	\N
R26-0597	2026-07-29 09:38:27	C-118	HPLC+DNA	2.8	N	\N
R26-0598	2026-07-29 10:41:11	C-101	HPLC	2.6	N	\N
R26-0599	2026-07-29 10:41:17	C-112	HPLC+DNA	3.1	N	\N
R26-0600	2026-07-29 13:03:54	C-104	HPLC	2.7	N	\N
R26-0601	2026-07-29 14:47:10	C-118	HPLC+DNA	5.1	Y	\N
R26-0602	2026-07-29 16:18:15	C-127	DNA	\N	\N	\N
R26-0603	2026-07-30 09:21:12	C-114	HPLC	2.9	N	\N
R26-0604	2026-07-30 10:17:14	C-114	HPLC+DNA	6.2	Y	\N
R26-0605	2026-07-30 11:12:21	C-109	HPLC+DNA	2.2	N	\N
R26-0606	2026-07-30 12:38:01	C-112	HPLC+DNA	6.0	Y	\N
R26-0607	2026-07-31 09:21:57	C-118	HPLC+DNA	6.3	Y	\N
R26-0608	2026-07-31 12:09:46	C-104	DNA	\N	\N	\N
R26-0609	2026-07-31 14:34:56	C-135	HPLC+DNA	5.5	Y	\N
R26-0610	2026-08-03 08:42:39	C-135	HPLC+DNA	5.8	Y	\N
R26-0611	2026-08-03 10:27:09	C-104	HPLC+DNA	4.8	Y	\N
R26-0612	2026-08-03 14:32:46	C-131	HPLC	2.8	N	\N
R26-0613	2026-08-03 16:28:11	C-140	HPLC+DNA	3.3	N	\N
R26-0614	2026-08-04 10:09:57	C-101	DNA	\N	\N	\N
R26-0615	2026-08-04 11:20:28	C-114	DNA	\N	\N	\N
R26-0616	2026-08-04 11:32:41	C-118	HPLC+DNA	5.1	Y	R26-0601
R26-0617	2026-08-04 12:36:01	C-118	HPLC+DNA	2.6	N	\N
R26-0618	2026-08-04 13:10:46	C-135	HPLC	2.9	N	\N
R26-0619	2026-08-04 14:13:30	C-109	HPLC+DNA	4.5	Y	\N
R26-0620	2026-08-05 12:52:17	C-118	HPLC+DNA	2.7	N	\N
R26-0621	2026-08-05 12:56:11	C-104	HPLC+DNA	5.0	Y	\N
R26-0622	2026-08-05 13:26:33	C-140	HPLC+DNA	\N	\N	\N
R26-0623	2026-08-05 15:40:28	C-104	DNA	\N	\N	\N
R26-0624	2026-08-05 16:03:15	C-118	HPLC	3.1	N	\N
R26-0625	2026-08-06 12:19:02	C-121	HPLC+DNA	3.4	N	\N
R26-0626	2026-08-06 15:30:11	C-101	HPLC+DNA	5.2	Y	\N
R26-0627	2026-08-06 16:25:32	C-121	HPLC	2.4	N	\N
R26-0628	2026-08-07 12:20:37	C-109	DNA	\N	\N	\N
R26-0629	2026-08-07 12:48:45	C-118	HPLC+DNA	\N	\N	\N
R26-0630	2026-08-07 15:17:03	C-112	HPLC+DNA	5.0	Y	\N
R26-0631	2026-08-07 16:20:25	C-127	HPLC+DNA	5.2	Y	\N
R26-0632	2026-08-10 13:55:12	C-121	HPLC	3.1	N	\N
R26-0633	2026-08-10 14:13:54	C-104	HPLC	2.5	N	\N
R26-0634	2026-08-10 14:47:57	C-103	DNA	\N	\N	\N
R26-0635	2026-08-10 15:00:28	C-121	HPLC+DNA	\N	\N	\N
R26-0636	2026-08-10 16:46:58	C-126	HPLC+DNA	\N	\N	\N
R26-0637	2026-08-10 16:48:06	C-126	HPLC+DNA	4.3	Y	\N
R26-0638	2026-08-11 10:47:24	C-127	HPLC+DNA	4.7	Y	\N
R26-0639	2026-08-11 12:09:06	C-135	HPLC+DNA	2.8	N	\N
R26-0640	2026-08-11 13:11:59	C-101	HPLC+DNA	5.3	Y	\N
R26-0641	2026-08-11 16:31:46	C-135	DNA	\N	\N	\N
R26-0642	2026-08-11 16:53:52	C-121	HPLC+DNA	2.9	N	\N
R26-0643	2026-08-12 11:02:27	C-104	HPLC	3.7	Y	\N
R26-0644	2026-08-12 13:21:27	C-140	HPLC	2.3	N	\N
R26-0645	2026-08-12 14:18:57	C-107	HPLC+DNA	4.6	Y	\N
R26-0646	2026-08-13 10:46:43	C-104	HPLC	2.7	N	\N
R26-0647	2026-08-13 11:02:17	C-126	HPLC+DNA	3.2	N	\N
R26-0648	2026-08-13 11:58:40	C-112	HPLC+DNA	5.6	Y	\N
R26-0649	2026-08-13 13:23:55	C-101	HPLC+DNA	2.6	N	\N
R26-0650	2026-08-13 14:08:40	C-101	DNA	\N	\N	\N
R26-0651	2026-08-13 14:32:30	C-127	HPLC+DNA	2.7	N	\N
R26-0652	2026-08-14 09:11:06	C-101	HPLC	2.2	N	\N
R26-0653	2026-08-14 09:28:26	C-104	HPLC	2.5	N	\N
R26-0654	2026-08-14 11:08:25	C-131	HPLC	3.2	N	\N
R26-0655	2026-08-14 11:17:08	C-135	HPLC+DNA	4.8	Y	\N
R26-0656	2026-08-14 16:35:32	C-109	HPLC+DNA	5.8	Y	\N
R26-0657	2026-08-17 10:32:39	C-114	HPLC+DNA	\N	\N	\N
R26-0658	2026-08-17 12:33:37	C-118	HPLC	2.7	N	\N
R26-0659	2026-08-17 13:52:24	C-101	HPLC	2.6	N	\N
R26-0660	2026-08-17 15:51:33	C-135	HPLC+DNA	3.4	N	\N
R26-0661	2026-08-17 16:48:26	C-118	DNA	\N	\N	\N
R26-0662	2026-08-18 10:58:30	C-135	HPLC	3.0	N	\N
R26-0663	2026-08-18 12:05:26	C-140	HPLC+DNA	4.8	Y	\N
R26-0664	2026-08-18 13:15:05	C-107	DNA	\N	\N	\N
R26-0665	2026-08-18 13:55:43	C-112	HPLC	2.7	N	\N
R26-0666	2026-08-19 10:28:11	C-101	HPLC+DNA	3.0	N	\N
R26-0667	2026-08-19 10:34:57	C-118	HPLC+DNA	\N	\N	\N
R26-0668	2026-08-19 11:12:08	C-127	HPLC+DNA	3.1	N	\N
R26-0669	2026-08-19 11:32:39	C-126	HPLC	2.6	N	\N
R26-0670	2026-08-19 12:58:53	C-109	DNA	\N	\N	\N
R26-0671	2026-08-19 16:47:59	C-103	HPLC+DNA	4.3	Y	\N
R26-0672	2026-08-20 09:41:31	C-114	DNA	\N	\N	\N
R26-0673	2026-08-20 09:47:03	C-131	HPLC+DNA	4.4	Y	\N
R26-0674	2026-08-20 10:04:37	C-135	HPLC+DNA	2.7	N	\N
R26-0675	2026-08-20 11:51:37	C-101	HPLC	2.8	N	\N
R26-0676	2026-08-20 13:22:09	C-126	HPLC+DNA	2.1	N	\N
R26-0677	2026-08-20 14:12:02	C-135	HPLC+DNA	\N	\N	\N
R26-0678	2026-08-20 14:20:00	C-140	HPLC+DNA	2.9	N	\N
R26-0679	2026-08-21 09:29:18	C-131	HPLC+DNA	2.9	N	\N
R26-0680	2026-08-21 11:16:08	C-131	HPLC	2.3	N	\N
R26-0681	2026-08-21 12:09:49	C-121	HPLC	2.8	N	\N
R26-0682	2026-08-21 13:07:31	C-101	HPLC	3.1	N	\N
R26-0683	2026-08-21 14:03:49	C-104	HPLC+DNA	2.7	N	\N
R26-0684	2026-08-24 11:17:00	C-121	HPLC+DNA	2.8	N	\N
R26-0685	2026-08-24 12:02:29	C-121	HPLC	2.6	N	\N
R26-0686	2026-08-25 12:49:39	C-127	HPLC+DNA	4.8	Y	\N
R26-0687	2026-08-25 14:51:44	C-127	HPLC+DNA	4.9	Y	\N
R26-0688	2026-08-25 15:14:45	C-127	HPLC+DNA	3.1	N	\N
R26-0689	2026-08-25 15:21:41	C-131	HPLC+DNA	4.1	Y	\N
R26-0690	2026-08-25 15:43:25	C-103	HPLC	2.3	N	\N
R26-0691	2026-08-25 16:32:12	C-103	DNA	\N	\N	\N
R26-0692	2026-08-26 10:31:30	C-109	HPLC+DNA	\N	\N	\N
R26-0693	2026-08-26 13:03:52	C-127	HPLC+DNA	3.3	N	\N
R26-0694	2026-08-26 13:25:22	C-140	HPLC+DNA	6.2	Y	\N
R26-0695	2026-08-27 10:55:19	C-118	HPLC	2.7	N	\N
R26-0696	2026-08-27 11:15:25	C-126	DNA	\N	\N	\N
R26-0697	2026-08-27 13:10:36	C-101	HPLC+DNA	2.7	N	\N
R26-0698	2026-08-28 09:17:43	C-131	HPLC	3.6	Y	\N
R26-0699	2026-08-28 14:19:18	C-118	HPLC+DNA	3.1	N	\N
R26-0700	2026-08-28 15:43:35	C-112	HPLC	2.4	N	\N
R26-0701	2026-08-28 15:54:12	C-107	HPLC+DNA	3.7	N	\N
R26-0702	2026-08-28 16:03:46	C-118	DNA	\N	\N	\N
R26-0703	2026-08-28 16:18:50	C-114	DNA	\N	\N	\N
R26-0704	2026-08-28 16:25:15	C-126	HPLC+DNA	2.6	N	\N
R26-0705	2026-08-31 10:16:10	C-103	HPLC	3.1	N	\N
R26-0706	2026-08-31 10:22:05	C-127	HPLC	3.6	N	\N
R26-0707	2026-08-31 11:23:24	C-127	HPLC+DNA	5.1	Y	\N
R26-0708	2026-08-31 11:40:30	C-101	DNA	\N	\N	\N
R26-0709	2026-08-31 13:10:34	C-104	DNA	\N	\N	\N
R26-0710	2026-08-31 14:14:45	C-112	DNA	\N	\N	\N
R26-0711	2026-08-31 15:39:06	C-127	DNA	\N	\N	\N
R26-0712	2026-09-01 09:17:40	C-112	HPLC+DNA	5.0	Y	\N
R26-0713	2026-09-01 09:56:29	C-109	HPLC	3.2	N	\N
R26-0714	2026-09-01 13:29:33	C-101	HPLC+DNA	3.6	N	\N
R26-0715	2026-09-01 15:39:09	C-101	HPLC+DNA	2.7	N	\N
R26-0716	2026-09-01 15:48:15	C-101	HPLC+DNA	\N	\N	\N
R26-0717	2026-09-01 15:51:22	C-101	HPLC+DNA	5.2	Y	\N
R26-0718	2026-09-02 10:40:08	C-118	HPLC+DNA	4.6	Y	\N
R26-0719	2026-09-02 11:47:06	C-140	HPLC	3.5	N	\N
R26-0720	2026-09-02 13:08:10	C-118	HPLC+DNA	4.5	Y	\N
R26-0721	2026-09-02 14:22:42	C-104	DNA	\N	\N	\N
R26-0722	2026-09-02 16:31:32	C-131	HPLC+DNA	4.2	Y	\N
R26-0723	2026-09-03 10:02:30	C-126	DNA	\N	\N	\N
R26-0724	2026-09-03 11:22:29	C-104	DNA	\N	\N	\N
R26-0725	2026-09-03 11:37:13	C-126	HPLC+DNA	\N	\N	\N
R26-0726	2026-09-03 14:38:16	C-101	HPLC+DNA	2.6	N	\N
R26-0727	2026-09-03 16:20:31	C-131	HPLC	2.6	N	\N
R26-0728	2026-09-03 16:25:31	C-107	DNA	\N	\N	\N
R26-0729	2026-09-04 10:09:12	C-118	DNA	\N	\N	\N
R26-0730	2026-09-04 10:53:10	C-140	DNA	\N	\N	\N
R26-0731	2026-09-04 11:13:46	C-109	HPLC+DNA	5.0	Y	\N
R26-0732	2026-09-04 14:10:54	C-135	HPLC	3.7	N	\N
R26-0733	2026-09-04 15:52:51	C-109	HPLC+DNA	5.1	Y	\N
R26-0734	2026-09-04 16:58:20	C-107	DNA	\N	\N	\N
R26-0735	2026-09-08 10:11:24	C-131	DNA	\N	\N	\N
R26-0736	2026-09-08 10:14:18	C-114	HPLC+DNA	5.6	Y	\N
R26-0737	2026-09-08 12:19:19	C-118	HPLC	2.5	N	\N
R26-0738	2026-09-08 14:19:25	C-127	HPLC+DNA	4.6	Y	\N
R26-0739	2026-09-08 15:30:55	C-121	HPLC+DNA	5.2	Y	\N
R26-0740	2026-09-09 11:03:39	C-104	HPLC+DNA	4.6	Y	\N
R26-0741	2026-09-09 12:57:28	C-131	DNA	\N	\N	\N
R26-0742	2026-09-09 13:33:04	C-112	DNA	\N	\N	\N
R26-0743	2026-09-09 16:39:54	C-140	HPLC+DNA	\N	\N	\N
R26-0744	2026-09-10 09:26:36	C-107	HPLC	3.6	N	\N
R26-0745	2026-09-10 15:36:05	C-131	HPLC+DNA	6.0	Y	\N
R26-0746	2026-09-10 16:01:51	C-101	HPLC	2.2	N	\N
R26-0747	2026-09-10 16:22:53	C-103	DNA	\N	\N	\N
R26-0748	2026-09-11 15:25:10	C-109	DNA	\N	\N	\N
\.


--
-- Data for Name: report_finding; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.report_finding (finding_id, report_no, variant_id, zygosity, reported_as) FROM stdin;
1	R26-0003	HBV-0001	hom	c.20A>T
2	R26-0004	HBV-0003	het	c.79G>A
3	R26-0007	HBV-0001	het	c.20A>T
4	R26-0009	HBV-0017	het	c.27dupG
5	R26-0010	HBV-0104	het	c.118C>T
6	R26-0012	HBV-0001	hom	c.20A>T
7	R26-0013	HBV-0014	het	c.124_127delTTCT
8	R26-0015	HBV-0025	het	c.316-106C>G
9	R26-0016	HBV-0001	hom	c.20A>T
10	R26-0017	HBV-0124	het	c.-79A>G
11	R26-0018	HBV-0014	het	c.124_127delTTCT
12	R26-0019	HBV-0003	het	c.79G>A
13	R26-0020	HBV-0001	het	c.20A>T
14	R26-0021	HBV-0039	het	c.93-21G>A
15	R26-0022	HBV-0083	het	c.52A>T
16	R26-0023	HBV-0002	het	c.19G>A
17	R26-0024	HBV-0001	hom	c.20A>T
18	R26-0025	HBV-0122	het	c.207C>G
19	R26-0026	HBV-0001	het	c.20A>T
20	R26-0027	HBV-0014	het	c.124_127delTTCT
21	R26-0029	HBV-0001	het	c.20A>T
22	R26-0030	HBV-0001	het	c.20A>T
23	R26-0031	HBV-0104	het	c.118C>T
24	R26-0034	HBV-0052	het	c.316-2A>G
25	R26-0035	HBV-0035	het	c.316-197C>T
26	R26-0036	HBV-0017	het	c.27dupG
27	R26-0039	HBV-0015	het	c.-78A>G
28	R26-0041	HBV-0104	het	c.118C>T
29	R26-0042	HBV-0002	het	c.19G>A
30	R26-0045	HBV-0035	het	c.316-197C>T
31	R26-0046	HBV-0133	het	c.220G>A
32	R26-0047	HBV-0004	het	c.364G>C
33	R26-0048	HBV-0195	het	c.410G>A
34	R26-0049	HBV-0017	het	c.27dupG
35	R26-0051	HBV-0002	het	c.19G>A
36	R26-0053	HBV-0001	het	c.20A>T
37	R26-0055	HBV-0083	het	c.52A>T
38	R26-0056	HBV-0022	het	c.47G>A
39	R26-0058	HBV-0133	het	c.220G>A
40	R26-0059	HBV-0039	het	c.93-21G>A
41	R26-0061	HBV-0015	het	c.-78A>G
42	R26-0063	HBV-0001	het	c.20A>T
43	R26-0063	HBV-0002	het	c.19G>A
44	R26-0064	HBV-0144	het	c.20delA
45	R26-0065	HBV-0004	het	c.364G>C
46	R26-0067	HBV-0015	het	c.-78A>G
47	R26-0068	HBV-0003	het	c.79G>A
48	R26-0069	HBV-0133	het	c.220G>A
49	R26-0071	HBV-0035	het	c.316-197C>T
50	R26-0072	HBV-0001	het	c.20A>T
51	R26-0073	HBV-0104	het	c.118C>T
52	R26-0075	HBV-0002	het	c.19G>A
53	R26-0076	HBV-0124	het	c.-79A>G
54	R26-0077	HBV-0104	het	c.118C>T
55	R26-0079	HBV-0104	het	c.118C>T
56	R26-0080	HBV-0107	het	c.-138C>T
57	R26-0082	HBV-0001	hom	c.20A>T
58	R26-0083	HBV-0002	het	c.19G>A
59	R26-0084	HBV-0014	het	c.124_127delTTCT
60	R26-0085	HBV-0001	hom	c.20A>T
61	R26-0086	HBV-0004	het	c.364G>C
62	R26-0087	HBV-0003	het	c.79G>A
63	R26-0089	HBV-0002	het	c.19G>A
64	R26-0091	HBV-0001	het	c.20A>T
65	R26-0092	HBV-0003	het	c.79G>A
66	R26-0095	HBV-0083	het	c.52A>T
67	R26-0096	HBV-0001	het	c.20A>T
68	R26-0097	HBV-0104	het	c.118C>T
69	R26-0100	HBV-0141	het	c.92+6T>C
70	R26-0102	HBV-0195	het	c.410G>A
71	R26-0103	HBV-0104	het	c.118C>T
72	R26-0104	HBV-0025	het	c.316-106C>G
73	R26-0106	HBV-0001	het	c.20A>T
74	R26-0110	HBV-0128	het	c.92+1G>A
75	R26-0111	HBV-0128	het	c.92+1G>A
76	R26-0112	HBV-0122	het	c.207C>G
77	R26-0113	HBV-0133	het	c.220G>A
78	R26-0114	HBV-0019	het	c.315+1G>A
79	R26-0115	HBV-0133	het	c.220G>A
80	R26-0116	HBV-0003	het	c.79G>A
82	R26-0118	HBV-0104	het	c.118C>T
83	R26-0119	HBV-0014	het	c.124_127delTTCT
84	R26-0120	HBV-0002	het	c.19G>A
85	R26-0122	HBV-0128	het	c.92+1G>A
86	R26-0124	HBV-0079	het	c.92+5G>C
87	R26-0125	HBV-0002	het	c.19G>A
88	R26-0126	HBV-0001	het	c.20A>T
89	R26-0129	HBV-0004	het	c.364G>C
90	R26-0132	HBV-0003	het	c.79G>A
91	R26-0134	HBV-0001	het	c.20A>T
92	R26-0135	HBV-0001	hom	c.20A>T
93	R26-0137	HBV-0036	het	c.-151C>T
94	R26-0138	HBV-0019	het	c.315+1G>A
95	R26-0139	HBV-0014	het	c.124_127delTTCT
96	R26-0144	HBV-0104	het	c.118C>T
97	R26-0147	HBV-0002	het	c.19G>A
98	R26-0148	HBV-0004	het	c.364G>C
99	R26-0149	HBV-0141	het	c.92+6T>C
101	R26-0151	HBV-0004	het	c.364G>C
102	R26-0152	HBV-0017	het	c.27dupG
103	R26-0153	HBV-0004	het	c.364G>C
104	R26-0154	HBV-0002	het	c.19G>A
105	R26-0156	HBV-0104	het	c.118C>T
106	R26-0158	HBV-0003	het	c.79G>A
107	R26-0161	HBV-0002	het	c.19G>A
108	R26-0162	HBV-0104	het	c.118C>T
109	R26-0163	HBV-0004	het	c.364G>C
110	R26-0164	HBV-0014	het	c.124_127delTTCT
111	R26-0165	HBV-0039	het	c.93-21G>A
112	R26-0166	HBV-0014	het	c.124_127delTTCT
113	R26-0167	HBV-0039	het	c.93-21G>A
114	R26-0168	HBV-0180	het	c.286A>G
115	R26-0169	HBV-0122	het	c.207C>G
116	R26-0170	HBV-0005	het	c.364G>A
117	R26-0171	HBV-0039	het	c.93-21G>A
118	R26-0172	HBV-0104	het	c.118C>T
119	R26-0176	HBV-0001	het	c.20A>T
120	R26-0178	HBV-0079	het	c.92+5G>C
121	R26-0186	HBV-0036	het	c.-151C>T
122	R26-0187	HBV-0001	het	c.20A>T
123	R26-0188	HBV-0001	het	c.20A>T
124	R26-0189	HBV-0001	hom	c.20A>T
125	R26-0190	HBV-0001	het	c.20A>T
126	R26-0192	HBV-0003	het	c.79G>A
127	R26-0193	HBV-0144	het	c.20delA
128	R26-0195	HBV-0002	het	c.19G>A
129	R26-0198	HBV-0122	het	c.207C>G
130	R26-0199	HBV-0003	het	c.79G>A
131	R26-0203	HBV-0039	het	c.93-21G>A
132	R26-0204	HBV-0011	het	c.50G>A
133	R26-0205	HBV-0022	het	c.47G>A
134	R26-0206	HBV-0141	het	c.92+6T>C
135	R26-0208	HBV-0004	het	c.364G>C
136	R26-0211	HBV-0150	het	c.377T>C
137	R26-0214	HBV-0083	het	c.52A>T
138	R26-0215	HBV-0002	het	c.19G>A
139	R26-0216	HBV-0133	het	c.220G>A
140	R26-0218	HBV-0107	het	c.-138C>T
141	R26-0220	HBV-0003	het	c.79G>A
142	R26-0222	HBV-0144	het	c.20delA
143	R26-0223	HBV-0001	het	c.20A>T
144	R26-0227	HBV-0152	het	c.142G>C
145	R26-0228	HBV-0001	hom	c.20A>T
146	R26-0230	HBV-0144	het	c.20delA
147	R26-0231	HBV-0001	hom	c.20A>T
148	R26-0232	HBV-0019	het	c.315+1G>A
149	R26-0234	HBV-0035	het	c.316-197C>T
150	R26-0235	HBV-0186	het	c.294C>G
151	R26-0237	HBV-0002	het	c.19G>A
152	R26-0238	HBV-0003	het	c.79G>A
153	R26-0239	HBV-0106	het	c.68A>C
154	R26-0240	HBV-0030	het	c.51delC
155	R26-0241	HBV-0003	het	c.79G>A
156	R26-0243	HBV-0003	het	c.79G>A
157	R26-0244	HBV-0015	het	c.-78A>G
158	R26-0246	HBV-0003	het	c.79G>A
159	R26-0247	HBV-0079	het	c.92+5G>C
160	R26-0248	HBV-0003	het	c.79G>A
161	R26-0250	HBV-0002	het	c.19G>A
162	R26-0252	HBV-0128	het	c.92+1G>A
163	R26-0253	HBV-0014	het	c.124_127delTTCT
164	R26-0254	HBV-0003	het	c.79G>A
165	R26-0255	HBV-0001	het	c.20A>T
166	R26-0256	HBV-0002	het	c.19G>A
167	R26-0257	HBV-0001	hom	c.20A>T
168	R26-0258	HBV-0133	het	c.220G>A
169	R26-0259	HBV-0163	het	c.427T>C
171	R26-0264	HBV-0003	het	c.79G>A
172	R26-0265	HBV-0083	het	c.52A>T
173	R26-0269	HBV-0079	het	c.92+5G>C
174	R26-0270	HBV-0104	het	c.118C>T
175	R26-0272	HBV-0039	het	c.93-21G>A
176	R26-0273	HBV-0083	het	c.52A>T
177	R26-0274	HBV-0002	het	c.19G>A
178	R26-0275	HBV-0039	het	c.93-21G>A
179	R26-0276	HBV-0002	het	c.19G>A
180	R26-0277	HBV-0014	het	c.124_127delTTCT
181	R26-0278	HBV-0001	het	c.20A>T
182	R26-0279	HBV-0001	het	c.20A>T
183	R26-0280	HBV-0003	het	c.79G>A
184	R26-0282	HBV-0001	hom	c.20A>T
185	R26-0283	HBV-0004	het	c.364G>C
186	R26-0284	HBV-0052	het	c.316-2A>G
187	R26-0286	HBV-0051	het	c.92+2T>C
188	R26-0289	HBV-0001	het	c.20A>T
189	R26-0291	HBV-0198	het	c.92+1G>T
190	R26-0292	HBV-0079	het	c.92+5G>C
191	R26-0293	HBV-0030	het	c.51delC
192	R26-0295	HBV-0162	het	c.25_26delAA
193	R26-0299	HBV-0001	het	c.20A>T
194	R26-0300	HBV-0122	het	c.207C>G
195	R26-0301	HBV-0011	het	c.50G>A
196	R26-0304	HBV-0015	het	c.-78A>G
197	R26-0305	HBV-0124	het	c.-79A>G
198	R26-0306	HBV-0003	het	c.79G>A
199	R26-0307	HBV-0128	het	c.92+1G>A
200	R26-0308	HBV-0001	het	c.20A>T
201	R26-0310	HBV-0144	het	c.20delA
202	R26-0312	HBV-0104	het	c.118C>T
203	R26-0313	HBV-0001	het	c.20A>T
204	R26-0314	HBV-0124	het	c.-79A>G
205	R26-0315	HBV-0128	het	c.92+1G>A
206	R26-0316	HBV-0083	het	c.52A>T
207	R26-0317	HBV-0002	het	c.19G>A
208	R26-0319	HBV-0003	het	c.79G>A
209	R26-0320	HBV-0052	het	c.316-2A>G
211	R26-0323	HBV-0003	het	c.79G>A
212	R26-0326	HBV-0039	het	c.93-21G>A
213	R26-0327	HBV-0001	het	c.20A>T
214	R26-0329	HBV-0025	het	c.316-106C>G
215	R26-0330	HBV-0004	het	c.364G>C
216	R26-0331	HBV-0003	het	c.79G>A
217	R26-0332	HBV-0003	het	c.79G>A
218	R26-0333	HBV-0001	het	c.20A>T
219	R26-0334	HBV-0025	het	c.316-106C>G
220	R26-0335	HBV-0019	het	c.315+1G>A
221	R26-0337	HBV-0001	hom	c.20A>T
222	R26-0338	HBV-0128	het	c.92+1G>A
223	R26-0339	HBV-0128	het	c.92+1G>A
224	R26-0340	HBV-0003	het	c.79G>A
225	R26-0344	HBV-0001	het	c.20A>T
226	R26-0345	HBV-0083	het	c.52A>T
227	R26-0347	HBV-0163	het	c.427T>C
228	R26-0351	HBV-0001	het	c.20A>T
229	R26-0352	HBV-0144	het	c.20delA
230	R26-0353	HBV-0079	het	c.92+5G>C
231	R26-0354	HBV-0001	hom	c.20A>T
232	R26-0355	HBV-0002	het	c.19G>A
233	R26-0358	HBV-0141	het	c.92+6T>C
234	R26-0359	HBV-0001	het	c.20A>T
235	R26-0360	HBV-0022	het	c.47G>A
236	R26-0362	HBV-0039	het	c.93-21G>A
237	R26-0363	HBV-0011	het	c.50G>A
238	R26-0367	HBV-0014	het	c.124_127delTTCT
239	R26-0368	HBV-0002	het	c.19G>A
240	R26-0369	HBV-0104	het	c.118C>T
241	R26-0371	HBV-0186	het	c.294C>G
242	R26-0374	HBV-0001	het	c.20A>T
243	R26-0375	HBV-0014	het	c.124_127delTTCT
244	R26-0378	HBV-0163	het	c.427T>C
245	R26-0379	HBV-0003	het	c.79G>A
246	R26-0380	HBV-0003	het	c.79G>A
247	R26-0381	HBV-0002	het	c.19G>A
248	R26-0383	HBV-0083	het	c.52A>T
249	R26-0384	HBV-0039	het	c.93-21G>A
250	R26-0385	HBV-0003	het	c.79G>A
251	R26-0386	HBV-0079	het	c.92+5G>C
252	R26-0388	HBV-0039	het	c.93-21G>A
254	R26-0392	HBV-0036	het	c.-151C>T
255	R26-0397	HBV-0083	het	c.52A>T
256	R26-0398	HBV-0036	het	c.-151C>T
257	R26-0401	HBV-0180	het	c.286A>G
258	R26-0402	HBV-0015	het	c.-78A>G
259	R26-0404	HBV-0122	het	c.207C>G
260	R26-0407	HBV-0079	het	c.92+5G>C
261	R26-0408	HBV-0025	het	c.316-106C>G
262	R26-0409	HBV-0001	het	c.20A>T
263	R26-0411	HBV-0001	hom	c.20A>T
264	R26-0412	HBV-0030	het	c.51delC
265	R26-0413	HBV-0002	het	c.19G>A
266	R26-0414	HBV-0104	het	c.118C>T
267	R26-0416	HBV-0001	het	c.20A>T
268	R26-0418	HBV-0003	het	c.79G>A
269	R26-0419	HBV-0025	het	c.316-106C>G
270	R26-0420	HBV-0001	het	c.20A>T
271	R26-0420	HBV-0002	het	c.19G>A
272	R26-0421	HBV-0002	het	c.19G>A
273	R26-0422	HBV-0083	het	c.52A>T
274	R26-0424	HBV-0015	het	c.-78A>G
275	R26-0425	HBV-0144	het	c.20delA
277	R26-0430	HBV-0003	het	c.79G>A
278	R26-0431	HBV-0107	het	c.-138C>T
279	R26-0433	HBV-0122	het	c.207C>G
280	R26-0434	HBV-0030	het	c.51delC
281	R26-0436	HBV-0001	het	c.20A>T
282	R26-0438	HBV-0079	het	c.92+5G>C
283	R26-0439	HBV-0001	het	c.20A>T
284	R26-0445	HBV-0001	het	c.20A>T
285	R26-0448	HBV-0001	het	c.20A>T
286	R26-0449	HBV-0128	het	c.92+1G>A
287	R26-0450	HBV-0163	het	c.427T>C
289	R26-0453	HBV-0035	het	c.316-197C>T
290	R26-0454	HBV-0017	het	c.27dupG
291	R26-0455	HBV-0025	het	c.316-106C>G
292	R26-0456	HBV-0195	het	c.410G>A
293	R26-0458	HBV-0104	het	c.118C>T
294	R26-0459	HBV-0002	het	c.19G>A
295	R26-0460	HBV-0106	het	c.68A>C
296	R26-0463	HBV-0104	het	c.118C>T
297	R26-0464	HBV-0079	het	c.92+5G>C
298	R26-0465	HBV-0104	het	c.118C>T
299	R26-0467	HBV-0001	het	c.20A>T
300	R26-0471	HBV-0198	het	c.92+1G>T
301	R26-0472	HBV-0003	het	c.79G>A
302	R26-0474	HBV-0001	het	c.20A>T
303	R26-0474	HBV-0002	het	c.19G>A
304	R26-0476	HBV-0122	het	c.207C>G
305	R26-0477	HBV-0180	het	c.286A>G
306	R26-0478	HBV-0001	het	c.20A>T
307	R26-0479	HBV-0122	het	c.207C>G
308	R26-0480	HBV-0052	het	c.316-2A>G
309	R26-0481	HBV-0014	het	c.124_127delTTCT
310	R26-0482	HBV-0003	het	c.79G>A
311	R26-0483	HBV-0022	het	c.47G>A
312	R26-0485	HBV-0122	het	c.207C>G
313	R26-0487	HBV-0163	het	c.427T>C
314	R26-0490	HBV-0163	het	c.427T>C
315	R26-0491	HBV-0003	het	c.79G>A
316	R26-0492	HBV-0128	het	c.92+1G>A
317	R26-0495	HBV-0001	het	c.20A>T
318	R26-0496	HBV-0014	het	c.124_127delTTCT
319	R26-0498	HBV-0003	het	c.79G>A
320	R26-0499	HBV-0083	het	c.52A>T
321	R26-0500	HBV-0015	het	c.-78A>G
322	R26-0501	HBV-0162	het	c.25_26delAA
323	R26-0503	HBV-0122	het	c.207C>G
324	R26-0504	HBV-0014	het	c.124_127delTTCT
325	R26-0506	HBV-0106	het	c.68A>C
326	R26-0508	HBV-0039	het	c.93-21G>A
327	R26-0509	HBV-0180	het	c.286A>G
328	R26-0511	HBV-0002	het	c.19G>A
329	R26-0513	HBV-0128	het	c.92+1G>A
330	R26-0515	HBV-0001	het	c.20A>T
331	R26-0516	HBV-0144	het	c.20delA
332	R26-0518	HBV-0002	het	c.19G>A
333	R26-0519	HBV-0024	het	c.85dupC
334	R26-0520	HBV-0004	het	c.364G>C
335	R26-0521	HBV-0019	het	c.315+1G>A
336	R26-0523	HBV-0004	het	c.364G>C
337	R26-0528	HBV-0014	het	c.124_127delTTCT
338	R26-0531	HBV-0163	het	c.427T>C
339	R26-0532	HBV-0017	het	c.27dupG
340	R26-0533	HBV-0163	het	c.427T>C
341	R26-0534	HBV-0122	het	c.207C>G
342	R26-0535	HBV-0003	het	c.79G>A
343	R26-0536	HBV-0035	het	c.316-197C>T
344	R26-0537	HBV-0104	het	c.118C>T
345	R26-0538	HBV-0002	het	c.19G>A
346	R26-0539	HBV-0079	het	c.92+5G>C
347	R26-0543	HBV-0106	het	c.68A>C
348	R26-0546	HBV-0003	het	c.79G>A
349	R26-0547	HBV-0001	hom	c.20A>T
350	R26-0548	HBV-0195	het	c.410G>A
351	R26-0549	HBV-0079	het	c.92+5G>C
352	R26-0550	HBV-0083	het	c.52A>T
353	R26-0551	HBV-0163	het	c.427T>C
354	R26-0552	HBV-0104	het	c.118C>T
355	R26-0554	HBV-0022	het	c.47G>A
356	R26-0556	HBV-0001	hom	c.20A>T
357	R26-0557	HBV-0001	het	c.20A>T
358	R26-0558	HBV-0002	het	c.19G>A
359	R26-0559	HBV-0163	het	c.427T>C
360	R26-0560	HBV-0107	het	c.-138C>T
361	R26-0562	HBV-0001	het	c.20A>T
362	R26-0563	HBV-0001	hom	c.20A>T
363	R26-0566	HBV-0141	het	c.92+6T>C
364	R26-0567	HBV-0035	het	c.316-197C>T
365	R26-0568	HBV-0079	het	c.92+5G>C
366	R26-0569	HBV-0141	het	c.92+6T>C
367	R26-0570	HBV-0079	het	c.92+5G>C
368	R26-0571	HBV-0128	het	c.92+1G>A
369	R26-0573	HBV-0015	het	c.-78A>G
370	R26-0574	HBV-0015	het	c.-78A>G
372	R26-0576	HBV-0003	het	c.79G>A
373	R26-0578	HBV-0003	het	c.79G>A
374	R26-0579	HBV-0003	het	c.79G>A
375	R26-0580	HBV-0002	het	c.19G>A
376	R26-0581	HBV-0001	hom	c.20A>T
377	R26-0584	HBV-0001	het	c.20A>T
378	R26-0585	HBV-0001	hom	c.20A>T
379	R26-0586	HBV-0141	het	c.92+6T>C
380	R26-0588	HBV-0017	het	c.27dupG
381	R26-0589	HBV-0079	het	c.92+5G>C
382	R26-0590	HBV-0001	het	c.20A>T
383	R26-0590	HBV-0002	het	c.19G>A
384	R26-0592	HBV-0001	het	c.20A>T
385	R26-0593	HBV-0035	het	c.316-197C>T
386	R26-0595	HBV-0039	het	c.93-21G>A
387	R26-0596	HBV-0003	het	c.79G>A
388	R26-0597	HBV-0001	het	c.20A>T
389	R26-0599	HBV-0001	hom	c.20A>T
390	R26-0601	HBV-0141	het	c.92+6T>C
391	R26-0602	HBV-0001	het	c.20A>T
392	R26-0602	HBV-0002	het	c.19G>A
393	R26-0604	HBV-0052	het	c.316-2A>G
394	R26-0606	HBV-0035	het	c.316-197C>T
395	R26-0607	HBV-0014	het	c.124_127delTTCT
396	R26-0608	HBV-0002	het	c.19G>A
397	R26-0609	HBV-0128	het	c.92+1G>A
398	R26-0610	HBV-0141	het	c.92+6T>C
399	R26-0611	HBV-0141	het	c.92+6T>C
400	R26-0613	HBV-0001	het	c.20A>T
401	R26-0614	HBV-0001	het	c.20A>T
402	R26-0615	HBV-0003	het	c.79G>A
403	R26-0616	HBV-0141	het	c.92+6T>C
404	R26-0617	HBV-0180	het	c.286A>G
405	R26-0619	HBV-0039	het	c.93-21G>A
406	R26-0621	HBV-0017	het	c.27dupG
407	R26-0622	HBV-0005	het	c.364G>A
408	R26-0623	HBV-0083	het	c.52A>T
409	R26-0625	HBV-0001	het	c.20A>T
410	R26-0626	HBV-0079	het	c.92+5G>C
411	R26-0628	HBV-0083	het	c.52A>T
412	R26-0629	HBV-0003	het	c.79G>A
413	R26-0630	HBV-0128	het	c.92+1G>A
414	R26-0631	HBV-0015	het	c.-78A>G
415	R26-0634	HBV-0001	het	c.20A>T
416	R26-0635	HBV-0002	het	c.19G>A
417	R26-0636	HBV-0003	het	c.79G>A
418	R26-0637	HBV-0015	het	c.-78A>G
419	R26-0638	HBV-0104	het	c.118C>T
420	R26-0640	HBV-0035	het	c.316-197C>T
288	R26-0451	HBV-0014	het	c.126_129delCTTT
100	R26-0150	HBV-0014	het	c.126_129delCTTT
210	R26-0321	HBV-0017	het	c.27_28insG
371	R26-0575	HBV-0022	het	c.48G>A
276	R26-0428	HBV-0022	het	c.48G>A
170	R26-0260	HBV-0022	het	c.48G>A
81	R26-0117	HBV-0022	het	c.48G>A
253	R26-0391	HBV-0088	het	c.22_24delGAG
421	R26-0641	HBV-0124	het	c.-79A>G
422	R26-0642	HBV-0001	het	c.20A>T
423	R26-0645	HBV-0104	het	c.118C>T
424	R26-0647	HBV-0001	het	c.20A>T
425	R26-0648	HBV-0086	het	c.92+5G>A
426	R26-0649	HBV-0163	het	c.427T>C
427	R26-0650	HBV-0001	het	c.20A>T
428	R26-0650	HBV-0002	het	c.19G>A
429	R26-0651	HBV-0001	het	c.20A>T
430	R26-0655	HBV-0019	het	c.315+1G>A
431	R26-0656	HBV-0162	het	c.25_26del
432	R26-0657	HBV-0002	het	c.19G>A
433	R26-0660	HBV-0001	het	c.20A>T
434	R26-0661	HBV-0002	het	c.19G>A
435	R26-0663	HBV-0124	het	c.-79A>G
436	R26-0664	HBV-0141	het	c.92+6T>C
437	R26-0666	HBV-0001	het	c.20A>T
438	R26-0667	HBV-0002	het	c.19G>A
439	R26-0668	HBV-0001	het	c.20A>T
440	R26-0670	HBV-0133	het	c.220G>A
441	R26-0671	HBV-0019	het	c.315+1G>A
442	R26-0672	HBV-0079	het	c.92+5G>C
443	R26-0673	HBV-0128	het	c.92+1G>A
444	R26-0674	HBV-0001	hom	c.20A>T
445	R26-0676	HBV-0150	het	c.377T>C
446	R26-0677	HBV-0005	het	c.364G>A
447	R26-0679	HBV-0001	hom	c.20A>T
448	R26-0683	HBV-0001	het	c.20A>T
449	R26-0684	HBV-0001	het	c.20A>T
450	R26-0686	HBV-0128	het	c.92+1G>A
451	R26-0687	HBV-0022	het	c.47G>A
452	R26-0689	HBV-0015	het	c.-78A>G
453	R26-0691	HBV-0015	het	c.-78A>G
454	R26-0692	HBV-0003	het	c.79G>A
455	R26-0693	HBV-0001	het	c.20A>T
456	R26-0694	HBV-0039	het	c.93-21G>A
457	R26-0696	HBV-0003	het	c.79G>A
458	R26-0697	HBV-0163	het	c.427T>C
459	R26-0699	HBV-0001	het	c.20A>T
460	R26-0701	HBV-0027	het	c.-18C>G
461	R26-0702	HBV-0002	het	c.19G>A
462	R26-0703	HBV-0001	het	c.20A>T
463	R26-0707	HBV-0104	het	c.118C>T
464	R26-0708	HBV-0002	het	c.19G>A
465	R26-0709	HBV-0001	hom	c.20A>T
466	R26-0710	HBV-0104	het	c.118C>T
467	R26-0711	HBV-0025	het	c.316-106C>G
468	R26-0712	HBV-0024	het	c.85dup
469	R26-0714	HBV-0036	het	c.-151C>T
470	R26-0715	HBV-0163	het	c.427T>C
471	R26-0716	HBV-0003	het	c.79G>A
472	R26-0717	HBV-0083	het	c.52A>T
473	R26-0718	HBV-0023	het	c.59A>G
474	R26-0720	HBV-0039	het	c.93-21G>A
475	R26-0721	HBV-0079	het	c.92+5G>C
476	R26-0722	HBV-0035	het	c.316-197C>T
477	R26-0723	HBV-0141	het	c.92+6T>C
478	R26-0724	HBV-0001	het	c.20A>T
479	R26-0725	HBV-0005	het	c.364G>A
480	R26-0726	HBV-0163	het	c.427T>C
481	R26-0728	HBV-0122	het	c.207C>G
482	R26-0729	HBV-0003	het	c.79G>A
483	R26-0730	HBV-0001	het	c.20A>T
484	R26-0731	HBV-0144	het	c.20del
485	R26-0733	HBV-0144	het	c.20del
486	R26-0734	HBV-0001	het	c.20A>T
487	R26-0735	HBV-0124	het	c.-79A>G
488	R26-0736	HBV-0015	het	c.-78A>G
489	R26-0738	HBV-0118	het	c.155delC
490	R26-0739	HBV-0083	het	c.52A>T
491	R26-0740	HBV-0201	het	c.271G>T
492	R26-0741	HBV-0052	het	c.316-2A>G
493	R26-0742	HBV-0003	het	c.79G>A
494	R26-0743	HBV-0001	het	c.20A>T
495	R26-0743	HBV-0002	het	c.19G>A
496	R26-0745	HBV-0010	het	c.92+5G>T
497	R26-0747	HBV-0150	het	c.377T>C
498	R26-0748	HBV-0198	het	c.92+1G>T
\.


--
-- Data for Name: variant; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.variant (variant_id, gene, transcript, hgvs_c, hgvs_p, common_name, chrom, g_start, g_end, genome_build, beta_class, comment_code, status, created_at, updated_at, updated_by, superseded_by) FROM stdin;
HBV-0007	HBB	NM_000518.5	c.-137C>G	\N	-87 (C>G)	11	5227158	5227158	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0012	HBB	NM_000518.5	c.-137C>A	\N	-87 (C>A)	11	5227158	5227158	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0015	HBB	NM_000518.5	c.-78A>G	\N	-28 (A>G)	11	5227099	5227099	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0019	HBB	NM_000518.5	c.315+1G>A	p.?	IVS2-1 (G>A)	11	5226576	5226576	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0025	HBB	NM_000518.5	c.316-106C>G	\N	IVS2-745 (C>G)	11	5225832	5225832	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0026	HBB	NM_000518.5	c.-78A>C	\N	-28 (A>C)	11	5227099	5227099	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0028	HBB	NM_000518.5	c.*110T>C	\N	Poly A (AATAAA>AACAAA)	11	5225488	5225488	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0031	HBB	NM_000518.5	c.*110T>A	\N	Poly A (AATAAA>AAAAAA)	11	5225488	5225488	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0035	HBB	NM_000518.5	c.316-197C>T	\N	IVS2-654 (C>T)	11	5225923	5225923	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0036	HBB	NM_000518.5	c.-151C>T	\N	-101 (C>T)	11	5227172	5227172	GRCh38	b++	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0038	HBB	NM_000518.5	c.-136C>G	\N	-86 (C>G)	11	5227157	5227157	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0039	HBB	NM_000518.5	c.93-21G>A	\N	IVS1-110 (G>A)	11	5226820	5226820	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0041	HBB	NM_000518.5	c.316-1G>A	p.?	IVS2-850 (G>A)	11	5225727	5225727	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0042	HBB	NM_000518.5	c.-80T>A	\N	-30 (T>A)	11	5227101	5227101	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0043	HBB	NM_000518.5	c.316-14T>G	\N	IVS2-837 (T>G)	11	5225740	5225740	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0045	HBB	NM_000518.5	c.*113A>G	\N	Poly A (AATAAA>AATAAG)	11	5225485	5225485	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0050	HBB	NM_000518.5	c.-138C>A	\N	-88 (C>A)	11	5227159	5227159	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0052	HBB	NM_000518.5	c.316-2A>G	p.?	IVS2-849 (A>G)	11	5225728	5225728	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0001	HBB	NM_000518.5	c.20A>T	p.(Glu7Val)	Hb S	11	5227002	5227002	GRCh38	var	C07	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0027	HBB	NM_000518.5	c.-18C>G	\N	CAP+33 (C>G)	11	5227039	5227039	GRCh38	b++	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0049	HBB	NM_000518.5	c.92+2T>A	p.?	IVS1-2 (T>A)	11	5226928	5226928	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-21 22:10:04.113276+00	mprice	\N
HBV-0051	HBB	NM_000518.5	c.92+2T>C	p.?	IVS1-2 (T>C)	11	5226928	5226928	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-21 22:10:04.113276+00	mprice	\N
HBV-0010	HBB	NM_000518.5	c.92+5G>T	\N	IVS1-5 (G>T)	11	5226925	5226925	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-21 22:10:04.113276+00	mprice	\N
HBV-0055	HBB	NM_000518.5	c.-142C>T	\N	-92 (C>T)	11	5227163	5227163	GRCh38	b++	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0063	HBB	NM_000518.5	c.-80T>C	\N	-30 (T>C)	11	5227101	5227101	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0067	HBB	NM_000518.5	c.*111A>G	\N	Poly A (AATAAA>AATGAA)	11	5225487	5225487	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0070	HBB	NM_000518.5	c.316-3C>A	\N	IVS2-848 (C>A)	11	5225729	5225729	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0071	HBB	NM_000518.5	c.316-2A>C	p.?	IVS2-849 (A>C)	11	5225728	5225728	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0075	HBB	NM_000518.5	c.-29G>A	\N	CAP+22 (G>A)	11	5227050	5227050	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0077	HBB	NM_000518.5	c.-81A>G	\N	-31 (A>G)	11	5227102	5227102	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0107	HBB	NM_000518.5	c.-138C>T	\N	-88 (C>T)	11	5227159	5227159	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0056	HBB	NM_000518.5	c.224G>T	p.(Gly75Val)	Hb Bushwick	11	5226668	5226668	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0087	HBA2	NM_000517.6	c.*94A>G	\N	Poly A (AATAAA>AATAAG)	16	173694	173694	GRCh38	alpha	C09	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0066	HBB	NM_000518.5	c.92+2T>G	p.?	IVS1-2 (T>G)	11	5226928	5226928	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-21 22:10:04.113276+00	mprice	\N
HBV-0086	HBB	NM_000518.5	c.92+5G>A	\N	IVS1-5 (G>A)	11	5226925	5226925	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-21 22:10:04.113276+00	mprice	\N
HBV-0079	HBB	NM_000518.5	c.92+5G>C	\N	IVS1-5 (G>C)	11	5226925	5226925	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-21 22:10:04.113276+00	mprice	\N
HBV-0114	HBB	NM_000518.5	c.316-3C>G	\N	IVS2-848 (C>G)	11	5225729	5225729	GRCh38	b+	C01	active	2019-09-09 16:34:40+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0124	HBB	NM_000518.5	c.-79A>G	\N	-29 (A>G)	11	5227100	5227100	GRCh38	b+	C01	active	2020-05-16 18:43:55+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0125	HBB	NM_000518.5	c.316-7C>G	\N	IVS2-844 (C>G)	11	5225733	5225733	GRCh38	b+	C01	active	2020-06-10 15:43:20+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0137	HBB	NM_000518.5	c.93-15T>G	\N	IVS1-116 (T>G)	11	5226814	5226814	GRCh38	b0	C01	active	2021-04-06 14:23:46+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0146	HBB	NM_000518.5	c.316-146T>G	\N	IVS2-705 (T>G)	11	5225872	5225872	GRCh38	b+	C01	active	2021-11-17 16:34:03+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0161	HBB	NM_000518.5	c.93-1G>A	p.?	IVS1-130 (G>A)	11	5226800	5226800	GRCh38	b0	C01	active	2022-11-27 15:16:23+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0128	HBB	NM_000518.5	c.92+1G>A	p.?	IVS1-1 (G>A)	11	5226929	5226929	GRCh38	b0	C01	active	2020-08-24 20:01:51+00	2026-07-21 22:10:04.113276+00	mprice	\N
HBV-0141	HBB	NM_000518.5	c.92+6T>C	\N	IVS1-6 (T>C)	11	5226924	5226924	GRCh38	b+	C01	active	2021-07-15 19:17:48+00	2026-08-03 13:05:22.731408+00	mprice	\N
HBV-0173	HBB	NM_000518.5	c.93-2A>G	p.?	IVS1-129 (A>G)	11	5226801	5226801	GRCh38	b0	C01	active	2023-09-23 17:12:14+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0190	HBB	NM_000518.5	c.93-1G>C	p.?	IVS1-130 (G>C)	11	5226800	5226800	GRCh38	b0	C01	active	2024-11-21 16:37:48+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0191	HBB	NM_000518.5	c.-137C>T	\N	-87 (C>T)	11	5227158	5227158	GRCh38	b+	C01	active	2024-12-16 19:38:10+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0192	HBB	NM_000518.5	c.-140C>T	\N	-90 (C>T)	11	5227161	5227161	GRCh38	b+	C01	active	2025-01-10 15:51:56+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0014	HBB	NM_000518.5	c.126_129del	p.(Phe42LeufsTer19)	Codons 41/42 (-TTCT)	11	5226763	5226766	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0005	HBB	NM_000518.5	c.364G>A	p.(Glu122Lys)	Hb O-Arab	11	5225678	5225678	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0003	HBB	NM_000518.5	c.79G>A	p.(Glu26Lys)	Hb E	11	5226943	5226943	GRCh38	b+	C08	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0004	HBB	NM_000518.5	c.364G>C	p.(Glu122Gln)	Hb D-Punjab	11	5225678	5225678	GRCh38	var	C07	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0006	HBB	NM_000518.5	c.-50A>C	\N	CAP+1 (A>C)	11	5227071	5227071	GRCh38	b++	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0008	HBB	NM_000518.5	c.364G>T	p.(Glu122Ter)	Codon 121 (GAA>TAA)	11	5225678	5225678	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0009	HBB	NM_000518.5	c.1A>G	p.(Met1?)	Initiation codon (ATG>GTG)	11	5227021	5227021	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0011	HBB	NM_000518.5	c.50G>A	p.(Gly17Asp)	Hb J-Baltimore	11	5226972	5226972	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0013	HBB	NM_000518.5	c.277C>T	p.(His93Tyr)	Hb M-Hyde Park	11	5226615	5226615	GRCh38	var	C06	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0016	HBB	NM_000518.5	c.90C>T	p.(Gly30=)	Codon 29 (GGC>GGT)	11	5226932	5226932	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0018	HBB	NM_000518.5	c.212C>A	p.(Ala71Asp)	Hb Seattle	11	5226680	5226680	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0021	HBB	NM_000518.5	c.203T>A	p.(Val68Glu)	Hb M-Milwaukee	11	5226689	5226689	GRCh38	var	C06	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0198	HBB	NM_000518.5	c.92+1G>T	p.?	IVS1-1 (G>T)	11	5226929	5226929	GRCh38	b0	C01	active	2025-06-09 17:57:39+00	2026-07-21 22:10:04.113276+00	mprice	\N
HBV-0002	HBB	NM_000518.5	c.19G>A	p.(Glu7Lys)	Hb C	11	5227003	5227003	GRCh38	var	C07	active	2019-03-04 15:12:08+00	2026-07-23 14:31:44.087326+00	mmurray	\N
HBV-0017	HBB	NM_000518.5	c.27dup	p.(Ser10ValfsTer14)	Codons 8/9 (+G)	11	5226995	5226995	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0020	HBB	NM_000518.5	c.17_18del	p.(Pro6ArgfsTer17)	Codon 5 (-CT)	11	5227004	5227005	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0193	HBA2	NM_000517.6	c.95+2_95+6del	p.?	IVS1 donor (-TGAGG)	16	173009	173013	GRCh38	alpha	C09	active	2025-02-04 15:27:48+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0022	HBB	NM_000518.5	c.47G>A	p.(Trp16Ter)	Codon 15 (TGG>TAG)	11	5226975	5226975	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0029	HBB	NM_000518.5	c.184A>G	p.(Lys62Glu)	Hb N-Seattle	11	5226708	5226708	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0032	HBB	NM_000518.5	c.79G>T	p.(Glu27Ter)	Codon 26 (GAG>TAG)	11	5226943	5226943	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0033	HBB	NM_000518.5	c.113G>A	p.(Trp38Ter)	Codon 37 (TGG>TAG)	11	5226779	5226779	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0034	HBB	NM_000518.5	c.298G>A	p.(Asp100Asn)	Hb Kempsey	11	5226594	5226594	GRCh38	var	C05	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0037	HBB	NM_000518.5	c.140G>A	p.(Gly47Glu)	Hb K-Ibadan	11	5226752	5226752	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0040	HBB	NM_000518.5	c.3G>A	p.(Met1?)	Initiation codon (ATG>ATA)	11	5227019	5227019	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0044	HBB	NM_000518.5	c.440A>C	p.(His147Pro)	Hb York	11	5225602	5225602	GRCh38	var	C05	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0046	HBB	NM_000518.5	c.436T>C	p.(Tyr146His)	Hb Bethesda	11	5225606	5225606	GRCh38	var	C05	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0047	HBB	NM_000518.5	c.308A>G	p.(Asn103Ser)	Hb Beth Israel	11	5226584	5226584	GRCh38	var	C03	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0048	HBB	NM_000518.5	c.359G>A	p.(Gly120Asp)	Hb Fannin-Lubbock	11	5225683	5225683	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0053	HBB	NM_000518.5	c.425T>G	p.(Leu142Arg)	Hb Olmsted	11	5225617	5225617	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0057	HBB	NM_000518.5	c.266T>C	p.(Leu89Pro)	Hb Santa Ana	11	5226626	5226626	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0059	HBB	NM_000518.5	c.203T>C	p.(Val68Ala)	Hb Sydney	11	5226689	5226689	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0060	HBB	NM_000518.5	c.174C>G	p.(Asn58Lys)	Hb G-Ferrara	11	5226718	5226718	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0064	HBB	NM_000518.5	c.67G>T	p.(Glu23Ter)	Codon 22 (GAA>TAA)	11	5226955	5226955	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0065	HBB	NM_000518.5	c.365A>T	p.(Glu122Val)	Hb Beograd	11	5225677	5225677	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0069	HBB	NM_000518.5	c.107A>T	p.(Tyr36Phe)	Hb Philly	11	5226785	5226785	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0072	HBB	NM_000518.5	c.266T>G	p.(Leu89Arg)	Hb Borås	11	5226626	5226626	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-16 18:11:32.337971+00	bpatel	\N
HBV-0024	HBB	NM_000518.5	c.85dup	p.(Leu29ProfsTer16)	Codons 27/28 (+C)	11	5226937	5226937	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0030	HBB	NM_000518.5	c.51del	p.(Lys18ArgfsTer2)	Codon 16 (-C)	11	5226971	5226971	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0058	HBB	NM_000518.5	c.287dup	p.(Leu97AlafsTer6)	Codon 95 (+A)	11	5226605	5226605	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0061	HBB	NM_000518.5	c.217dup	p.(Ser73LysfsTer2)	Codons 71/72 (+A)	11	5226675	5226675	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0073	HBB	NM_000518.5	c.118C>A	p.(Gln40Lys)	Hb Alabama	11	5226774	5226774	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0074	HBB	NM_000518.5	c.341T>A	p.(Val114Glu)	Hb New York	11	5225701	5225701	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0078	HBB	NM_000518.5	c.2T>C	p.(Met1?)	Initiation codon (ATG>ACG)	11	5227020	5227020	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0081	HBB	NM_000518.5	c.75T>A	p.(Gly25=)	Codon 24 (GGT>GGA)	11	5226947	5226947	GRCh38	b+	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0083	HBB	NM_000518.5	c.52A>T	p.(Lys18Ter)	Codon 17 (AAG>TAG)	11	5226970	5226970	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0084	HBB	NM_000518.5	c.232C>G	p.(His78Asp)	Hb J-Iran	11	5226660	5226660	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0089	HBB	NM_000518.5	c.128T>C	p.(Phe43Ser)	Hb Hammersmith	11	5226764	5226764	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0090	HBB	NM_000518.5	c.245T>G	p.(Leu82Arg)	Hb Baylor	11	5226647	5226647	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0091	HBB	NM_000518.5	c.299A>C	p.(Asp100Ala)	Hb Radcliffe	11	5226593	5226593	GRCh38	var	C05	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0093	HBB	NM_000518.5	c.221A>T	p.(Asp74Val)	Hb Mobile	11	5226671	5226671	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0094	HBB	NM_000518.5	c.83C>A	p.(Ala28Asp)	Hb Volga	11	5226939	5226939	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0095	HBB	NM_000518.5	c.127T>C	p.(Phe43Leu)	Hb Louisville	11	5226765	5226765	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0096	HBB	NM_000518.5	c.296T>G	p.(Val99Gly)	Hb Nottingham	11	5226596	5226596	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0097	HBB	NM_000518.5	c.440A>T	p.(His147Leu)	Hb Cowtown	11	5225602	5225602	GRCh38	var	C05	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0099	HBB	NM_000518.5	c.374C>G	p.(Pro125Arg)	Hb Khartoum	11	5225668	5225668	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0100	HBB	NM_000518.5	c.310T>C	p.(Phe104Leu)	Hb Heathrow	11	5226582	5226582	GRCh38	var	C05	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0101	HBB	NM_000518.5	c.44T>G	p.(Leu15Arg)	Hb Sogn	11	5226978	5226978	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0102	HBB	NM_000518.5	c.82G>T	p.(Ala28Ser)	Hb Knossos	11	5226940	5226940	GRCh38	b+	C08	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0103	HBB	NM_000518.5	c.439C>G	p.(His147Asp)	Hb Hiroshima	11	5225603	5225603	GRCh38	var	C05	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0104	HBB	NM_000518.5	c.118C>T	p.(Gln40Ter)	Codon 39 (CAG>TAG)	11	5226774	5226774	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0105	HBB	NM_000518.5	c.293A>T	p.(His98Leu)	Hb Wood	11	5226599	5226599	GRCh38	var	C05	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0106	HBB	NM_000518.5	c.68A>C	p.(Glu23Ala)	Hb G-Coushatta	11	5226954	5226954	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0108	HBB	NM_000518.5	c.230C>A	p.(Ala77Asp)	Hb J-Chicago	11	5226662	5226662	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0092	HBB	NM_000518.5	c.73G>C	p.(Gly25Arg)	Hb Riverdale-Bronx	11	5226949	5226949	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0068	HBB	NM_000518.5	c.224G>A	p.(Gly75Asp)	Hb Shepherds Bush	11	5226668	5226668	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0076	HBB	NM_000518.5	c.346G>C	p.(Ala116Pro)	Hb Madrid	11	5225696	5225696	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0111	HBB	NM_000518.5	c.415G>C	p.(Ala139Pro)	Hb Brockton	11	5225627	5225627	GRCh38	var	C04	active	2019-06-26 17:25:07+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0112	HBB	NM_000518.5	c.327C>G	p.(Asn109Lys)	Hb Presbyterian	11	5225715	5225715	GRCh38	var	C03	active	2019-07-21 14:41:14+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0113	HBB	NM_000518.5	c.169G>C	p.(Gly57Arg)	Hb Hamadan	11	5226723	5226723	GRCh38	var	C02	active	2019-08-15 18:47:42+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0115	HBB	NM_000518.5	c.283G>A	p.(Asp95Asn)	Hb Bunbury	11	5226609	5226609	GRCh38	var	C05	active	2019-10-04 14:36:16+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0116	HBB	NM_000518.5	c.334G>T	p.(Val112Phe)	Hb Peterborough	11	5225708	5225708	GRCh38	var	C04	active	2019-10-29 15:47:35+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0117	HBB	NM_000518.5	c.308A>C	p.(Asn103Thr)	Hb Kansas	11	5226584	5226584	GRCh38	var	C03	active	2019-11-23 13:12:24+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0119	HBB	NM_000518.5	c.428C>A	p.(Ala143Asp)	Hb Ohio	11	5225614	5225614	GRCh38	var	C05	active	2020-01-12 15:49:34+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0120	HBB	NM_000518.5	c.263C>A	p.(Thr88Lys)	Hb D-Ibadan	11	5226629	5226629	GRCh38	var	C02	active	2020-02-06 18:34:35+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0121	HBB	NM_000518.5	c.328G>A	p.(Val110Met)	Hb San Diego	11	5225714	5225714	GRCh38	var	C05	active	2020-03-02 14:11:52+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0123	HBB	NM_000518.5	c.432C>G	p.(His144Gln)	Hb Little Rock	11	5225610	5225610	GRCh38	var	C05	active	2020-04-21 20:52:53+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0127	HBB	NM_000518.5	c.436T>A	p.(Tyr146Asn)	Hb Osler	11	5225606	5225606	GRCh38	var	C05	active	2020-07-30 17:49:47+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0129	HBB	NM_000518.5	c.208G>A	p.(Gly70Ser)	Hb City of Hope	11	5226684	5226684	GRCh38	var	C02	active	2020-09-18 15:10:50+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0130	HBB	NM_000518.5	c.271G>A	p.(Glu91Lys)	Hb Agenogi	11	5226621	5226621	GRCh38	var	C03	active	2020-10-13 18:55:04+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0133	HBB	NM_000518.5	c.220G>A	p.(Asp74Asn)	Hb Korle-Bu	11	5226672	5226672	GRCh38	var	C02	active	2020-12-27 18:31:17+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0134	HBB	NM_000518.5	c.170G>A	p.(Gly57Asp)	Hb J-Bangkok	11	5226722	5226722	GRCh38	var	C02	active	2021-01-21 19:32:55+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0135	HBB	NM_000518.5	c.142G>A	p.(Asp48Asn)	Hb G-Copenhagen	11	5226750	5226750	GRCh38	var	C02	active	2021-02-15 14:29:07+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0136	HBB	NM_000518.5	c.251G>A	p.(Gly84Asp)	Hb Pyrgos	11	5226641	5226641	GRCh38	var	C02	active	2021-03-12 20:57:45+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0138	HBB	NM_000518.5	c.315G>C	p.(Arg105Ser)	Hb Camperdown	11	5226577	5226577	GRCh38	var	C02	active	2021-05-01 14:14:16+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0082	HBB	NM_000518.5	c.269G>A	p.(Ser90Asn)	Hb Créteil	11	5226623	5226623	GRCh38	var	C05	active	2019-03-04 15:12:08+00	2026-07-16 18:13:39.347144+00	bpatel	\N
HBV-0085	HBB	NM_000518.5	c.23A>G	p.(Glu8Gly)	Hb G-San José	11	5226999	5226999	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-16 18:15:46.356317+00	bpatel	\N
HBV-0080	HBB	NM_000518.5	c.203_204del	p.(Val68AlafsTer5)	Codon 67 (-TG)	11	5226688	5226689	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0139	HBB	NM_000518.5	c.280T>C	p.(Cys94Arg)	Hb Okazaki	11	5226612	5226612	GRCh38	var	C05	active	2021-05-26 17:04:33+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0140	HBB	NM_000518.5	c.278A>C	p.(His93Pro)	Hb Newcastle	11	5226614	5226614	GRCh38	var	C04	active	2021-06-20 16:08:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0142	HBB	NM_000518.5	c.122G>A	p.(Arg41Lys)	Hb Athens-GA	11	5226770	5226770	GRCh38	var	C05	active	2021-08-09 15:27:19+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0143	HBB	NM_000518.5	c.353A>G	p.(His118Arg)	Hb P-Galveston	11	5225689	5225689	GRCh38	var	C02	active	2021-09-03 13:27:51+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0145	HBB	NM_000518.5	c.243C>G	p.(Asn81Lys)	Hb G-Szuhu	11	5226649	5226649	GRCh38	var	C02	active	2021-10-23 16:11:21+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0153	HBB	NM_000518.5	c.325A>G	p.(Asn109Asp)	Hb Yoshizuka	11	5225717	5225717	GRCh38	var	C03	active	2022-05-11 15:55:39+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0154	HBB	NM_000518.5	c.86T>C	p.(Leu29Pro)	Hb Genova	11	5226936	5226936	GRCh38	var	C04	active	2022-06-05 16:32:06+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0156	HBB	NM_000518.5	c.275T>C	p.(Leu92Pro)	Hb Sabine	11	5226617	5226617	GRCh38	var	C04	active	2022-07-25 17:06:02+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0158	HBB	NM_000518.5	c.131A>C	p.(Glu44Ala)	Hb G-Galveston	11	5226761	5226761	GRCh38	var	C02	active	2022-09-13 19:57:29+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0159	HBB	NM_000518.5	c.44T>C	p.(Leu15Pro)	Hb Saki	11	5226978	5226978	GRCh38	var	C04	active	2022-10-08 19:47:59+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0160	HBB	NM_000518.5	c.361A>G	p.(Lys121Glu)	Hb Hijiyama	11	5225681	5225681	GRCh38	var	C02	active	2022-11-02 15:21:40+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0165	HBB	NM_000518.5	c.380T>A	p.(Val127Glu)	Hb Hofu	11	5225662	5225662	GRCh38	var	C02	active	2023-03-07 15:03:34+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0166	HBB	NM_000518.5	c.29C>G	p.(Ser10Cys)	Hb Porto Alegre	11	5226993	5226993	GRCh38	var	C02	active	2023-04-01 15:49:15+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0167	HBB	NM_000518.5	c.67G>A	p.(Glu23Lys)	Hb E-Saskatoon	11	5226955	5226955	GRCh38	var	C02	active	2023-04-26 20:15:21+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0168	HBB	NM_000518.5	c.155C>G	p.(Pro52Arg)	Hb Willamette	11	5226737	5226737	GRCh38	var	C04	active	2023-05-21 15:30:01+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0170	HBB	NM_000518.5	c.431A>C	p.(His144Pro)	Hb Syracuse	11	5225611	5225611	GRCh38	var	C05	active	2023-07-10 20:36:56+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0171	HBB	NM_000518.5	c.422C>A	p.(Ala141Asp)	Hb Himeji	11	5225620	5225620	GRCh38	var	C02	active	2023-08-04 14:48:23+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0174	HBB	NM_000518.5	c.93G>C	p.(Arg31Ser)	Hb Tacoma	11	5226799	5226799	GRCh38	var	C04	active	2023-10-18 16:19:04+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0175	HBB	NM_000518.5	c.283G>C	p.(Asp95His)	Hb Barcelona	11	5226609	5226609	GRCh38	var	C05	active	2023-11-12 16:59:55+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0177	HBB	NM_000518.5	c.249G>C	p.(Lys83Asn)	Hb Providence	11	5226643	5226643	GRCh38	var	C02	active	2024-01-01 14:57:56+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0178	HBB	NM_000518.5	c.113G>C	p.(Trp38Ser)	Hb Hirose	11	5226779	5226779	GRCh38	var	C05	active	2024-01-26 18:00:33+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0181	HBB	NM_000518.5	c.194G>A	p.(Gly65Asp)	Hb J-Calabria	11	5226698	5226698	GRCh38	var	C04	active	2024-04-10 18:20:05+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0182	HBB	NM_000518.5	c.186G>C	p.(Lys62Asn)	Hb Hikari	11	5226706	5226706	GRCh38	var	C02	active	2024-05-05 14:43:04+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0183	HBB	NM_000518.5	c.437A>G	p.(Tyr146Cys)	Hb Rainier	11	5225605	5225605	GRCh38	var	C05	active	2024-05-30 19:19:59+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0184	HBB	NM_000518.5	c.298G>C	p.(Asp100His)	Hb Yakima	11	5226594	5226594	GRCh38	var	C05	active	2024-06-24 20:33:46+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0185	HBB	NM_000518.5	c.431A>G	p.(His144Arg)	Hb Abruzzo	11	5225611	5225611	GRCh38	var	C05	active	2024-07-19 17:10:17+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0187	HBB	NM_000518.5	c.215T>C	p.(Phe72Ser)	Hb Christchurch	11	5226677	5226677	GRCh38	var	C04	active	2024-09-07 13:50:26+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0188	HBB	NM_000518.5	c.20A>C	p.(Glu7Ala)	Hb G-Makassar	11	5227002	5227002	GRCh38	var	C02	active	2024-10-02 14:52:18+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0189	HBB	NM_000518.5	c.86T>A	p.(Leu29Gln)	Hb St. Louis	11	5226936	5226936	GRCh38	var	C04	active	2024-10-27 14:50:21+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0194	HBB	NM_000518.5	c.190C>T	p.(His64Tyr)	Hb M-Saskatoon	11	5226702	5226702	GRCh38	var	C06	active	2025-03-01 19:47:02+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0195	HBB	NM_000518.5	c.410G>A	p.(Gly137Asp)	Hb Hope	11	5225632	5225632	GRCh38	var	C02	active	2025-03-26 19:00:00+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0197	HBB	NM_000518.5	c.92G>C	p.(Arg31Thr)	Hb Monroe	11	5226930	5226930	GRCh38	var	C08	active	2025-05-15 18:54:29+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0199	HBB	NM_000518.5	c.394C>G	p.(Gln132Glu)	Hb Camden	11	5225648	5225648	GRCh38	var	C02	active	2026-06-29 18:41:17+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0200	HBB	NM_000518.5	c.397A>C	p.(Lys133Gln)	Hb K-Woolwich	11	5225645	5225645	GRCh38	var	C02	active	2026-06-29 18:41:17+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0098	HBB	NM_000518.5	c.157G>A	p.(Asp53Asn)	Hb Osu Christiansborg	11	5226735	5226735	GRCh38	var	C02	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0180	HBB	NM_000518.5	c.286A>G	p.(Lys96Glu)	Hb N-Baltimore	11	5226606	5226606	GRCh38	var	C02	active	2024-03-16 14:58:34+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0196	HBB	NM_000518.5	c.248A>C	p.(Lys83Thr)	Hb Rahere	11	5226644	5226644	GRCh38	var	C05	active	2025-04-20 19:44:20+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0169	HBB	NM_000518.5	c.112T>C	p.(Trp38Arg)	Hb Rothschild	11	5226780	5226780	GRCh38	var	C03	active	2023-06-15 14:02:03+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0179	HBB	NM_000518.5	c.322G>C	p.(Gly108Arg)	Hb Burke	11	5225720	5225720	GRCh38	var	C03	active	2024-02-20 17:03:20+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0054	HBA2	NM_000517.6	c.2T>C	p.(Met1?)	Initiation codon (ATG>ACG)	16	172914	172914	GRCh38	alpha	C09	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0062	HBA2	NM_000517.6	c.429A>T	p.(Ter143TyrextTer32)	Hb Pakse	16	173600	173600	GRCh38	alpha	C09	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0122	HBA2	NM_000517.6	c.207C>G	p.(Asn69Lys)	Hb G-Philadelphia	16	173236	173236	GRCh38	alpha	C09	active	2020-03-27 14:27:26+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0132	HBA2	NM_000517.6	c.179G>A	p.(Gly60Asp)	Hb Adana	16	173208	173208	GRCh38	alpha	C09	active	2020-12-02 17:39:13+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0147	HBA2	NM_000517.6	c.428A>C	p.(Ter143SerextTer32)	Hb Koya Dora	16	173599	173599	GRCh38	alpha	C09	active	2021-12-12 14:05:34+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0186	HBB	NM_000518.5	c.294C>G	p.(His98Gln)	Hb Malmö	11	5226598	5226598	GRCh38	var	C05	active	2024-08-13 19:17:10+00	2026-07-16 18:09:25.328798+00	bpatel	\N
HBV-0144	HBB	NM_000518.5	c.20del	p.(Glu7GlyfsTer13)	Codon 6 (-A)	11	5227002	5227002	GRCh38	b0	C01	active	2021-09-28 13:58:11+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0150	HBA2	NM_000517.6	c.377T>C	p.(Leu126Pro)	Hb Quong Sze	16	173548	173548	GRCh38	alpha	C09	active	2022-02-25 15:56:14+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0152	HBA2	NM_000517.6	c.142G>C	p.(Asp48His)	Hb Hasharon	16	173171	173171	GRCh38	alpha	C09	active	2022-04-16 18:51:57+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0155	HBA2	NM_000517.6	c.427T>G	p.(Ter143GluextTer32)	Hb Seal Rock	16	173598	173598	GRCh38	alpha	C09	active	2022-06-30 17:24:03+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0157	HBA2	NM_000517.6	c.427T>A	p.(Ter143LysextTer32)	Hb Icaria	16	173598	173598	GRCh38	alpha	C09	active	2022-08-19 14:56:07+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0163	HBA2	NM_000517.6	c.427T>C	p.(Ter143GlnextTer32)	Hb Constant Spring	16	173598	173598	GRCh38	alpha	C09	active	2023-01-16 19:49:03+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0126	HBB	NM_000518.5	c.191A>G	p.(His64Arg)	Hb Zürich	11	5226701	5226701	GRCh38	var	C04	active	2020-07-05 17:56:30+00	2026-07-16 18:05:11.310452+00	bpatel	\N
HBV-0151	HBB	NM_000518.5	c.295G>A	p.(Val99Met)	Hb Köln	11	5226597	5226597	GRCh38	var	C04	active	2022-03-22 16:01:38+00	2026-07-16 18:07:18.319625+00	bpatel	\N
HBV-0148	HBB	NM_000518.5	c.251del	p.(Gly84AlafsTer6)	Codons 82/83 (-G)	11	5226641	5226641	GRCh38	b0	C01	active	2022-01-06 15:44:21+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0162	HBB	NM_000518.5	c.25_26del	p.(Lys9ValfsTer14)	Codon 8 (-AA)	11	5226996	5226997	GRCh38	b0	C01	active	2022-12-22 20:20:34+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0164	HBB	NM_000518.5	c.126del	p.(Phe43LeufsTer19)	Codon 41 (-C)	11	5226766	5226766	GRCh38	b0	C01	active	2023-02-10 16:10:21+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0088	HBB	NM_000518.5	c.22_24del	p.(Glu8del)	Hb Leiden	11	5226998	5227000	GRCh38	var	C04	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0109	HBB	NM_000518.5	c.135del	p.(Phe46LeufsTer16)	Codon 44 (-C)	11	5226757	5226757	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0110	HBB	NM_000518.5	c.112del	p.(Trp38GlyfsTer24)	Codons 36/37 (-T)	11	5226780	5226780	GRCh38	b0	C01	active	2019-03-04 15:12:08+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0172	HBB	NM_000518.5	c.36del	p.(Thr13LeufsTer7)	Codon 11 (-T)	11	5226986	5226986	GRCh38	b0	C01	active	2023-08-29 20:26:07+00	2026-07-14 21:42:26.902117+00	mprice	\N
HBV-0023	HBB	NM_000518.5	c.59A>G	p.(Asn20Ser)	Hb Malay	11	5248193	5248193	GRCh38	b+	C08	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0118	HBB	NM_000518.5	c.155delC	p.(Pro52LeufsTer10)	Codon 51 (-C)	11	5247967	5247967	GRCh38	b0	C01	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0131	HBB	NM_000518.5	c.184A>T	p.(Lys62Ter)	Codon 61 (AAG>TAG)	11	5247938	5247938	GRCh38	b0	C01	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0149	HBB	NM_000518.5	c.74G>T	p.(Gly25Val)	Hb Savannah	11	5248178	5248178	GRCh38	var	C04	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0176	HBB	NM_000518.5	c.84_85insC	p.(Leu29ProfsTer16)	Codon 28 (+C)	11	5248167	5248168	GRCh38	b0	C01	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0201	HBB	NM_000518.5	c.271G>T	p.(Glu91Ter)	Codon 90 (GAG>TAG)	11	5247851	5247851	GRCh38	b0	C01	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0202	HBB	NM_000518.5	c.380T>G	p.(Val127Gly)	Hb Dhonburi	11	5246892	5246892	GRCh38	b+	C04	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0203	HBB	NM_000518.5	c.108C>A	p.(Tyr36Ter)	Codon 35 (TAC>TAA)	11	5226784	5226784	GRCh38	b0	C01	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0204	HBB	NM_000518.5	c.130G>T	p.(Glu44Ter)	Codon 43 (GAG>TAG)	11	5226762	5226762	GRCh38	b0	C01	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0205	HBB	NM_000518.5	c.93-3T>G	\N	IVS1-128 (T>G)	11	5226802	5226802	GRCh38	b+	C01	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
HBV-0206	HBB	NM_000518.5	c.315+5G>C	\N	IVS2-5 (G>C)	11	5226572	5226572	GRCh38	b+	C01	active	2026-08-19 19:21:03.870655+00	2026-08-19 19:21:03.870655+00	mmurray	\N
\.


--
-- Data for Name: variant_citation; Type: TABLE DATA; Schema: public; Owner: globin_owner
--

COPY public.variant_citation (citation_id, variant_id, lit_ref, note, added_at) FROM stdin;
1	HBV-0001	LIT-0147	case series	2025-11-18 20:06:55+00
2	HBV-0001	LIT-0566	review	2025-11-18 20:06:55+00
3	HBV-0001	LIT-0648	review	2025-11-18 20:06:55+00
4	HBV-0001	LIT-0574	first description	2025-11-18 20:06:55+00
5	HBV-0002	LIT-0314	functional study	2025-11-18 20:06:55+00
6	HBV-0002	LIT-0441	functional study	2025-11-18 20:06:55+00
7	HBV-0002	LIT-0600	review	2025-11-18 20:06:55+00
8	HBV-0002	LIT-0681	functional study	2025-11-18 20:06:55+00
9	HBV-0003	LIT-0324	population frequency	2025-11-18 20:06:55+00
10	HBV-0003	LIT-0422	first description	2025-11-18 20:06:55+00
11	HBV-0003	LIT-0338	review	2025-11-18 20:06:55+00
12	HBV-0003	LIT-0668	functional study	2025-11-18 20:06:55+00
13	HBV-0004	LIT-0181	population frequency	2025-11-18 20:06:55+00
14	HBV-0004	LIT-0203	first description	2025-11-18 20:06:55+00
15	HBV-0004	LIT-0555	review	2025-11-18 20:06:55+00
16	HBV-0004	LIT-0434	case series	2025-11-18 20:06:55+00
17	HBV-0005	LIT-0702	case series	2025-11-18 20:06:55+00
18	HBV-0005	LIT-0269	review	2025-11-18 20:06:55+00
19	HBV-0005	LIT-0607	functional study	2025-11-18 20:06:55+00
20	HBV-0005	LIT-0360	functional study	2025-11-18 20:06:55+00
21	HBV-0006	LIT-0521	functional study	2025-11-18 20:06:55+00
22	HBV-0006	LIT-0501	population frequency	2025-11-18 20:06:55+00
23	HBV-0007	LIT-0257	first description	2025-11-18 20:06:55+00
24	HBV-0007	LIT-0387	population frequency	2025-11-18 20:06:55+00
25	HBV-0008	LIT-0417	functional study	2025-11-18 20:06:55+00
26	HBV-0008	LIT-0104	first description	2025-11-18 20:06:55+00
27	HBV-0009	LIT-0220	population frequency	2025-11-18 20:06:55+00
28	HBV-0010	LIT-0692	functional study	2025-11-18 20:06:55+00
29	HBV-0011	LIT-0329	functional study	2025-11-18 20:06:55+00
30	HBV-0011	LIT-0193	hematology data	2025-11-18 20:06:55+00
31	HBV-0012	LIT-0736	hematology data	2025-11-18 20:06:55+00
32	HBV-0013	LIT-0275	functional study	2025-11-18 20:06:55+00
33	HBV-0015	LIT-0407	hematology data	2025-11-18 20:06:55+00
34	HBV-0015	LIT-0626	case series	2025-11-18 20:06:55+00
35	HBV-0016	LIT-0240	population frequency	2025-11-18 20:06:55+00
36	HBV-0017	LIT-0636	review	2025-11-18 20:06:55+00
37	HBV-0017	LIT-0393	hematology data	2025-11-18 20:06:55+00
38	HBV-0018	LIT-0568	first description	2025-11-18 20:06:55+00
39	HBV-0019	LIT-0634	first description	2025-11-18 20:06:55+00
40	HBV-0019	LIT-0540	functional study	2025-11-18 20:06:55+00
41	HBV-0020	LIT-0500	population frequency	2025-11-18 20:06:55+00
42	HBV-0020	LIT-0154	review	2025-11-18 20:06:55+00
43	HBV-0021	LIT-0697	functional study	2025-11-18 20:06:55+00
44	HBV-0021	LIT-0328	case series	2025-11-18 20:06:55+00
45	HBV-0022	LIT-0149	functional study	2025-11-18 20:06:55+00
46	HBV-0022	LIT-0719	hematology data	2025-11-18 20:06:55+00
47	HBV-0022	LIT-0448	population frequency	2025-11-18 20:06:55+00
48	HBV-0022	LIT-0742	functional study	2025-11-18 20:06:55+00
49	HBV-0023	LIT-0724	hematology data	2025-11-18 20:06:55+00
50	HBV-0023	LIT-0178	population frequency	2025-11-18 20:06:55+00
51	HBV-0023	LIT-0346	first description	2025-11-18 20:06:55+00
52	HBV-0024	LIT-0341	first description	2025-11-18 20:06:55+00
53	HBV-0025	LIT-0666	population frequency	2025-11-18 20:06:55+00
54	HBV-0026	LIT-0676	case series	2025-11-18 20:06:55+00
55	HBV-0027	LIT-0378	case series	2025-11-18 20:06:55+00
56	HBV-0027	LIT-0534	hematology data	2025-11-18 20:06:55+00
57	HBV-0028	LIT-0720	population frequency	2025-11-18 20:06:55+00
58	HBV-0029	LIT-0361	first description	2025-11-18 20:06:55+00
59	HBV-0030	LIT-0212	hematology data	2025-11-18 20:06:55+00
60	HBV-0030	LIT-0252	review	2025-11-18 20:06:55+00
61	HBV-0031	LIT-0530	functional study	2025-11-18 20:06:55+00
62	HBV-0032	LIT-0207	case series	2025-11-18 20:06:55+00
63	HBV-0035	LIT-0208	first description	2025-11-18 20:06:55+00
64	HBV-0036	LIT-0382	case series	2025-11-18 20:06:55+00
65	HBV-0036	LIT-0233	population frequency	2025-11-18 20:06:55+00
66	HBV-0037	LIT-0293	review	2025-11-18 20:06:55+00
67	HBV-0037	LIT-0348	case series	2025-11-18 20:06:55+00
68	HBV-0038	LIT-0458	review	2025-11-18 20:06:55+00
69	HBV-0038	LIT-0268	first description	2025-11-18 20:06:55+00
70	HBV-0040	LIT-0556	functional study	2025-11-18 20:06:55+00
71	HBV-0041	LIT-0392	first description	2025-11-18 20:06:55+00
72	HBV-0042	LIT-0432	review	2025-11-18 20:06:55+00
73	HBV-0043	LIT-0363	population frequency	2025-11-18 20:06:55+00
74	HBV-0044	LIT-0543	case series	2025-11-18 20:06:55+00
75	HBV-0046	LIT-0682	first description	2025-11-18 20:06:55+00
76	HBV-0046	LIT-0476	population frequency	2025-11-18 20:06:55+00
77	HBV-0048	LIT-0691	population frequency	2025-11-18 20:06:55+00
78	HBV-0048	LIT-0327	functional study	2025-11-18 20:06:55+00
79	HBV-0049	LIT-0189	functional study	2025-11-18 20:06:55+00
80	HBV-0050	LIT-0651	first description	2025-11-18 20:06:55+00
81	HBV-0051	LIT-0192	first description	2025-11-18 20:06:55+00
82	HBV-0052	LIT-0442	population frequency	2025-11-18 20:06:55+00
83	HBV-0054	LIT-0234	functional study	2025-11-18 20:06:55+00
84	HBV-0055	LIT-0142	population frequency	2025-11-18 20:06:55+00
85	HBV-0055	LIT-0650	functional study	2025-11-18 20:06:55+00
86	HBV-0056	LIT-0153	review	2025-11-18 20:06:55+00
87	HBV-0056	LIT-0126	population frequency	2025-11-18 20:06:55+00
88	HBV-0057	LIT-0461	first description	2025-11-18 20:06:55+00
89	HBV-0057	LIT-0144	review	2025-11-18 20:06:55+00
90	HBV-0059	LIT-0270	population frequency	2025-11-18 20:06:55+00
91	HBV-0060	LIT-0241	case series	2025-11-18 20:06:55+00
92	HBV-0063	LIT-0398	hematology data	2025-11-18 20:06:55+00
93	HBV-0063	LIT-0162	functional study	2025-11-18 20:06:55+00
94	HBV-0064	LIT-0741	case series	2025-11-18 20:06:55+00
95	HBV-0065	LIT-0159	population frequency	2025-11-18 20:06:55+00
96	HBV-0065	LIT-0130	first description	2025-11-18 20:06:55+00
97	HBV-0066	LIT-0152	hematology data	2025-11-18 20:06:55+00
98	HBV-0067	LIT-0215	review	2025-11-18 20:06:55+00
99	HBV-0068	LIT-0754	case series	2025-11-18 20:06:55+00
100	HBV-0069	LIT-0429	case series	2025-11-18 20:06:55+00
101	HBV-0070	LIT-0533	functional study	2025-11-18 20:06:55+00
102	HBV-0070	LIT-0447	population frequency	2025-11-18 20:06:55+00
103	HBV-0071	LIT-0217	population frequency	2025-11-18 20:06:55+00
104	HBV-0071	LIT-0569	hematology data	2025-11-18 20:06:55+00
105	HBV-0073	LIT-0587	review	2025-11-18 20:06:55+00
106	HBV-0074	LIT-0647	functional study	2025-11-18 20:06:55+00
107	HBV-0074	LIT-0419	population frequency	2025-11-18 20:06:55+00
108	HBV-0075	LIT-0115	first description	2025-11-18 20:06:55+00
109	HBV-0076	LIT-0674	case series	2025-11-18 20:06:55+00
110	HBV-0076	LIT-0605	population frequency	2025-11-18 20:06:55+00
111	HBV-0077	LIT-0717	review	2025-11-18 20:06:55+00
112	HBV-0077	LIT-0739	population frequency	2025-11-18 20:06:55+00
113	HBV-0078	LIT-0143	case series	2025-11-18 20:06:55+00
114	HBV-0078	LIT-0245	functional study	2025-11-18 20:06:55+00
115	HBV-0079	LIT-0243	review	2025-11-18 20:06:55+00
116	HBV-0081	LIT-0653	first description	2025-11-18 20:06:55+00
117	HBV-0082	LIT-0168	case series	2025-11-18 20:06:55+00
118	HBV-0084	LIT-0316	review	2025-11-18 20:06:55+00
119	HBV-0085	LIT-0695	population frequency	2025-11-18 20:06:55+00
120	HBV-0086	LIT-0577	case series	2025-11-18 20:06:55+00
121	HBV-0087	LIT-0161	hematology data	2025-11-18 20:06:55+00
122	HBV-0088	LIT-0362	functional study	2025-11-18 20:06:55+00
123	HBV-0089	LIT-0127	review	2025-11-18 20:06:55+00
124	HBV-0090	LIT-0254	population frequency	2025-11-18 20:06:55+00
125	HBV-0091	LIT-0124	first description	2025-11-18 20:06:55+00
126	HBV-0092	LIT-0267	first description	2025-11-18 20:06:55+00
127	HBV-0094	LIT-0122	population frequency	2025-11-18 20:06:55+00
128	HBV-0095	LIT-0687	review	2025-11-18 20:06:55+00
129	HBV-0095	LIT-0518	case series	2025-11-18 20:06:55+00
130	HBV-0096	LIT-0229	review	2025-11-18 20:06:55+00
131	HBV-0096	LIT-0673	population frequency	2025-11-18 20:06:55+00
132	HBV-0097	LIT-0355	hematology data	2025-11-18 20:06:55+00
133	HBV-0098	LIT-0401	review	2025-11-18 20:06:55+00
134	HBV-0099	LIT-0170	hematology data	2025-11-18 20:06:55+00
135	HBV-0099	LIT-0550	first description	2025-11-18 20:06:55+00
136	HBV-0100	LIT-0582	hematology data	2025-11-18 20:06:55+00
137	HBV-0100	LIT-0368	first description	2025-11-18 20:06:55+00
138	HBV-0101	LIT-0391	first description	2025-11-18 20:06:55+00
139	HBV-0102	LIT-0689	hematology data	2025-11-18 20:06:55+00
140	HBV-0103	LIT-0277	hematology data	2025-11-18 20:06:55+00
141	HBV-0104	LIT-0213	functional study	2025-11-18 20:06:55+00
142	HBV-0104	LIT-0649	hematology data	2025-11-18 20:06:55+00
143	HBV-0105	LIT-0759	first description	2025-11-18 20:06:55+00
144	HBV-0106	LIT-0627	functional study	2025-11-18 20:06:55+00
145	HBV-0106	LIT-0733	population frequency	2025-11-18 20:06:55+00
146	HBV-0107	LIT-0595	hematology data	2025-11-18 20:06:55+00
147	HBV-0107	LIT-0609	case series	2025-11-18 20:06:55+00
148	HBV-0109	LIT-0755	functional study	2025-11-18 20:06:55+00
149	HBV-0111	LIT-0658	hematology data	2025-11-18 20:06:55+00
150	HBV-0112	LIT-0752	review	2025-11-18 20:06:55+00
151	HBV-0113	LIT-0727	population frequency	2025-11-18 20:06:55+00
152	HBV-0113	LIT-0158	hematology data	2025-11-18 20:06:55+00
153	HBV-0115	LIT-0457	population frequency	2025-11-18 20:06:55+00
154	HBV-0115	LIT-0214	hematology data	2025-11-18 20:06:55+00
155	HBV-0116	LIT-0723	case series	2025-11-18 20:06:55+00
156	HBV-0116	LIT-0469	case series	2025-11-18 20:06:55+00
157	HBV-0117	LIT-0416	population frequency	2025-11-18 20:06:55+00
158	HBV-0118	LIT-0747	first description	2025-11-18 20:06:55+00
159	HBV-0119	LIT-0375	case series	2025-11-18 20:06:55+00
160	HBV-0120	LIT-0591	hematology data	2025-11-18 20:06:55+00
161	HBV-0122	LIT-0414	case series	2025-11-18 20:06:55+00
162	HBV-0122	LIT-0265	review	2025-11-18 20:06:55+00
163	HBV-0123	LIT-0531	functional study	2025-11-18 20:06:55+00
164	HBV-0124	LIT-0125	hematology data	2025-11-18 20:06:55+00
165	HBV-0126	LIT-0389	hematology data	2025-11-18 20:06:55+00
166	HBV-0127	LIT-0594	functional study	2025-11-18 20:06:55+00
167	HBV-0127	LIT-0118	review	2025-11-18 20:06:55+00
168	HBV-0128	LIT-0383	population frequency	2025-11-18 20:06:55+00
169	HBV-0129	LIT-0421	review	2025-11-18 20:06:55+00
170	HBV-0130	LIT-0376	review	2025-11-18 20:06:55+00
171	HBV-0130	LIT-0351	first description	2025-11-18 20:06:55+00
172	HBV-0131	LIT-0298	functional study	2025-11-18 20:06:55+00
173	HBV-0131	LIT-0405	functional study	2025-11-18 20:06:55+00
174	HBV-0132	LIT-0326	population frequency	2025-11-18 20:06:55+00
175	HBV-0132	LIT-0641	review	2025-11-18 20:06:55+00
176	HBV-0133	LIT-0643	review	2025-11-18 20:06:55+00
177	HBV-0134	LIT-0496	hematology data	2025-11-18 20:06:55+00
178	HBV-0134	LIT-0415	first description	2025-11-18 20:06:55+00
179	HBV-0135	LIT-0337	review	2025-11-18 20:06:55+00
180	HBV-0136	LIT-0411	functional study	2025-11-18 20:06:55+00
181	HBV-0137	LIT-0592	first description	2025-11-18 20:06:55+00
182	HBV-0138	LIT-0462	review	2025-11-18 20:06:55+00
183	HBV-0139	LIT-0330	first description	2025-11-18 20:06:55+00
184	HBV-0140	LIT-0549	case series	2025-11-18 20:06:55+00
185	HBV-0140	LIT-0508	first description	2025-11-18 20:06:55+00
186	HBV-0141	LIT-0541	population frequency	2025-11-18 20:06:55+00
187	HBV-0141	LIT-0121	case series	2025-11-18 20:06:55+00
188	HBV-0142	LIT-0150	case series	2025-11-18 20:06:55+00
189	HBV-0143	LIT-0262	hematology data	2025-11-18 20:06:55+00
190	HBV-0143	LIT-0539	hematology data	2025-11-18 20:06:55+00
191	HBV-0144	LIT-0698	first description	2025-11-18 20:06:55+00
192	HBV-0145	LIT-0188	population frequency	2025-11-18 20:06:55+00
193	HBV-0145	LIT-0356	review	2025-11-18 20:06:55+00
194	HBV-0146	LIT-0413	review	2025-11-18 20:06:55+00
195	HBV-0146	LIT-0319	first description	2025-11-18 20:06:55+00
196	HBV-0147	LIT-0486	functional study	2025-11-18 20:06:55+00
197	HBV-0148	LIT-0235	review	2025-11-18 20:06:55+00
198	HBV-0148	LIT-0424	population frequency	2025-11-18 20:06:55+00
199	HBV-0149	LIT-0180	functional study	2025-11-18 20:06:55+00
200	HBV-0149	LIT-0194	first description	2025-11-18 20:06:55+00
201	HBV-0150	LIT-0538	first description	2025-11-18 20:06:55+00
202	HBV-0152	LIT-0406	population frequency	2025-11-18 20:06:55+00
203	HBV-0152	LIT-0601	first description	2025-11-18 20:06:55+00
204	HBV-0153	LIT-0109	functional study	2025-11-18 20:06:55+00
205	HBV-0154	LIT-0709	functional study	2025-11-18 20:06:55+00
206	HBV-0154	LIT-0287	hematology data	2025-11-18 20:06:55+00
207	HBV-0155	LIT-0445	case series	2025-11-18 20:06:55+00
208	HBV-0156	LIT-0195	population frequency	2025-11-18 20:06:55+00
209	HBV-0157	LIT-0615	functional study	2025-11-18 20:06:55+00
210	HBV-0158	LIT-0751	functional study	2025-11-18 20:06:55+00
211	HBV-0158	LIT-0622	case series	2025-11-18 20:06:55+00
212	HBV-0159	LIT-0635	hematology data	2025-11-18 20:06:55+00
213	HBV-0161	LIT-0370	functional study	2025-11-18 20:06:55+00
214	HBV-0162	LIT-0513	population frequency	2025-11-18 20:06:55+00
215	HBV-0162	LIT-0746	hematology data	2025-11-18 20:06:55+00
216	HBV-0163	LIT-0525	first description	2025-11-18 20:06:55+00
217	HBV-0164	LIT-0119	case series	2025-11-18 20:06:55+00
218	HBV-0165	LIT-0667	case series	2025-11-18 20:06:55+00
219	HBV-0165	LIT-0403	hematology data	2025-11-18 20:06:55+00
220	HBV-0166	LIT-0256	population frequency	2025-11-18 20:06:55+00
221	HBV-0166	LIT-0514	review	2025-11-18 20:06:55+00
222	HBV-0167	LIT-0349	first description	2025-11-18 20:06:55+00
223	HBV-0168	LIT-0359	first description	2025-11-18 20:06:55+00
224	HBV-0169	LIT-0597	hematology data	2025-11-18 20:06:55+00
225	HBV-0170	LIT-0302	review	2025-11-18 20:06:55+00
226	HBV-0172	LIT-0471	review	2025-11-18 20:06:55+00
227	HBV-0172	LIT-0282	population frequency	2025-11-18 20:06:55+00
228	HBV-0173	LIT-0548	functional study	2025-11-18 20:06:55+00
229	HBV-0174	LIT-0510	hematology data	2025-11-18 20:06:55+00
230	HBV-0175	LIT-0699	review	2025-11-18 20:06:55+00
231	HBV-0176	LIT-0222	first description	2025-11-18 20:06:55+00
232	HBV-0177	LIT-0259	first description	2025-11-18 20:06:55+00
233	HBV-0178	LIT-0656	first description	2025-11-18 20:06:55+00
234	HBV-0178	LIT-0750	population frequency	2025-11-18 20:06:55+00
235	HBV-0179	LIT-0296	population frequency	2025-11-18 20:06:55+00
236	HBV-0180	LIT-0242	functional study	2025-11-18 20:06:55+00
237	HBV-0180	LIT-0209	hematology data	2025-11-18 20:06:55+00
238	HBV-0181	LIT-0331	hematology data	2025-11-18 20:06:55+00
239	HBV-0182	LIT-0202	review	2025-11-18 20:06:55+00
240	HBV-0185	LIT-0580	case series	2025-11-18 20:06:55+00
241	HBV-0186	LIT-0114	first description	2025-11-18 20:06:55+00
242	HBV-0187	LIT-0559	case series	2025-11-18 20:06:55+00
243	HBV-0187	LIT-0466	first description	2025-11-18 20:06:55+00
244	HBV-0188	LIT-0307	review	2025-11-18 20:06:55+00
245	HBV-0189	LIT-0334	first description	2025-11-18 20:06:55+00
246	HBV-0190	LIT-0633	first description	2025-11-18 20:06:55+00
247	HBV-0191	LIT-0478	functional study	2025-11-18 20:06:55+00
248	HBV-0191	LIT-0237	population frequency	2025-11-18 20:06:55+00
249	HBV-0192	LIT-0675	review	2025-11-18 20:06:55+00
250	HBV-0193	LIT-0459	functional study	2025-11-18 20:06:55+00
251	HBV-0193	LIT-0321	case series	2025-11-18 20:06:55+00
252	HBV-0194	LIT-0292	review	2025-11-18 20:06:55+00
253	HBV-0196	LIT-0312	case series	2025-11-18 20:06:55+00
254	HBV-0197	LIT-0504	first description	2025-11-18 20:06:55+00
255	HBV-0197	LIT-0546	functional study	2025-11-18 20:06:55+00
256	HBV-0198	LIT-0394	review	2025-11-18 20:06:55+00
257	HBV-0199	LIT-0340	case series	2025-11-18 20:06:55+00
258	HBV-0200	LIT-0545	hematology data	2025-11-18 20:06:55+00
259	HBV-0029	LIT-0290	functional study	2026-07-30 16:26:12.440019+00
260	HBV-0030	LIT-0613	functional study	2026-07-30 16:26:12.440019+00
261	HBV-0034	LIT-0294	hematology data	2026-07-30 16:26:12.440019+00
262	HBV-0037	LIT-0167	functional study	2026-07-30 16:26:12.440019+00
263	HBV-0038	LIT-0637	functional study	2026-07-30 16:26:12.440019+00
264	HBV-0043	LIT-0529	hematology data	2026-07-30 16:26:12.440019+00
265	HBV-0045	LIT-0662	hematology data	2026-07-30 16:26:12.440019+00
266	HBV-0070	LIT-0385	functional study	2026-07-30 16:26:12.440019+00
267	HBV-0072	LIT-0238	case series	2026-07-30 16:26:12.440019+00
268	HBV-0080	LIT-0646	case series	2026-07-30 16:26:12.440019+00
269	HBV-0081	LIT-0632	case series	2026-07-30 16:26:12.440019+00
270	HBV-0092	LIT-0660	case series	2026-07-30 16:26:12.440019+00
271	HBV-0100	LIT-0427	functional study	2026-07-30 16:26:12.440019+00
272	HBV-0105	LIT-0289	case series	2026-07-30 16:26:12.440019+00
\.


--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE SET; Schema: public; Owner: globin_owner
--

SELECT pg_catalog.setval('public.audit_log_audit_id_seq', 781, true);


--
-- Name: report_finding_finding_id_seq; Type: SEQUENCE SET; Schema: public; Owner: globin_owner
--

SELECT pg_catalog.setval('public.report_finding_finding_id_seq', 498, true);


--
-- Name: variant_citation_citation_id_seq; Type: SEQUENCE SET; Schema: public; Owner: globin_owner
--

SELECT pg_catalog.setval('public.variant_citation_citation_id_seq', 272, true);


--
-- Name: analyte_threshold analyte_threshold_pkey; Type: CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.analyte_threshold
    ADD CONSTRAINT analyte_threshold_pkey PRIMARY KEY (analyte);


--
-- Name: audit_log audit_log_pkey; Type: CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.audit_log
    ADD CONSTRAINT audit_log_pkey PRIMARY KEY (audit_id);


--
-- Name: comment_code comment_code_pkey; Type: CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.comment_code
    ADD CONSTRAINT comment_code_pkey PRIMARY KEY (code);


--
-- Name: report_finding report_finding_pkey; Type: CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.report_finding
    ADD CONSTRAINT report_finding_pkey PRIMARY KEY (finding_id);


--
-- Name: report report_pkey; Type: CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.report
    ADD CONSTRAINT report_pkey PRIMARY KEY (report_no);


--
-- Name: variant_citation variant_citation_pkey; Type: CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.variant_citation
    ADD CONSTRAINT variant_citation_pkey PRIMARY KEY (citation_id);


--
-- Name: variant variant_pkey; Type: CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.variant
    ADD CONSTRAINT variant_pkey PRIMARY KEY (variant_id);


--
-- Name: idx_finding_variant; Type: INDEX; Schema: public; Owner: globin_owner
--

CREATE INDEX idx_finding_variant ON public.report_finding USING btree (variant_id);


--
-- Name: idx_variant_gpos; Type: INDEX; Schema: public; Owner: globin_owner
--

CREATE INDEX idx_variant_gpos ON public.variant USING btree (chrom, g_start);


--
-- Name: variant trg_variant_audit; Type: TRIGGER; Schema: public; Owner: globin_owner
--

CREATE TRIGGER trg_variant_audit BEFORE INSERT OR DELETE OR UPDATE ON public.variant FOR EACH ROW EXECUTE FUNCTION public.fn_variant_audit();

ALTER TABLE public.variant DISABLE TRIGGER trg_variant_audit;


--
-- Name: report report_amends_fkey; Type: FK CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.report
    ADD CONSTRAINT report_amends_fkey FOREIGN KEY (amends) REFERENCES public.report(report_no);


--
-- Name: report_finding report_finding_report_no_fkey; Type: FK CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.report_finding
    ADD CONSTRAINT report_finding_report_no_fkey FOREIGN KEY (report_no) REFERENCES public.report(report_no);


--
-- Name: report_finding report_finding_variant_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.report_finding
    ADD CONSTRAINT report_finding_variant_id_fkey FOREIGN KEY (variant_id) REFERENCES public.variant(variant_id);


--
-- Name: variant variant_comment_code_fkey; Type: FK CONSTRAINT; Schema: public; Owner: globin_owner
--

ALTER TABLE ONLY public.variant
    ADD CONSTRAINT variant_comment_code_fkey FOREIGN KEY (comment_code) REFERENCES public.comment_code(code);


--
-- Name: TABLE analyte_threshold; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT SELECT,UPDATE ON TABLE public.analyte_threshold TO bpatel;
GRANT SELECT,UPDATE ON TABLE public.analyte_threshold TO mmurray;
GRANT SELECT ON TABLE public.analyte_threshold TO lims_app;


--
-- Name: TABLE audit_log; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT SELECT,INSERT ON TABLE public.audit_log TO bpatel;
GRANT SELECT,INSERT ON TABLE public.audit_log TO mmurray;
GRANT SELECT ON TABLE public.audit_log TO lims_app;


--
-- Name: SEQUENCE audit_log_audit_id_seq; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT USAGE ON SEQUENCE public.audit_log_audit_id_seq TO bpatel;
GRANT USAGE ON SEQUENCE public.audit_log_audit_id_seq TO mmurray;
GRANT USAGE ON SEQUENCE public.audit_log_audit_id_seq TO lims_app;


--
-- Name: TABLE comment_code; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE public.comment_code TO bpatel;
GRANT SELECT,INSERT,UPDATE ON TABLE public.comment_code TO mmurray;
GRANT SELECT ON TABLE public.comment_code TO lims_app;


--
-- Name: TABLE report; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT SELECT ON TABLE public.report TO bpatel;
GRANT SELECT ON TABLE public.report TO mmurray;
GRANT SELECT,INSERT ON TABLE public.report TO lims_app;


--
-- Name: TABLE report_finding; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT SELECT ON TABLE public.report_finding TO bpatel;
GRANT SELECT ON TABLE public.report_finding TO mmurray;
GRANT SELECT,INSERT ON TABLE public.report_finding TO lims_app;


--
-- Name: SEQUENCE report_finding_finding_id_seq; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT USAGE ON SEQUENCE public.report_finding_finding_id_seq TO bpatel;
GRANT USAGE ON SEQUENCE public.report_finding_finding_id_seq TO mmurray;
GRANT USAGE ON SEQUENCE public.report_finding_finding_id_seq TO lims_app;


--
-- Name: TABLE variant; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE public.variant TO bpatel;
GRANT SELECT,INSERT,UPDATE ON TABLE public.variant TO mmurray;
GRANT SELECT ON TABLE public.variant TO lims_app;


--
-- Name: TABLE variant_citation; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT SELECT,INSERT,UPDATE ON TABLE public.variant_citation TO bpatel;
GRANT SELECT,INSERT,UPDATE ON TABLE public.variant_citation TO mmurray;
GRANT SELECT ON TABLE public.variant_citation TO lims_app;


--
-- Name: SEQUENCE variant_citation_citation_id_seq; Type: ACL; Schema: public; Owner: globin_owner
--

GRANT USAGE ON SEQUENCE public.variant_citation_citation_id_seq TO bpatel;
GRANT USAGE ON SEQUENCE public.variant_citation_citation_id_seq TO mmurray;
GRANT USAGE ON SEQUENCE public.variant_citation_citation_id_seq TO lims_app;


--
-- PostgreSQL database dump complete
--

\unrestrict E7IlHHka84Qzja23y4IzrGwS3NsCjMNIh3s5RZ5zqBMS1M2VjnsRVjGHsng1hvJ

