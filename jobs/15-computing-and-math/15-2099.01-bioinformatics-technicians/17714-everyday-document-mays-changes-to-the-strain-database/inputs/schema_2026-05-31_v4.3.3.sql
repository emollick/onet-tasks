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
-- Name: fn_audit(); Type: FUNCTION; Schema: public; Owner: straindb_admin
--

CREATE FUNCTION public.fn_audit() RETURNS trigger
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  o jsonb; n jsonb; k text; pk text := TG_ARGV[0];
BEGIN
  IF TG_OP = 'INSERT' THEN
    INSERT INTO audit_log (db_user, app, txid, table_name, record_id, op, new_value)
    VALUES (session_user, current_setting('application_name'), txid_current(), TG_TABLE_NAME, to_jsonb(NEW)->>pk, 'I', jsonb_strip_nulls(to_jsonb(NEW))::text);
  ELSIF TG_OP = 'DELETE' THEN
    INSERT INTO audit_log (db_user, app, txid, table_name, record_id, op, old_value)
    VALUES (session_user, current_setting('application_name'), txid_current(), TG_TABLE_NAME, to_jsonb(OLD)->>pk, 'D', jsonb_strip_nulls(to_jsonb(OLD))::text);
  ELSE
    o := to_jsonb(OLD); n := to_jsonb(NEW);
    FOR k IN SELECT jsonb_object_keys(n) LOOP
      IF n->k IS DISTINCT FROM o->k THEN
        INSERT INTO audit_log (db_user, app, txid, table_name, record_id, op, column_name, old_value, new_value)
        VALUES (session_user, current_setting('application_name'), txid_current(), TG_TABLE_NAME, n->>pk, 'U', k, o->>k, n->>k);
      END IF;
    END LOOP;
  END IF;
  RETURN NULL;
END $$;


ALTER FUNCTION public.fn_audit() OWNER TO straindb_admin;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: amr_hit; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.amr_hit (
    hit_id integer NOT NULL,
    assembly_id integer NOT NULL,
    gene_symbol character varying(30) NOT NULL,
    subclass character varying(60),
    method character varying(12),
    pct_coverage numeric(5,2),
    pct_identity numeric(5,2),
    contig character varying(40) NOT NULL,
    start_pos integer NOT NULL,
    stop_pos integer NOT NULL,
    strand character(1),
    run_id integer NOT NULL,
    is_current boolean DEFAULT true NOT NULL
);


ALTER TABLE public.amr_hit OWNER TO straindb_admin;

--
-- Name: COLUMN amr_hit.is_current; Type: COMMENT; Schema: public; Owner: straindb_admin
--

COMMENT ON COLUMN public.amr_hit.is_current IS 'true for hits from the latest run only';


--
-- Name: amr_hit_hit_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.amr_hit_hit_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.amr_hit_hit_id_seq OWNER TO straindb_admin;

--
-- Name: amr_hit_hit_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.amr_hit_hit_id_seq OWNED BY public.amr_hit.hit_id;


--
-- Name: amr_run; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.amr_run (
    run_id integer NOT NULL,
    software_version character varying(12) NOT NULL,
    db_version character varying(14) NOT NULL,
    run_on date NOT NULL,
    run_by character varying(20) NOT NULL,
    assemblies_run integer NOT NULL
);


ALTER TABLE public.amr_run OWNER TO straindb_admin;

--
-- Name: assembly; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.assembly (
    assembly_id integer NOT NULL,
    strain_id character varying(8) NOT NULL,
    assembly_version smallint DEFAULT 1 NOT NULL,
    is_current boolean DEFAULT true NOT NULL,
    platform character varying(30),
    assembler character varying(30),
    total_length_bp integer,
    contig_count integer,
    n50_bp integer,
    gc_pct numeric(4,2),
    coverage_x integer,
    file_path character varying(200) NOT NULL,
    sha256 character(64),
    created_on date
);


ALTER TABLE public.assembly OWNER TO straindb_admin;

