-- Lake sturgeon genotype database
-- Corktown Conservation Genetics, LAB-412
--
-- Builds the whole database empty: tables, indexes, triggers and views.
--     sqlite3 new.sqlite < schema.sql
-- Needs SQLite 3.25 or later (window functions) and nothing else.
--
-- SQLite only enforces foreign keys on connections that ask for it.
-- Every program or shell that writes to this database must first run
--     PRAGMA foreign_keys = ON;
--
-- Column meanings, units and loading steps are in data_dictionary.pdf.

PRAGMA foreign_keys = ON;

BEGIN;

-- Dates are checked with "date(x) IS x": it accepts YYYY-MM-DD for a real day and
-- turns away everything else, including 5/6/24, for which date() returns NULL.

PRAGMA user_version = 1;

-- ---------------------------------------------------------------------
-- Reference tables
-- ---------------------------------------------------------------------

CREATE TABLE staff (
    initials    TEXT NOT NULL PRIMARY KEY,
    full_name   TEXT NOT NULL,
    role        TEXT
);

CREATE TABLE project (
    project_id  TEXT NOT NULL PRIMARY KEY CHECK (project_id GLOB 'P-[0-9][0-9][0-9][0-9]'),
    title       TEXT NOT NULL,
    client      TEXT NOT NULL,
    start_date  TEXT NOT NULL CHECK (date(start_date) IS start_date),
    end_date    TEXT CHECK (date(end_date) IS end_date),
    CHECK (end_date >= start_date)
);

CREATE TABLE site (
    site_code   TEXT NOT NULL PRIMARY KEY CHECK (site_code GLOB '[A-Z][A-Z][A-Z]'),
    site_name   TEXT NOT NULL UNIQUE,
    water       TEXT NOT NULL,
    latitude    REAL CHECK (latitude BETWEEN -90 AND 90),
    longitude   REAL CHECK (longitude BETWEEN -180 AND 180)
);

-- Every spelling that may turn up in a sample log, including the code and
-- the full name, so a loader needs only one lookup.
CREATE TABLE site_alias (
    alias       TEXT NOT NULL PRIMARY KEY COLLATE NOCASE,
    site_code   TEXT NOT NULL REFERENCES site (site_code)
);

CREATE TABLE multiplex (
    multiplex   TEXT NOT NULL PRIMARY KEY,
    panel_name  TEXT NOT NULL UNIQUE
);

CREATE TABLE locus (
    locus       TEXT NOT NULL PRIMARY KEY,
    locus_label TEXT NOT NULL UNIQUE,
    panel_order INTEGER NOT NULL UNIQUE CHECK (panel_order > 0),
    multiplex   TEXT NOT NULL REFERENCES multiplex (multiplex),
    dye         TEXT NOT NULL CHECK (dye IN ('B', 'G', 'Y', 'R')),
    repeat_bp   INTEGER NOT NULL CHECK (repeat_bp > 0)
);

CREATE TABLE bin_set (
    bin_set      TEXT NOT NULL PRIMARY KEY,
    is_reporting INTEGER NOT NULL DEFAULT 0 CHECK (is_reporting IN (0, 1)),
    comments     TEXT
);
-- At most one bin set is the one results are reported in.
CREATE UNIQUE INDEX bin_set_one_reporting ON bin_set (is_reporting) WHERE is_reporting = 1;

-- The correction for each locus in each bin set. v2 is the fixed yardstick:
-- add_to_get_v2 is always "what to add to a call made in this bin set to get
-- the v2 size", whatever bin set results are being reported in.
CREATE TABLE locus_bin (
    bin_set       TEXT NOT NULL REFERENCES bin_set (bin_set),
    locus         TEXT NOT NULL REFERENCES locus (locus),
    add_to_get_v2 INTEGER NOT NULL CHECK (typeof(add_to_get_v2) = 'integer'),
    min_size_bp   INTEGER,
    max_size_bp   INTEGER,
    comments      TEXT,
    PRIMARY KEY (bin_set, locus),
    CHECK (max_size_bp >= min_size_bp),
    CHECK (bin_set <> 'v2' OR add_to_get_v2 = 0)
);

-- ---------------------------------------------------------------------
-- Fish, captures and tubes
-- ---------------------------------------------------------------------

