--
-- PostgreSQL database dump
--

\restrict J4eRePFpu18GBZGxV4UhIO9KucaXZgwzHsmRxVJQa3UdNU4sklmaW0MnpVSfNpX

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

-- Started on 2026-12-20 22:45:30

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 224 (class 1259 OID 98337)
-- Name: analyses; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.analyses (
    id integer NOT NULL,
    donnees_id integer NOT NULL,
    classe_predite integer NOT NULL,
    probabilite_classe_0 numeric(7,6) NOT NULL,
    probabilite_classe_1 numeric(7,6) NOT NULL,
    date_analyse timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.analyses OWNER TO postgres;

--
-- TOC entry 223 (class 1259 OID 98336)
-- Name: analyses_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.analyses_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.analyses_id_seq OWNER TO postgres;

--
-- TOC entry 5034 (class 0 OID 0)
-- Dependencies: 223
-- Name: analyses_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.analyses_id_seq OWNED BY public.analyses.id;


--
-- TOC entry 220 (class 1259 OID 98306)
-- Name: documents; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.documents (
    id integer NOT NULL,
    nom_fichier character varying(255) NOT NULL,
    chemin_fichier text NOT NULL,
    type_fichier character varying(50) NOT NULL,
    date_importation timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    statut_extraction character varying(30) DEFAULT 'EN_ATTENTE'::character varying
);


ALTER TABLE public.documents OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 98305)
-- Name: documents_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.documents_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.documents_id_seq OWNER TO postgres;

--
-- TOC entry 5035 (class 0 OID 0)
-- Dependencies: 219
-- Name: documents_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.documents_id_seq OWNED BY public.documents.id;


--
-- TOC entry 222 (class 1259 OID 98321)
-- Name: donnees_extraites; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.donnees_extraites (
    id integer NOT NULL,
    document_id integer,
    gender character varying(30),
    age numeric(5,2),
    hypertension integer,
    heart_disease integer,
    smoking_history character varying(50),
    bmi numeric(5,2),
    hba1c_level numeric(5,2),
    blood_glucose_level numeric(7,2),
    validee boolean DEFAULT false,
    date_creation timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.donnees_extraites OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 98320)
-- Name: donnees_extraites_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.donnees_extraites_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.donnees_extraites_id_seq OWNER TO postgres;

--
-- TOC entry 5036 (class 0 OID 0)
-- Dependencies: 221
-- Name: donnees_extraites_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.donnees_extraites_id_seq OWNED BY public.donnees_extraites.id;


--
-- TOC entry 4872 (class 2604 OID 98340)
-- Name: analyses id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.analyses ALTER COLUMN id SET DEFAULT nextval('public.analyses_id_seq'::regclass);


--
-- TOC entry 4866 (class 2604 OID 98309)
-- Name: documents id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.documents ALTER COLUMN id SET DEFAULT nextval('public.documents_id_seq'::regclass);


--
-- TOC entry 4869 (class 2604 OID 98324)
-- Name: donnees_extraites id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.donnees_extraites ALTER COLUMN id SET DEFAULT nextval('public.donnees_extraites_id_seq'::regclass);


--
-- TOC entry 4879 (class 2606 OID 98348)
-- Name: analyses analyses_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.analyses
    ADD CONSTRAINT analyses_pkey PRIMARY KEY (id);


--
-- TOC entry 4875 (class 2606 OID 98319)
-- Name: documents documents_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.documents
    ADD CONSTRAINT documents_pkey PRIMARY KEY (id);


--
-- TOC entry 4877 (class 2606 OID 98330)
-- Name: donnees_extraites donnees_extraites_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.donnees_extraites
    ADD CONSTRAINT donnees_extraites_pkey PRIMARY KEY (id);


--
-- TOC entry 4881 (class 2606 OID 98349)
-- Name: analyses analyses_donnees_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.analyses
    ADD CONSTRAINT analyses_donnees_id_fkey FOREIGN KEY (donnees_id) REFERENCES public.donnees_extraites(id) ON DELETE RESTRICT;


--
-- TOC entry 4880 (class 2606 OID 98331)
-- Name: donnees_extraites donnees_extraites_document_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.donnees_extraites
    ADD CONSTRAINT donnees_extraites_document_id_fkey FOREIGN KEY (document_id) REFERENCES public.documents(id) ON DELETE CASCADE;


-- Completed on 2026-12-20 22:45:30

--
-- PostgreSQL database dump complete
--

\unrestrict J4eRePFpu18GBZGxV4UhIO9KucaXZgwzHsmRxVJQa3UdNU4sklmaW0MnpVSfNpX