--
-- Name: assembly_assembly_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.assembly_assembly_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.assembly_assembly_id_seq OWNER TO straindb_admin;

--
-- Name: assembly_assembly_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.assembly_assembly_id_seq OWNED BY public.assembly.assembly_id;


--
-- Name: audit_log; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.audit_log (
    audit_id bigint NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    db_user character varying(30) NOT NULL,
    app character varying(60),
    txid bigint NOT NULL,
    table_name character varying(30) NOT NULL,
    record_id character varying(20) NOT NULL,
    op character(1) NOT NULL,
    column_name character varying(40),
    old_value text,
    new_value text
);


ALTER TABLE public.audit_log OWNER TO straindb_admin;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.audit_log_audit_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.audit_log_audit_id_seq OWNER TO straindb_admin;

--
-- Name: audit_log_audit_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.audit_log_audit_id_seq OWNED BY public.audit_log.audit_id;


--
-- Name: isolation_source; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.isolation_source (
    source_id integer NOT NULL,
    source_type character varying(40) NOT NULL,
    site character varying(80),
    county character varying(40),
    state character(2),
    collected_on date,
    collected_by character varying(40),
    notes text
);


ALTER TABLE public.isolation_source OWNER TO straindb_admin;

--
-- Name: isolation_source_source_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.isolation_source_source_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.isolation_source_source_id_seq OWNER TO straindb_admin;

--
-- Name: isolation_source_source_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.isolation_source_source_id_seq OWNED BY public.isolation_source.source_id;


--
-- Name: mic_result; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.mic_result (
    mic_id integer NOT NULL,
    strain_id character varying(8) NOT NULL,
    antimicrobial character varying(30) NOT NULL,
    mic_sign character varying(2) DEFAULT '='::character varying NOT NULL,
    mic_ug_ml numeric(8,3) NOT NULL,
    method character varying(20),
    tested_on date NOT NULL,
    tested_by character varying(20),
    CONSTRAINT ck_mic_sign CHECK (((mic_sign)::text = ANY ((ARRAY['='::character varying, '<='::character varying, '>'::character varying])::text[])))
);


ALTER TABLE public.mic_result OWNER TO straindb_admin;

--
-- Name: mic_result_mic_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.mic_result_mic_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.mic_result_mic_id_seq OWNER TO straindb_admin;

--
-- Name: mic_result_mic_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.mic_result_mic_id_seq OWNED BY public.mic_result.mic_id;


--
-- Name: organism; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.organism (
    organism_id integer NOT NULL,
    ncbi_taxid integer NOT NULL,
    genus character varying(40) NOT NULL,
    species character varying(40) NOT NULL,
    subspecies character varying(40),
    gram_stain character(1),
    legacy_name character varying(80),
    name_updated_on date,
    CONSTRAINT ck_organism_gram CHECK ((gram_stain = ANY (ARRAY['+'::bpchar, '-'::bpchar])))
);


ALTER TABLE public.organism OWNER TO straindb_admin;

--
-- Name: COLUMN organism.legacy_name; Type: COMMENT; Schema: public; Owner: straindb_admin
--

COMMENT ON COLUMN public.organism.legacy_name IS 'Genus and species before the last name change; blank if never renamed';


--
-- Name: COLUMN organism.name_updated_on; Type: COMMENT; Schema: public; Owner: straindb_admin
--

COMMENT ON COLUMN public.organism.name_updated_on IS 'Date genus/species was last changed in StrainDB';


--
-- Name: organism_organism_id_seq; Type: SEQUENCE; Schema: public; Owner: straindb_admin
--

CREATE SEQUENCE public.organism_organism_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.organism_organism_id_seq OWNER TO straindb_admin;

--
-- Name: organism_organism_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: straindb_admin
--

ALTER SEQUENCE public.organism_organism_id_seq OWNED BY public.organism.organism_id;