CREATE TABLE fish (
    fish_id     TEXT NOT NULL PRIMARY KEY CHECK (fish_id GLOB 'LS-[0-9][0-9][0-9][0-9]')
);

-- Every tag number a fish has carried, old or current. Untagged fish have no row.
CREATE TABLE pit_tag (
    pit_tag     TEXT NOT NULL PRIMARY KEY
                CHECK (   (length(pit_tag) = 15 AND pit_tag NOT GLOB '*[^0-9]*')
                       OR (length(pit_tag) = 10 AND pit_tag NOT GLOB '*[^0-9A-F]*')),
    fish_id     TEXT NOT NULL REFERENCES fish (fish_id),
    UNIQUE (pit_tag, fish_id)          -- target for the two-column keys in capture
);
CREATE INDEX pit_tag_fish ON pit_tag (fish_id);

CREATE TABLE capture (
    capture_id      INTEGER PRIMARY KEY,
    fish_id         TEXT NOT NULL REFERENCES fish (fish_id),
    capture_date    TEXT NOT NULL CHECK (date(capture_date) IS capture_date),
    site_code       TEXT NOT NULL REFERENCES site (site_code),
    pit_tag         TEXT,
    old_pit_tag     TEXT,
    total_length_mm INTEGER CHECK (typeof(total_length_mm) IN ('integer', 'null') AND total_length_mm > 0),
    weight_kg       REAL    CHECK (typeof(weight_kg) IN ('real', 'null') AND weight_kg > 0),
    sex             TEXT NOT NULL DEFAULT 'U' CHECK (sex IN ('F', 'M', 'U')),
    UNIQUE (fish_id, capture_date),    -- same fish, same date = one capture
    -- A capture can only name tags that belong to its own fish.
    FOREIGN KEY (pit_tag, fish_id)     REFERENCES pit_tag (pit_tag, fish_id) ON UPDATE CASCADE,
    FOREIGN KEY (old_pit_tag, fish_id) REFERENCES pit_tag (pit_tag, fish_id) ON UPDATE CASCADE,
    CHECK (old_pit_tag IS NULL OR (pit_tag IS NOT NULL AND pit_tag <> old_pit_tag)),
    -- Catches a length in cm or a weight in g. In kg per cubic metre of length,
    -- the fish loaded so far run from 3.9 to 7.3.
    CHECK (weight_kg * 1e9 / (total_length_mm * total_length_mm * total_length_mm) BETWEEN 1 AND 30)
);
CREATE INDEX capture_pit_tag ON capture (pit_tag);
CREATE INDEX capture_old_pit_tag ON capture (old_pit_tag);

-- One row per tube of tissue.
CREATE TABLE sample (
    lab_id            TEXT NOT NULL PRIMARY KEY CHECK (lab_id GLOB 'CCG-[0-9][0-9]-[0-9][0-9][0-9][0-9]'),
    capture_id        INTEGER NOT NULL REFERENCES capture (capture_id),
    field_id          TEXT NOT NULL UNIQUE,
    project_id        TEXT NOT NULL REFERENCES project (project_id),
    tissue            TEXT NOT NULL CHECK (tissue IN ('fin clip', 'barbel')),
    preservative      TEXT,
    date_received     TEXT NOT NULL CHECK (date(date_received) IS date_received),
    received_by       TEXT NOT NULL REFERENCES staff (initials),
    freezer_box       TEXT NOT NULL,
    box_position      TEXT NOT NULL,
    pit_as_logged     TEXT,
    old_pit_as_logged TEXT,
    comments          TEXT,
    UNIQUE (freezer_box, box_position)
);
CREATE INDEX sample_capture ON sample (capture_id);
CREATE INDEX sample_project ON sample (project_id);

-- ---------------------------------------------------------------------
-- DNA plates, runs and calls
-- ---------------------------------------------------------------------

CREATE TABLE control (
    control_id   TEXT NOT NULL PRIMARY KEY,
    control_type TEXT NOT NULL CHECK (control_type IN ('positive', 'negative')),
    description  TEXT
);

