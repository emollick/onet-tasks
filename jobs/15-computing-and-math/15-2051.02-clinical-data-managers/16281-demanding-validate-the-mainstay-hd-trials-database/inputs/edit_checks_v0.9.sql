-- MAINSTAY-HD (PBKC-2025-02)  programmed checks, version 0.9
-- A. Moreno, last change 2026-01-28
-- Run by run_checks.py every night at 02:00 against the REDCap extract (SQLite).
-- The job reads the @ lines, so keep them exactly as laid out.

-- @setup v_rand - participants with a randomization number
DROP VIEW IF EXISTS v_rand;
CREATE TEMP VIEW v_rand AS
SELECT subjid, randno, rand_dtm, date(rand_dtm) AS randdt
FROM rand
WHERE subjid IS NOT NULL;

-- @setup v_labn - lab results with the result as a number (used by SC, LB and DS checks)
DROP VIEW IF EXISTS v_labn;
CREATE TEMP VIEW v_labn AS
SELECT subjid, visit, lbdt, rptdt, testcd, orres, unit, CAST(orres AS REAL) AS val
FROM lab;

-- @setup v_hd - dialysis sessions with length in minutes (used by HD checks)
DROP VIEW IF EXISTS v_hd;
CREATE TEMP VIEW v_hd AS
SELECT h.*, s.shift,
       CAST(ROUND((julianday(h.hddt || ' ' || h.entm) - julianday(h.hddt || ' ' || h.sttm)) * 1440) AS INTEGER) AS dur_min
FROM hd h
JOIN subj s ON s.subjid = h.subjid;


-- ======================================================================
-- SCREENING AND CONSENT
-- ======================================================================
-- @check  SC-01
-- @form   Demographics
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Age at consent works out under 18 (born {brthdt}, consent {icdt}). Please check both dates against source.
SELECT subjid, brthdt, icdt
FROM subj
WHERE CAST(strftime('%Y',icdt) AS INTEGER) - CAST(strftime('%Y',brthdt) AS INTEGER) < 18;

-- @check  SC-02
-- @form   Consent
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Consent date or time is blank (date {icdt}, time {ictm}). Please complete from the signed form.
SELECT subjid, icdt, ictm
FROM subj
WHERE icdt IS NULL OR ictm IS NULL;

-- @check  SC-03
-- @form   Consent
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Consent form version {icver} was signed {icdt}. Please check which version the participant signed.
SELECT subjid, icver, icdt
FROM subj
WHERE icver <> CASE WHEN icdt >= '2025-11-24' THEN '2.0' ELSE '1.0' END;

-- @check  SC-04
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening labs are dated {lbdt} and consent is dated {icdt}. Please check both dates.
SELECT DISTINCT s.subjid, l.lbdt, s.icdt
FROM subj s
JOIN lab l ON l.subjid = s.subjid AND l.visit = 'SCR'
WHERE l.lbdt < s.icdt;

-- @check  SC-05
-- @form   Randomization
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Randomization is stamped {rand_dtm} and consent is {icdt} {ictm}. Please check the consent date and time.
SELECT s.subjid, r.rand_dtm, s.icdt, s.ictm
FROM subj s
JOIN v_rand r ON r.subjid = s.subjid
WHERE datetime(r.rand_dtm) < datetime(s.icdt || ' ' || s.ictm);

-- @check  SC-06
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening ferritin is {orres} ng/mL, above the entry limit. Please check the result and eligibility.
SELECT subjid, lbdt, orres
FROM v_labn
WHERE visit = 'SCR' AND testcd = 'FERR' AND val > 400;

-- @check  SC-07
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening TSAT is {orres}%, which does not meet the entry criterion. Please check the result and eligibility.
SELECT subjid, lbdt, orres
FROM v_labn
WHERE visit = 'SCR' AND testcd = 'TSAT' AND val >= 30;

-- @check  SC-08
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening hemoglobin is {orres} g/dL, outside the entry range. Please check the result and eligibility.
SELECT subjid, lbdt, orres
FROM v_labn
WHERE visit = 'SCR' AND testcd = 'HGB' AND (val < 9.0 OR val > 12.0);

-- @check  SC-09
-- @form   Demographics
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    First hemodialysis {hdstdt} is less than 90 days before consent {icdt}. Please check both dates.
SELECT subjid, hdstdt, icdt
FROM subj
WHERE julianday(icdt) - julianday(hdstdt) < 90;