--
-- Name: schema_version; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.schema_version (
    version character varying(10) NOT NULL,
    applied_at timestamp with time zone DEFAULT now() NOT NULL,
    script character varying(80) NOT NULL
);


ALTER TABLE public.schema_version OWNER TO straindb_admin;

--
-- Name: strain; Type: TABLE; Schema: public; Owner: straindb_admin
--

CREATE TABLE public.strain (
    strain_id character varying(8) NOT NULL,
    organism_id integer NOT NULL,
    source_id integer,
    isolated_on date,
    status character varying(12) DEFAULT 'active'::character varying NOT NULL,
    merged_into character varying(8),
    deposit_no character varying(20),
    program character varying(20),
    notes text,
    freezer character varying(3),
    rack character varying(3),
    box character varying(4),
    box_pos character varying(2),
    storage_note character varying(80),
    CONSTRAINT ck_strain_id CHECK (((strain_id)::text ~ '^TB-[0-9]{4}$'::text)),
    CONSTRAINT ck_strain_status CHECK (((status)::text = ANY ((ARRAY['active'::character varying, 'hold'::character varying, 'discontinued'::character varying, 'merged'::character varying])::text[])))
);


ALTER TABLE public.strain OWNER TO straindb_admin;

--
-- Name: v_amr_current; Type: VIEW; Schema: public; Owner: straindb_admin
--

CREATE VIEW public.v_amr_current AS
 SELECT a.strain_id,
    h.gene_symbol,
    h.subclass,
    h.method,
    h.pct_coverage,
    h.pct_identity,
    r.db_version
   FROM ((public.amr_hit h
     JOIN public.assembly a USING (assembly_id))
     JOIN public.amr_run r USING (run_id))
  WHERE (h.is_current AND a.is_current);


ALTER VIEW public.v_amr_current OWNER TO straindb_admin;

--
-- Name: v_label_strains; Type: VIEW; Schema: public; Owner: straindb_admin
--

CREATE VIEW public.v_label_strains AS
 SELECT s.strain_id,
    ((((o.genus)::text || ' '::text) || (o.species)::text) || COALESCE((' subsp. '::text || (o.subspecies)::text), ''::text)) AS organism_name,
    s.deposit_no,
    s.program,
    o.legacy_name
   FROM (public.strain s
     JOIN public.organism o USING (organism_id))
  WHERE (((s.status)::text = 'active'::text) AND (s.deposit_no IS NOT NULL));


ALTER VIEW public.v_label_strains OWNER TO straindb_admin;

--
-- Name: v_strain_summary; Type: VIEW; Schema: public; Owner: straindb_admin
--

CREATE VIEW public.v_strain_summary AS
 SELECT s.strain_id,
    (((o.genus)::text || ' '::text) || (o.species)::text) AS organism_name,
    s.status,
    s.program,
    s.freezer,
    s.rack,
    s.box,
    s.box_pos,
    a.assembly_version,
    a.n50_bp,
    ( SELECT count(*) AS count
           FROM public.amr_hit h
          WHERE ((h.assembly_id = a.assembly_id) AND h.is_current)) AS amr_hits,
    ( SELECT count(DISTINCT m.antimicrobial) AS count
           FROM public.mic_result m
          WHERE ((m.strain_id)::text = (s.strain_id)::text)) AS mic_drugs
   FROM ((public.strain s
     JOIN public.organism o USING (organism_id))
     LEFT JOIN public.assembly a ON ((((a.strain_id)::text = (s.strain_id)::text) AND a.is_current)));


ALTER VIEW public.v_strain_summary OWNER TO straindb_admin;

--
-- Name: amr_hit hit_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit ALTER COLUMN hit_id SET DEFAULT nextval('public.amr_hit_hit_id_seq'::regclass);


--
-- Name: assembly assembly_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly ALTER COLUMN assembly_id SET DEFAULT nextval('public.assembly_assembly_id_seq'::regclass);


--
-- Name: audit_log audit_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.audit_log ALTER COLUMN audit_id SET DEFAULT nextval('public.audit_log_audit_id_seq'::regclass);