CREATE TABLE dna_plate (
    dna_plate       TEXT NOT NULL PRIMARY KEY CHECK (dna_plate GLOB 'E[0-9][0-9]-[0-9][0-9]'),
    extraction_date TEXT NOT NULL CHECK (date(extraction_date) IS extraction_date),
    extracted_by    TEXT NOT NULL REFERENCES staff (initials)
);

-- One row per filled well: one extraction of a tube, or one control.
-- A re-extraction is simply another row for the same lab_id.
CREATE TABLE dna_well (
    dna_plate     TEXT NOT NULL REFERENCES dna_plate (dna_plate),
    well          TEXT NOT NULL CHECK (well GLOB '[A-H][0-1][0-9]' AND substr(well, 2) BETWEEN '01' AND '12'),
    lab_id        TEXT REFERENCES sample (lab_id),
    control_id    TEXT REFERENCES control (control_id),
    kit           TEXT,
    dna_ng_per_ul REAL CHECK (typeof(dna_ng_per_ul) IN ('real', 'null') AND dna_ng_per_ul >= 0),
    a260_a280     REAL CHECK (typeof(a260_a280) IN ('real', 'null') AND a260_a280 > 0),
    elution_ul    REAL CHECK (typeof(elution_ul) IN ('real', 'null') AND elution_ul > 0),
    comments      TEXT,
    PRIMARY KEY (dna_plate, well),
    CHECK ((lab_id IS NULL) <> (control_id IS NULL))    -- a tube or a control, never both
);
CREATE INDEX dna_well_lab_id ON dna_well (lab_id);

CREATE TABLE genotyping_run (
    run_id      TEXT NOT NULL PRIMARY KEY CHECK (run_id GLOB 'R[0-9][0-9]-[0-9][0-9]'),
    run_date    TEXT NOT NULL CHECK (date(run_date) IS run_date),
    dna_plate   TEXT NOT NULL REFERENCES dna_plate (dna_plate),
    multiplex   TEXT NOT NULL REFERENCES multiplex (multiplex),
    instrument  TEXT,
    polymer     TEXT,
    bin_set     TEXT NOT NULL REFERENCES bin_set (bin_set),
    operator    TEXT NOT NULL REFERENCES staff (initials),
    purpose     TEXT,
    UNIQUE (run_id, dna_plate)         -- target for the two-column key in run_sample
);
CREATE INDEX genotyping_run_plate ON genotyping_run (dna_plate);

-- One row per .fsa file: one DNA well on one run. dna_plate is repeated here so
-- the keys can prove that the well is on the plate listed for the run.
CREATE TABLE run_sample (
    run_id      TEXT NOT NULL,
    well        TEXT NOT NULL,
    dna_plate   TEXT NOT NULL,
    sample_name TEXT NOT NULL,
    sample_file TEXT NOT NULL UNIQUE,
    PRIMARY KEY (run_id, well),
    FOREIGN KEY (run_id, dna_plate) REFERENCES genotyping_run (run_id, dna_plate),
    FOREIGN KEY (dna_plate, well)   REFERENCES dna_well (dna_plate, well),
    CHECK (sample_file = run_id || '_' || well || '_' || sample_name || '.fsa')
);
CREATE INDEX run_sample_well ON run_sample (dna_plate, well);

-- One row per file and locus, exactly as GeneMapper exported it. Nothing here
-- is corrected; v_call works out the corrected sizes.
CREATE TABLE allele_call (
    run_id      TEXT NOT NULL,
    well        TEXT NOT NULL,
    locus       TEXT NOT NULL REFERENCES locus (locus),
    allele_1    TEXT CHECK (allele_1 = 'OB' OR (allele_1 NOT GLOB '*[^0-9]*' AND length(allele_1) BETWEEN 2 AND 3)),
    allele_2    TEXT CHECK (allele_2 = 'OB' OR (allele_2 NOT GLOB '*[^0-9]*' AND length(allele_2) BETWEEN 2 AND 3)),
    size_1      REAL CHECK (typeof(size_1) IN ('real', 'null') AND size_1 > 0),
    size_2      REAL CHECK (typeof(size_2) IN ('real', 'null') AND size_2 > 0),
    height_1    INTEGER CHECK (typeof(height_1) IN ('integer', 'null') AND height_1 >= 0),
    height_2    INTEGER CHECK (typeof(height_2) IN ('integer', 'null') AND height_2 >= 0),
    PRIMARY KEY (run_id, well, locus),
    FOREIGN KEY (run_id, well) REFERENCES run_sample (run_id, well),
    -- An allele comes with its size and height or not at all.
    CHECK ((allele_1 IS NULL) = (size_1 IS NULL) AND (allele_1 IS NULL) = (height_1 IS NULL)),
    CHECK ((allele_2 IS NULL) = (size_2 IS NULL) AND (allele_2 IS NULL) = (height_2 IS NULL)),
    CHECK (allele_1 IS NOT NULL OR allele_2 IS NULL)
);
CREATE INDEX allele_call_locus ON allele_call (locus);