-- ======================================================================
-- RANDOMIZATION
-- ======================================================================
-- @check  RN-01
-- @form   Eligibility
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Participant was randomized {rand_dtm} but eligibility is recorded as {allmet}. Please review the eligibility form.
SELECT r.subjid, r.rand_dtm, e.allmet
FROM v_rand r
LEFT JOIN elig e ON e.subjid = r.subjid
WHERE e.allmet <> 'Y';

-- @check  RN-02
-- @form   Randomization
-- @route  DM
-- @status ACTIVE
-- @key    subjid
-- @msg    Participant has {n} randomization numbers. Check with the randomization system.
SELECT subjid, COUNT(*) AS n
FROM v_rand
GROUP BY subjid
HAVING COUNT(*) > 1;

-- @check  RN-03
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} dated {dosdt} is recorded for a participant ID with no randomization. Please check the ID.
SELECT d.subjid, d.doseno, d.dosdt
FROM dose d
WHERE d.subjid NOT IN (SELECT subjid FROM rand);

-- @check  RN-04
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose 1 is recorded {dosdt} {dostm} and randomization is stamped {rand_dtm}. Please check the dose date and time.
SELECT d.subjid, d.doseno, d.dosdt, d.dostm, r.rand_dtm
FROM dose d
JOIN v_rand r ON r.subjid = d.subjid
WHERE d.doseno = 1 AND d.given = 'Y'
  AND datetime(d.dosdt || ' ' || d.dostm) < datetime(r.rand_dtm);


-- ======================================================================
-- VISITS
-- ======================================================================
-- @check  VS-01
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is {off} days from the target date. Please check the visit date.
SELECT v.subjid, v.visit, v.visdt,
       CAST(julianday(v.visdt) - julianday(r.randdt) - 7*CAST(SUBSTR(v.visit,2) AS INTEGER) AS INTEGER) AS off
FROM visit v
JOIN v_rand r ON r.subjid = v.subjid
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y'
  AND ABS(julianday(v.visdt) - julianday(r.randdt) - 7*CAST(SUBSTR(v.visit,2) AS INTEGER)) > 7;

-- @check  VS-02
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} is marked not done. Please give the reason.
SELECT subjid, visit
FROM visit
WHERE done = 'N' AND (ndreas IS NULL OR TRIM(ndreas) = '');

-- @check  VS-03
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is not the mid-week session for a {sched} schedule. Please check the visit date.
SELECT v.subjid, v.visit, v.visdt, s.sched
FROM visit v
JOIN subj s ON s.subjid = v.subjid
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y'
  AND strftime('%w', v.visdt) <> CASE s.sched WHEN 'MWF' THEN '3' ELSE '4' END;

-- @check  VS-04
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} is dated {visdt}, which is after the date of entry. Please check the visit date.
SELECT subjid, visit, visdt
FROM visit
WHERE visdt > :asof;

-- @check  VS-05
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} is dated {visdt}, a Sunday. Please check the visit date.
SELECT subjid, visit, visdt
FROM visit
WHERE visit GLOB 'W[0-9]*' AND done = 'Y' AND strftime('%w', visdt) = '0';

-- @check  VS-06
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is not later than visit {pv} on {pd}. Please check both dates.
SELECT v.subjid, v.visit, v.visdt, p.visit AS pv, p.visdt AS pd
FROM visit v
JOIN visit p ON p.subjid = v.subjid AND p.done = 'Y' AND p.visit GLOB 'W[0-9]*'
 AND CAST(SUBSTR(p.visit,2) AS INTEGER) < CAST(SUBSTR(v.visit,2) AS INTEGER)
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y' AND v.visdt <= p.visdt;


-- ======================================================================
-- DIALYSIS SESSIONS
-- ======================================================================
-- @check  HD-01
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Session start {sttm} and end {entm} on {hddt} do not run in order. Please check both times.
SELECT subjid, visit, hddt, sttm, entm
FROM hd
WHERE entm <= sttm;

-- @check  HD-02
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Session on {hddt} ran {dur_min} minutes ({sttm} to {entm}). Please confirm the start and end times.
SELECT subjid, visit, hddt, sttm, entm, dur_min
FROM v_hd
WHERE dur_min < 120 OR dur_min > 360;

-- @check  HD-03
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Post-dialysis weight {postwt} kg is higher than pre-dialysis weight {prewt} kg. Please check both weights.
SELECT subjid, visit, prewt, postwt
FROM hd
WHERE postwt > prewt;