--
-- Name: isolation_source source_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.isolation_source ALTER COLUMN source_id SET DEFAULT nextval('public.isolation_source_source_id_seq'::regclass);


--
-- Name: mic_result mic_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result ALTER COLUMN mic_id SET DEFAULT nextval('public.mic_result_mic_id_seq'::regclass);


--
-- Name: organism organism_id; Type: DEFAULT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.organism ALTER COLUMN organism_id SET DEFAULT nextval('public.organism_organism_id_seq'::regclass);


--
-- Name: amr_hit amr_hit_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT amr_hit_pkey PRIMARY KEY (hit_id);


--
-- Name: amr_run amr_run_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_run
    ADD CONSTRAINT amr_run_pkey PRIMARY KEY (run_id);


--
-- Name: assembly assembly_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly
    ADD CONSTRAINT assembly_pkey PRIMARY KEY (assembly_id);


--
-- Name: audit_log audit_log_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.audit_log
    ADD CONSTRAINT audit_log_pkey PRIMARY KEY (audit_id);


--
-- Name: isolation_source isolation_source_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.isolation_source
    ADD CONSTRAINT isolation_source_pkey PRIMARY KEY (source_id);


--
-- Name: mic_result mic_result_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result
    ADD CONSTRAINT mic_result_pkey PRIMARY KEY (mic_id);


--
-- Name: organism organism_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.organism
    ADD CONSTRAINT organism_pkey PRIMARY KEY (organism_id);


--
-- Name: schema_version schema_version_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.schema_version
    ADD CONSTRAINT schema_version_pkey PRIMARY KEY (version);


--
-- Name: strain strain_pkey; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_pkey PRIMARY KEY (strain_id);


--
-- Name: amr_hit uq_amr_hit; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT uq_amr_hit UNIQUE (run_id, assembly_id, contig, start_pos, gene_symbol);


--
-- Name: assembly uq_assembly_version; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly
    ADD CONSTRAINT uq_assembly_version UNIQUE (strain_id, assembly_version);


--
-- Name: mic_result uq_mic_result; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result
    ADD CONSTRAINT uq_mic_result UNIQUE (strain_id, antimicrobial, tested_on);


--
-- Name: organism uq_organism_taxid; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.organism
    ADD CONSTRAINT uq_organism_taxid UNIQUE (ncbi_taxid);


--
-- Name: strain uq_strain_deposit; Type: CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT uq_strain_deposit UNIQUE (deposit_no);


--
-- Name: idx_audit_changed_at; Type: INDEX; Schema: public; Owner: straindb_admin
--

CREATE INDEX idx_audit_changed_at ON public.audit_log USING btree (changed_at);


--
-- Name: idx_audit_table_record; Type: INDEX; Schema: public; Owner: straindb_admin
--

CREATE INDEX idx_audit_table_record ON public.audit_log USING btree (table_name, record_id);


--
-- Name: idx_mic_strain; Type: INDEX; Schema: public; Owner: straindb_admin
--

CREATE INDEX idx_mic_strain ON public.mic_result USING btree (strain_id);


--
-- Name: amr_hit trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.amr_hit FOR EACH ROW EXECUTE FUNCTION public.fn_audit('hit_id');


--
-- Name: amr_run trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.amr_run FOR EACH ROW EXECUTE FUNCTION public.fn_audit('run_id');


--
-- Name: assembly trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.assembly FOR EACH ROW EXECUTE FUNCTION public.fn_audit('assembly_id');


--
-- Name: isolation_source trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.isolation_source FOR EACH ROW EXECUTE FUNCTION public.fn_audit('source_id');


--
-- Name: mic_result trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.mic_result FOR EACH ROW EXECUTE FUNCTION public.fn_audit('mic_id');


--
-- Name: organism trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.organism FOR EACH ROW EXECUTE FUNCTION public.fn_audit('organism_id');