-- ---------------------------------------------------------------------
-- Triggers: checks that need to look at another table
-- ---------------------------------------------------------------------

-- A tube cannot arrive before the fish was caught.
CREATE TRIGGER sample_dates_insert BEFORE INSERT ON sample
WHEN NEW.date_received < (SELECT capture_date FROM capture WHERE capture_id = NEW.capture_id)
BEGIN SELECT RAISE(ABORT, 'sample: date_received is before the capture date'); END;

CREATE TRIGGER sample_dates_update BEFORE UPDATE OF date_received, capture_id ON sample
WHEN NEW.date_received < (SELECT capture_date FROM capture WHERE capture_id = NEW.capture_id)
BEGIN SELECT RAISE(ABORT, 'sample: date_received is before the capture date'); END;

-- A tube cannot be extracted before it arrived.
CREATE TRIGGER dna_well_dates_insert BEFORE INSERT ON dna_well
WHEN (SELECT extraction_date FROM dna_plate WHERE dna_plate = NEW.dna_plate)
   < (SELECT date_received FROM sample WHERE lab_id = NEW.lab_id)
BEGIN SELECT RAISE(ABORT, 'dna_well: plate was extracted before the tube was received'); END;

CREATE TRIGGER dna_well_dates_update BEFORE UPDATE OF dna_plate, lab_id ON dna_well
WHEN (SELECT extraction_date FROM dna_plate WHERE dna_plate = NEW.dna_plate)
   < (SELECT date_received FROM sample WHERE lab_id = NEW.lab_id)
BEGIN SELECT RAISE(ABORT, 'dna_well: plate was extracted before the tube was received'); END;

-- A plate cannot be run before it was extracted.
CREATE TRIGGER genotyping_run_dates_insert BEFORE INSERT ON genotyping_run
WHEN NEW.run_date < (SELECT extraction_date FROM dna_plate WHERE dna_plate = NEW.dna_plate)
BEGIN SELECT RAISE(ABORT, 'genotyping_run: run_date is before the plate was extracted'); END;

CREATE TRIGGER genotyping_run_dates_update BEFORE UPDATE OF run_date, dna_plate ON genotyping_run
WHEN NEW.run_date < (SELECT extraction_date FROM dna_plate WHERE dna_plate = NEW.dna_plate)
BEGIN SELECT RAISE(ABORT, 'genotyping_run: run_date is before the plate was extracted'); END;

-- A run cannot use a bin set whose corrections have not been entered.
CREATE TRIGGER genotyping_run_bins_insert BEFORE INSERT ON genotyping_run
WHEN EXISTS (SELECT 1 FROM locus l WHERE l.multiplex = NEW.multiplex
             AND NOT EXISTS (SELECT 1 FROM locus_bin b WHERE b.locus = l.locus AND b.bin_set = NEW.bin_set))
BEGIN SELECT RAISE(ABORT, 'genotyping_run: locus_bin has no correction for this bin set at one or more loci'); END;

CREATE TRIGGER genotyping_run_bins_update BEFORE UPDATE OF bin_set, multiplex ON genotyping_run
WHEN EXISTS (SELECT 1 FROM locus l WHERE l.multiplex = NEW.multiplex
             AND NOT EXISTS (SELECT 1 FROM locus_bin b WHERE b.locus = l.locus AND b.bin_set = NEW.bin_set))
BEGIN SELECT RAISE(ABORT, 'genotyping_run: locus_bin has no correction for this bin set at one or more loci'); END;