-- @check  HD-04
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Fluid removed {uf_ml} mL does not fit the weight change {prewt} to {postwt} kg. Please check all three values.
SELECT subjid, visit, uf_ml, prewt, postwt
FROM hd
WHERE ABS((prewt - postwt) - uf_ml / 1000.0) > 1.5;

-- @check  HD-05
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Pre- or post-dialysis weight is blank (pre {prewt}, post {postwt}). Please complete from the run sheet.
SELECT subjid, visit, prewt, postwt
FROM hd
WHERE prewt IS NULL OR postwt IS NULL;

-- @check  HD-06
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Pre-dialysis weight {prewt} kg differs from {pw} kg at the previous visit. Please check the weight.
SELECT subjid, visit, prewt, pw
FROM (SELECT subjid, visit, prewt, LAG(prewt) OVER (PARTITION BY subjid ORDER BY hddt) AS pw FROM hd)
WHERE ABS(prewt - pw) / pw >= 0.10;

-- @check  HD-07
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Post-dialysis BUN {bunpost} is not lower than pre-dialysis BUN {bunpre}. Please check both results.
SELECT subjid, visit, bunpre, bunpost
FROM hd
WHERE bunpost >= bunpre;

-- @check  HD-08
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    BUN {bunpre} before and {bunpost} after gives a urea reduction of {urr}%. Please check both results.
SELECT subjid, visit, bunpre, bunpost, ROUND(100.0 * (bunpre - bunpost) / bunpre) AS urr
FROM hd
WHERE 100.0 * (bunpre - bunpost) / bunpre NOT BETWEEN 50 AND 90;

-- @check  HD-09
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Recorded Kt/V {ktv} does not agree with the BUNs, weight, fluid removed and session time on the form. Please check these values.
SELECT subjid, visit, ktv
FROM v_hd
WHERE ABS(ktv - ( -ln(bunpost/bunpre - 0.008*dur_min)
                  + (4 - 3.5*bunpost/bunpre) * uf_ml/postwt )) > 0.10;

-- @check  HD-10
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Recorded Kt/V is {ktv}. Please check the value.
SELECT subjid, visit, ktv
FROM hd
WHERE ktv NOT BETWEEN 0.80 AND 3.00;

-- @check  HD-11
-- @form   Dialysis session
-- @route  MM
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Fluid removal rate on {hddt} works out at {ufr} mL/kg/h. For medical review.
SELECT subjid, visit, hddt, ROUND(uf_ml / (dur_min/60.0) / postwt, 1) AS ufr
FROM v_hd
WHERE uf_ml / (dur_min/60.0) / postwt > 13;


-- ======================================================================
-- LABS
-- ======================================================================
-- @check  LB-01
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} g/dL on {lbdt} is outside the plausible range. Please check the result and unit.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val NOT BETWEEN 4.0 AND 18.0;

-- @check  LB-02
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} on {lbdt} may be in g/L. Please check the unit.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val > 25;

-- @check  LB-03
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Ferritin of {orres} ng/mL on {lbdt} is outside the plausible range. Please check the result.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'FERR' AND val NOT BETWEEN 5 AND 3000;

-- @check  LB-04
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    TSAT of {tsat}% on {lbdt} does not agree with iron {iron} and TIBC {tibc}. Please check the three results.
SELECT t.subjid, t.visit, t.lbdt, t.orres AS tsat, i.orres AS iron, b.orres AS tibc
FROM v_labn t
JOIN v_labn i ON i.subjid = t.subjid AND i.lbdt = t.lbdt AND i.testcd = 'IRON'
JOIN v_labn b ON b.subjid = t.subjid AND b.lbdt = t.lbdt AND b.testcd = 'TIBC'
WHERE t.testcd = 'TSAT' AND ABS(t.val - 100.0 * i.val / b.val) > 2;

-- @check  LB-05
-- @form   Lab
-- @route  MM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} g/dL on {lbdt} is above 13.0. For medical review of ESA dosing.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val > 13.0;

-- @check  LB-06
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Labs for visit {visit} are dated {lbdt} and the visit is dated {visdt}. Please check both dates.
SELECT DISTINCT l.subjid, l.visit, l.lbdt, v.visdt
FROM lab l
JOIN visit v ON v.subjid = l.subjid AND v.visit = l.visit
WHERE l.lbdt <> v.visdt;

-- @check  LB-07
-- @form   Lab
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    The lab panel for visit {visit} has {n} of 6 tests. Please check whether all six were drawn.
SELECT v.subjid, v.visit, COUNT(DISTINCT l.testcd) AS n
FROM visit v
LEFT JOIN lab l ON l.subjid = v.subjid AND l.visit = v.visit
WHERE v.done = 'Y' AND v.visit <> 'W0' AND v.visdt <= :asof
GROUP BY v.subjid, v.visit
HAVING COUNT(DISTINCT l.testcd) < 6;