--
-- Name: strain trg_audit; Type: TRIGGER; Schema: public; Owner: straindb_admin
--

CREATE TRIGGER trg_audit AFTER INSERT OR DELETE OR UPDATE ON public.strain FOR EACH ROW EXECUTE FUNCTION public.fn_audit('strain_id');


--
-- Name: amr_hit amr_hit_assembly_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT amr_hit_assembly_id_fkey FOREIGN KEY (assembly_id) REFERENCES public.assembly(assembly_id);


--
-- Name: amr_hit amr_hit_run_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.amr_hit
    ADD CONSTRAINT amr_hit_run_id_fkey FOREIGN KEY (run_id) REFERENCES public.amr_run(run_id);


--
-- Name: assembly assembly_strain_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.assembly
    ADD CONSTRAINT assembly_strain_id_fkey FOREIGN KEY (strain_id) REFERENCES public.strain(strain_id);


--
-- Name: mic_result mic_result_strain_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.mic_result
    ADD CONSTRAINT mic_result_strain_id_fkey FOREIGN KEY (strain_id) REFERENCES public.strain(strain_id);


--
-- Name: strain strain_merged_into_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_merged_into_fkey FOREIGN KEY (merged_into) REFERENCES public.strain(strain_id);


--
-- Name: strain strain_organism_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_organism_id_fkey FOREIGN KEY (organism_id) REFERENCES public.organism(organism_id);


--
-- Name: strain strain_source_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: straindb_admin
--

ALTER TABLE ONLY public.strain
    ADD CONSTRAINT strain_source_id_fkey FOREIGN KEY (source_id) REFERENCES public.isolation_source(source_id);


--
-- Name: TABLE amr_hit; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.amr_hit TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.amr_hit TO straindb_edit;


--
-- Name: SEQUENCE amr_hit_hit_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.amr_hit_hit_id_seq TO straindb_edit;


--
-- Name: TABLE amr_run; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.amr_run TO lab_ro;
GRANT SELECT ON TABLE public.amr_run TO reg_ro;


--
-- Name: TABLE assembly; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.assembly TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.assembly TO straindb_edit;


--
-- Name: SEQUENCE assembly_assembly_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.assembly_assembly_id_seq TO straindb_edit;


--
-- Name: TABLE audit_log; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.audit_log TO lab_ro;


--
-- Name: SEQUENCE audit_log_audit_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.audit_log_audit_id_seq TO straindb_edit;


--
-- Name: TABLE isolation_source; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.isolation_source TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.isolation_source TO straindb_edit;


--
-- Name: SEQUENCE isolation_source_source_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.isolation_source_source_id_seq TO straindb_edit;


--
-- Name: TABLE mic_result; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.mic_result TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.mic_result TO straindb_edit;
GRANT SELECT ON TABLE public.mic_result TO reg_ro;


--
-- Name: SEQUENCE mic_result_mic_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.mic_result_mic_id_seq TO straindb_edit;


--
-- Name: TABLE organism; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.organism TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.organism TO straindb_edit;


--
-- Name: SEQUENCE organism_organism_id_seq; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT USAGE ON SEQUENCE public.organism_organism_id_seq TO straindb_edit;


--
-- Name: TABLE schema_version; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.schema_version TO lab_ro;


--
-- Name: TABLE strain; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.strain TO lab_ro;
GRANT SELECT,INSERT,UPDATE ON TABLE public.strain TO straindb_edit;


--
-- Name: TABLE v_amr_current; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.v_amr_current TO lab_ro;
GRANT SELECT ON TABLE public.v_amr_current TO reg_ro;


--
-- Name: TABLE v_label_strains; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.v_label_strains TO lab_ro;
GRANT SELECT ON TABLE public.v_label_strains TO reg_ro;


--
-- Name: TABLE v_strain_summary; Type: ACL; Schema: public; Owner: straindb_admin
--

GRANT SELECT ON TABLE public.v_strain_summary TO lab_ro;


--
-- PostgreSQL database dump complete
--