CREATE TRIGGER locus_bin_delete BEFORE DELETE ON locus_bin
WHEN EXISTS (SELECT 1 FROM genotyping_run WHERE bin_set = OLD.bin_set)
  OR EXISTS (SELECT 1 FROM bin_set WHERE bin_set = OLD.bin_set AND is_reporting = 1)
BEGIN SELECT RAISE(ABORT, 'locus_bin: this bin set is in use'); END;

-- Results can only be reported in a bin set that has a correction for every locus.
CREATE TRIGGER bin_set_reporting_insert BEFORE INSERT ON bin_set
WHEN NEW.is_reporting = 1
BEGIN SELECT RAISE(ABORT, 'bin_set: add the set with is_reporting = 0, fill locus_bin, then switch it on'); END;

CREATE TRIGGER bin_set_reporting_update BEFORE UPDATE OF is_reporting ON bin_set
WHEN NEW.is_reporting = 1
 AND EXISTS (SELECT 1 FROM locus l
             WHERE NOT EXISTS (SELECT 1 FROM locus_bin b WHERE b.locus = l.locus AND b.bin_set = NEW.bin_set))
BEGIN SELECT RAISE(ABORT, 'bin_set: locus_bin has no correction for this bin set at one or more loci'); END;

-- The name GeneMapper used must be the tube or control that is in that DNA well,
-- with or without _rr on the end.
CREATE TRIGGER run_sample_name_insert BEFORE INSERT ON run_sample
WHEN EXISTS (SELECT 1 FROM dna_well w
             WHERE w.dna_plate = NEW.dna_plate AND w.well = NEW.well
               AND NEW.sample_name <> COALESCE(w.lab_id, w.control_id)
               AND NEW.sample_name NOT GLOB COALESCE(w.lab_id, w.control_id) || '_rr*')
BEGIN SELECT RAISE(ABORT, 'run_sample: sample_name is not what the extraction log has in that well'); END;

CREATE TRIGGER run_sample_name_update BEFORE UPDATE ON run_sample
WHEN EXISTS (SELECT 1 FROM dna_well w
             WHERE w.dna_plate = NEW.dna_plate AND w.well = NEW.well
               AND NEW.sample_name <> COALESCE(w.lab_id, w.control_id)
               AND NEW.sample_name NOT GLOB COALESCE(w.lab_id, w.control_id) || '_rr*')
BEGIN SELECT RAISE(ABORT, 'run_sample: sample_name is not what the extraction log has in that well'); END;

-- A call must be at a locus that is in the run's multiplex.
CREATE TRIGGER allele_call_locus_insert BEFORE INSERT ON allele_call
WHEN (SELECT multiplex FROM locus WHERE locus = NEW.locus)
  <> (SELECT multiplex FROM genotyping_run WHERE run_id = NEW.run_id)
BEGIN SELECT RAISE(ABORT, 'allele_call: locus is not in this run''s multiplex'); END;

CREATE TRIGGER allele_call_locus_update BEFORE UPDATE OF run_id, locus ON allele_call
WHEN (SELECT multiplex FROM locus WHERE locus = NEW.locus)
  <> (SELECT multiplex FROM genotyping_run WHERE run_id = NEW.run_id)
BEGIN SELECT RAISE(ABORT, 'allele_call: locus is not in this run''s multiplex'); END;

-- ---------------------------------------------------------------------
-- Views
-- ---------------------------------------------------------------------