-- @check  LB-08
-- @form   Lab
-- @route  DM
-- @status ACTIVE
-- @key    subjid, lbdt, testcd
-- @msg    {testcd} on {lbdt} is loaded {n} times. Check the lab load.
SELECT subjid, lbdt, testcd, COUNT(*) AS n
FROM lab
GROUP BY subjid, lbdt, testcd
HAVING COUNT(*) > 1;

-- @check  LB-09
-- @form   Lab
-- @route  MM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Ferritin of {orres} ng/mL on {lbdt} is above 1,000. For safety review.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'FERR' AND val > 1000;


-- ======================================================================
-- STUDY DOSES
-- ======================================================================
-- @check  DS-01
-- @form   Study dose
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} was given {dosdt} with ferritin {ferr} and TSAT {tsat}%. Please confirm the dose should not have been held.
SELECT d.subjid, d.doseno, d.dosdt, f.orres AS ferr, t.orres AS tsat
FROM dose d
JOIN v_labn f ON f.subjid = d.subjid AND f.testcd = 'FERR'
 AND f.lbdt = (SELECT MAX(x.lbdt) FROM lab x
               WHERE x.subjid = d.subjid AND x.testcd = 'FERR' AND x.lbdt <= d.dosdt)
JOIN v_labn t ON t.subjid = f.subjid AND t.testcd = 'TSAT' AND t.lbdt = f.lbdt
WHERE d.given = 'Y' AND (f.val > 700 OR t.val > 40);

-- @check  DS-02
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} on {dosdt} is marked not given. Please give the reason.
SELECT subjid, doseno, dosdt
FROM dose
WHERE given = 'N' AND (reasnd IS NULL OR TRIM(reasnd) = '');

-- @check  DS-03
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} on {dosdt} is {gap} days after the previous dose on {pd}. Please check both dates.
SELECT subjid, doseno, dosdt, pd, gap
FROM (SELECT subjid, doseno, dosdt, pd, CAST(julianday(dosdt) - julianday(pd) AS INTEGER) AS gap
      FROM (SELECT subjid, doseno, dosdt, LAG(dosdt) OVER (PARTITION BY subjid ORDER BY doseno) AS pd FROM dose))
WHERE gap < 11 OR gap > 17;

-- @check  DS-04
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Volume given for dose {doseno} is {vol_ml} mL. Please check the volume.
SELECT subjid, doseno, vol_ml
FROM dose
WHERE given = 'Y' AND (vol_ml IS NULL OR vol_ml <> 5.0);

-- @check  DS-05
-- @form   Study dose
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Kit {kitno} is recorded for more than one dose, including dose {doseno}. Check against the pharmacy log.
SELECT subjid, doseno, kitno
FROM dose
WHERE kitno IN (SELECT kitno FROM dose WHERE kitno IS NOT NULL GROUP BY kitno HAVING COUNT(*) > 1);

-- @check  DS-06
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} is dated {dosdt}, after end of study on {eosdt}. Please check the dose date.
SELECT d.subjid, d.doseno, d.dosdt, e.eosdt
FROM dose d
JOIN eos e ON e.subjid = d.subjid
WHERE d.dosdt > e.eosdt;

-- @check  DS-07
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} is dated {dosdt}, not a dialysis day for a {sched} schedule. Please check the dose date.
SELECT d.subjid, d.doseno, d.dosdt, s.sched
FROM dose d
JOIN subj s ON s.subjid = d.subjid
WHERE INSTR(CASE s.sched WHEN 'MWF' THEN '135' ELSE '246' END, strftime('%w', d.dosdt)) = 0;


-- ======================================================================
-- ESA
-- ======================================================================
-- @check  ES-01
-- @form   ESA weekly
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    ESA dose for week {weekno} is blank. Please enter the dose or mark the week as no ESA given.
SELECT subjid, weekno
FROM esa
WHERE COALESCE(noneyn,'N') <> 'Y' AND dose IS NULL;

-- @check  ES-02
-- @form   ESA weekly
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    Epoetin alfa dose for week {weekno} is {dose}. Please check the dose.
SELECT subjid, weekno, dose
FROM esa
WHERE prod = 'EPO' AND dose NOT BETWEEN 500 AND 60000;