-- Every call with its tube, fish, corrected alleles and the usable / not usable
-- decision. The other views are built on this one, so the rule for a usable call
-- is written down once. Controls are included here, with lab_id and fish_id empty.
CREATE VIEW v_call AS
WITH sized AS (
    SELECT ac.*,
           rs.sample_file, rs.dna_plate, r.run_date, r.bin_set,
           w.lab_id, w.control_id, c.fish_id, l.panel_order,
           -- correction from the run's bin set to the reporting bin set
           b.add_to_get_v2
             - COALESCE((SELECT rb.add_to_get_v2
                         FROM bin_set s JOIN locus_bin rb ON rb.bin_set = s.bin_set
                         WHERE s.is_reporting = 1 AND rb.locus = ac.locus), 0) AS shift_bp,
           CASE WHEN ac.allele_1 IS NULL                         THEN 'failed'
                WHEN ac.allele_1 = 'OB' OR ac.allele_2 = 'OB'    THEN 'OB'
                WHEN ac.height_1 < 150  OR ac.height_2 < 150     THEN 'low peak'
                ELSE 'usable' END AS call_result
    FROM allele_call ac
    JOIN run_sample rs     ON rs.run_id = ac.run_id AND rs.well = ac.well
    JOIN genotyping_run r  ON r.run_id = ac.run_id
    JOIN locus l           ON l.locus = ac.locus
    JOIN locus_bin b       ON b.bin_set = r.bin_set AND b.locus = ac.locus
    JOIN dna_well w        ON w.dna_plate = rs.dna_plate AND w.well = rs.well
    LEFT JOIN sample s     ON s.lab_id = w.lab_id
    LEFT JOIN capture c    ON c.capture_id = s.capture_id
),
corrected AS (
    -- One allele and a blank is a homozygote, so the blank takes the first allele.
    SELECT sized.*,
           CASE WHEN allele_1 <> 'OB' THEN CAST(allele_1 AS INTEGER) + shift_bp END AS c1,
           CASE WHEN COALESCE(allele_2, allele_1) <> 'OB'
                THEN CAST(COALESCE(allele_2, allele_1) AS INTEGER) + shift_bp END AS c2
    FROM sized
)
SELECT run_id, run_date, dna_plate, well, sample_file,
       lab_id, control_id, fish_id,
       locus, panel_order, bin_set,
       allele_1, allele_2, size_1, size_2, height_1, height_2,
       min(c1, c2) AS allele_a,
       max(c1, c2) AS allele_b,
       call_result,
       (call_result = 'usable') AS is_usable
FROM corrected;

-- One row per tube.
CREATE VIEW v_sample_status AS
WITH plates AS (
    SELECT w.lab_id, p.dna_plate, p.extraction_date,
           row_number() OVER (PARTITION BY w.lab_id
                              ORDER BY p.extraction_date DESC, p.dna_plate DESC) AS newest
    FROM dna_well w JOIN dna_plate p ON p.dna_plate = w.dna_plate
    WHERE w.lab_id IS NOT NULL
),
runs AS (
    SELECT DISTINCT w.lab_id
    FROM run_sample rs JOIN dna_well w ON w.dna_plate = rs.dna_plate AND w.well = rs.well
    WHERE w.lab_id IS NOT NULL
),
usable AS (
    SELECT lab_id, count(DISTINCT locus) AS n_loci
    FROM v_call
    WHERE is_usable = 1 AND lab_id IS NOT NULL
    GROUP BY lab_id
)
SELECT s.lab_id,
       s.project_id,
       c.fish_id,
       c.site_code,
       si.site_name,
       c.capture_date           AS date_collected,
       s.date_received,
       p.dna_plate              AS latest_dna_plate,
       p.extraction_date        AS latest_plate_date,
       COALESCE(u.n_loci, 0)    AS usable_loci,
       CASE WHEN p.dna_plate IS NULL       THEN 'received'
            WHEN r.lab_id IS NULL          THEN 'extracted'
            WHEN COALESCE(u.n_loci, 0) < 10 THEN 'incomplete'
            ELSE 'complete' END AS status
FROM sample s
JOIN capture c      ON c.capture_id = s.capture_id
JOIN site si        ON si.site_code = c.site_code
LEFT JOIN plates p  ON p.lab_id = s.lab_id AND p.newest = 1
LEFT JOIN runs r    ON r.lab_id = s.lab_id
LEFT JOIN usable u  ON u.lab_id = s.lab_id
ORDER BY s.lab_id;