-- @check  ES-03
-- @form   ESA weekly
-- @route  DM
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    Week {weekno} has {n} ESA records. Check for a duplicate entry.
SELECT subjid, weekno, COUNT(*) AS n
FROM esa
GROUP BY subjid, weekno
HAVING COUNT(*) > 1;


-- ======================================================================
-- ADVERSE EVENTS
-- ======================================================================
-- @check  AE-01
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: end date {endt} is before start date {stdt}. Please check both dates.
SELECT subjid, aeno, term, stdt, endt
FROM ae
WHERE endt < stdt;

-- @check  AE-02
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: marked ongoing with an end date of {endt}. Please check.
SELECT subjid, aeno, term, endt
FROM ae
WHERE ongo = 'Y' AND endt IS NOT NULL;

-- @check  AE-03
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: the serious question is blank. Please complete.
SELECT subjid, aeno, term
FROM ae
WHERE ser IS NULL;

-- @check  AE-04
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: participant was hospitalized. Please change serious to Yes and send an SAE report.
SELECT subjid, aeno, term
FROM ae
WHERE hosp = 'Y' AND COALESCE(ser,'N') <> 'Y';

-- @check  AE-05
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: clinic aware {awaredtm}, report received {rptdtm}. Please check the times and explain any delay.
SELECT subjid, aeno, term, awaredtm, rptdtm
FROM ae
WHERE ser = 'Y' AND date(rptdtm) > date(awaredtm, '+1 day');

-- @check  AE-06
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: outcome is fatal and no date of death is recorded at end of study. Please check both forms.
SELECT a.subjid, a.aeno, a.term
FROM ae a
LEFT JOIN eos e ON e.subjid = a.subjid
WHERE a.outc = 'FATAL' AND e.dthdt IS NULL;

-- @check  AE-07
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: relationship to study treatment is blank. Please complete.
SELECT subjid, aeno, term
FROM ae
WHERE rel IS NULL;

-- @check  AE-08
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: start date {stdt} is before consent on {icdt}. Please check the start date or move to medical history.
SELECT a.subjid, a.aeno, a.term, a.stdt, s.icdt
FROM ae a
JOIN subj s ON s.subjid = a.subjid
WHERE CASE WHEN SUBSTR(a.stdt,6,2) = 'UN' THEN SUBSTR(a.stdt,1,4) < SUBSTR(s.icdt,1,4)
           WHEN SUBSTR(a.stdt,9,2) = 'UN' THEN SUBSTR(a.stdt,1,7) < SUBSTR(s.icdt,1,7)
           ELSE a.stdt < s.icdt END;


-- ======================================================================
-- MEDICATIONS
-- ======================================================================
-- @check  CM-01
-- @form   Medications
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, cmno
-- @msg    {cmtrt} started {stdt}, after randomization. Please check the medication and dates.
SELECT c.subjid, c.cmno, c.cmtrt, c.stdt
FROM cm c
JOIN v_rand r ON r.subjid = c.subjid
WHERE LOWER(c.cmtrt) LIKE '%iron%' AND c.stdt >= r.randdt;

-- @check  CM-02
-- @form   Medications
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, cmno
-- @msg    {cmtrt}: end date {endt} is before start date {stdt}. Please check both dates.
SELECT subjid, cmno, cmtrt, stdt, endt
FROM cm
WHERE endt < stdt;

-- @check  CM-03
-- @form   Medications
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, cmno
-- @msg    {cmtrt}: indication is blank. Please complete.
SELECT subjid, cmno, cmtrt
FROM cm
WHERE indic IS NULL OR TRIM(indic) = '';


-- ======================================================================
-- END OF STUDY
-- ======================================================================
-- @check  EO-01
-- @form   End of study
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    End of study is dated {eosdt} but visit {visit} is dated {visdt}. Please check both dates.
SELECT e.subjid, v.visit, v.visdt, e.eosdt
FROM eos e
JOIN visit v ON v.subjid = e.subjid
WHERE v.visdt > e.eosdt;

-- @check  EO-02
-- @form   End of study
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Reason for leaving is death and the date of death is blank. Please complete.
SELECT subjid
FROM eos
WHERE reason = 'DEATH' AND dthdt IS NULL;

-- @check  EO-03
-- @form   End of study
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Participant is marked completed but has no completed Week 24 visit. Please check.
SELECT e.subjid
FROM eos e
WHERE e.reason = 'COMPLETED'
  AND NOT EXISTS (SELECT 1 FROM visit v WHERE v.subjid = e.subjid AND v.visit = 'W24' AND v.done = 'Y');