-- One row per capture.
CREATE VIEW v_fish_history AS
WITH tag_order AS (
    -- The current tag is the newest one that was never written down as an old tag.
    SELECT c.fish_id, c.pit_tag,
           row_number() OVER (PARTITION BY c.fish_id ORDER BY c.capture_date DESC) AS newest
    FROM capture c
    WHERE c.pit_tag IS NOT NULL
      AND NOT EXISTS (SELECT 1 FROM capture o
                      WHERE o.fish_id = c.fish_id AND o.old_pit_tag = c.pit_tag)
)
SELECT c.fish_id,
       t.pit_tag                                       AS current_pit_tag,
       row_number() OVER w                             AS capture_number,
       c.capture_date,
       c.site_code,
       si.site_name,
       c.total_length_mm,
       c.weight_kg,
       c.sex,
       CAST(julianday(c.capture_date)
            - julianday(lag(c.capture_date) OVER w) AS INTEGER) AS days_since_previous,
       c.total_length_mm - lag(c.total_length_mm) OVER w        AS growth_mm
FROM capture c
JOIN site si          ON si.site_code = c.site_code
LEFT JOIN tag_order t ON t.fish_id = c.fish_id AND t.newest = 1
WINDOW w AS (PARTITION BY c.fish_id ORDER BY c.capture_date)
ORDER BY c.fish_id, c.capture_date;

-- One row per fish and locus with at least one usable call.
CREATE VIEW v_fish_genotype AS
WITH tally AS (
    SELECT fish_id, locus, panel_order, allele_a, allele_b, count(*) AS n
    FROM v_call
    WHERE is_usable = 1 AND fish_id IS NOT NULL
    GROUP BY fish_id, locus, panel_order, allele_a, allele_b
),
ranked AS (
    SELECT tally.*,
           sum(n) OVER (PARTITION BY fish_id, locus) AS total,
           row_number() OVER (PARTITION BY fish_id, locus ORDER BY n DESC, allele_a, allele_b) AS place
    FROM tally
)
SELECT fish_id,
       locus,
       panel_order,
       CASE WHEN 2 * n > total THEN allele_a END AS allele_a,
       CASE WHEN 2 * n > total THEN allele_b END AS allele_b,
       total                                     AS usable_calls,
       n                                         AS agreeing_calls,
       CASE WHEN 2 * n > total THEN 'ok' ELSE 'conflict' END AS genotype_status
FROM ranked
WHERE place = 1
ORDER BY fish_id, panel_order;

-- One row per fish with a genotype at 10 or more loci.
CREATE VIEW v_genepop AS
WITH first_capture AS (
    SELECT fish_id, site_code,
           row_number() OVER (PARTITION BY fish_id ORDER BY capture_date) AS capture_number
    FROM capture
),
coded AS (
    SELECT fish_id, locus, printf('%03d%03d', allele_a, allele_b) AS code
    FROM v_fish_genotype
    WHERE genotype_status = 'ok'
)
SELECT f.site_code AS population,
       g.fish_id,
       COALESCE(max(CASE g.locus WHEN 'Afu68'   THEN g.code END), '000000') AS afu68,
       COALESCE(max(CASE g.locus WHEN 'Afu68b'  THEN g.code END), '000000') AS afu68b,
       COALESCE(max(CASE g.locus WHEN 'AciG35'  THEN g.code END), '000000') AS acig35,
       COALESCE(max(CASE g.locus WHEN 'AciG110' THEN g.code END), '000000') AS acig110,
       COALESCE(max(CASE g.locus WHEN 'AfuG9'   THEN g.code END), '000000') AS afug9,
       COALESCE(max(CASE g.locus WHEN 'AfuG56'  THEN g.code END), '000000') AS afug56,
       COALESCE(max(CASE g.locus WHEN 'AfuG63'  THEN g.code END), '000000') AS afug63,
       COALESCE(max(CASE g.locus WHEN 'AfuG74'  THEN g.code END), '000000') AS afug74,
       COALESCE(max(CASE g.locus WHEN 'AfuG112' THEN g.code END), '000000') AS afug112,
       COALESCE(max(CASE g.locus WHEN 'AfuG160' THEN g.code END), '000000') AS afug160,
       COALESCE(max(CASE g.locus WHEN 'AfuG195' THEN g.code END), '000000') AS afug195,
       COALESCE(max(CASE g.locus WHEN 'Spl120'  THEN g.code END), '000000') AS spl120
FROM coded g
JOIN first_capture f ON f.fish_id = g.fish_id AND f.capture_number = 1
GROUP BY f.site_code, g.fish_id
HAVING count(*) >= 10
ORDER BY f.site_code, g.fish_id;

COMMIT;
