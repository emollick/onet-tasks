-- MAINSTAY-HD (PBKC-2025-02)  programmed checks, version 1.0
-- February 2026. Replaces version 0.9 of 2026-01-28 (A. Moreno).
-- Run by run_checks.py every night at 02:00 against the REDCap extract (SQLite).
-- The job reads the @ lines, so keep them exactly as laid out.
-- What changed from 0.9, why, and the tests: check_validation.xlsx.
--
-- Active checks by route: CRC 45 (limit 46), UBN 9, MM 2, DM 3 (limit 5), UDM 5. Total 64.
-- Retired, kept here for the record: VS-05, VS-06, HD-01, HD-07, LB-02.
--
-- BLINDING. Ferritin, iron, TIBC, TSAT and dose holds are masked after randomization
-- (protocol section 8). Any check that shows them goes to UBN or UDM only, never to
-- CRC, MM or DM.
--
-- TO UPDATE BY HAND (none of this is in the database; the source is Clinics_and_activation.xlsx):
--   1. v_clinic   Broken Bow (04) has no version 2.0 date yet. Put it in the day the clinic activates.
--   2. v_holiday  Add each new holiday week before it starts.

-- @setup v_clinic - version 2.0 activation date and clock for each clinic
-- v2dt     first day the clinic works under protocol 2.0. NULL = still on version 1.0.
-- to_ctl   what to add to a clinic time to get Grand Island (Central) time. Ogallala, Sidney and
--          Scottsbluff keep Mountain time. The randomization system and safety mailbox stamp Central.
DROP VIEW IF EXISTS v_clinic;
CREATE TEMP VIEW v_clinic AS
          SELECT '01' AS siteid, '2025-12-08' AS v2dt, '+0 minutes' AS to_ctl   -- Grand Island
UNION ALL SELECT '02', '2025-12-10', '+0 minutes'                               -- Hastings
UNION ALL SELECT '03', '2025-12-15', '+0 minutes'                               -- Kearney
UNION ALL SELECT '04', NULL,         '+0 minutes'                               -- Broken Bow: ENTER DATE WHEN ACTIVE, e.g. '2026-02-23'
UNION ALL SELECT '05', '2026-01-05', '+0 minutes'                               -- North Platte
UNION ALL SELECT '06', '2025-12-17', '+60 minutes'                              -- Ogallala (Mountain)
UNION ALL SELECT '07', '2026-01-12', '+60 minutes'                              -- Sidney (Mountain)
UNION ALL SELECT '08', '2025-12-11', '+60 minutes';                             -- Panhandle, Scottsbluff (Mountain)

-- @setup v_holiday - weeks on the holiday run schedule, Sunday to Saturday
-- In these weeks MWF patients run Sunday, Tuesday, Friday and TTS patients run Monday, Wednesday, Saturday.
DROP VIEW IF EXISTS v_holiday;
CREATE TEMP VIEW v_holiday AS
          SELECT '2025-11-23' AS d1, '2025-11-29' AS d2
UNION ALL SELECT '2025-12-21', '2025-12-27'
UNION ALL SELECT '2025-12-28', '2026-01-03';

-- @setup v_rand - one row for every randomization number given to a participant (RN-02 only)
DROP VIEW IF EXISTS v_rand;
CREATE TEMP VIEW v_rand AS
SELECT subjid, randno, rand_dtm, date(rand_dtm) AS randdt
FROM rand
WHERE subjid IS NOT NULL;

-- @setup v_rand1 - one row per randomized participant, first randomization
DROP VIEW IF EXISTS v_rand1;
CREATE TEMP VIEW v_rand1 AS
SELECT subjid, MIN(rand_dtm) AS rand_dtm, date(MIN(rand_dtm)) AS randdt
FROM rand
WHERE subjid IS NOT NULL
GROUP BY subjid;

-- @setup v_num - the numbers 0 to 24 (study weeks, visits, dose numbers)
DROP VIEW IF EXISTS v_num;
CREATE TEMP VIEW v_num AS
WITH RECURSIVE k(n) AS (SELECT 0 UNION ALL SELECT n + 1 FROM k WHERE n < 24)
SELECT n FROM k;

-- @setup v_labn - lab results with the result as a number (used by SC, LB and DS checks)
-- The lab reports high ferritin as >1650. The sign is dropped, so >1650 counts as 1650.
-- A result with no number in it (for example HEMOLYZED) gives val NULL, not 0.
-- DISTINCT: a result loaded twice gives one finding. LB-08 reports the double load.
DROP VIEW IF EXISTS v_labn;
CREATE TEMP VIEW v_labn AS
SELECT DISTINCT subjid, visit, lbdt, rptdt, testcd, orres, unit,
       CASE WHEN num GLOB '[0-9]*' THEN CAST(num AS REAL) END AS val
FROM (SELECT l.*, TRIM(REPLACE(REPLACE(REPLACE(REPLACE(orres,'>',''),'<',''),'=',''),',','')) AS num FROM lab l);

-- @setup v_hd - dialysis sessions with length in minutes (used by HD checks)
-- The session date is the day the run started, so an end time at or before the start time is the next day.
DROP VIEW IF EXISTS v_hd;
CREATE TEMP VIEW v_hd AS
SELECT h.*, COALESCE(s.shift,'?') AS shift,
       CAST(ROUND((julianday(h.hddt || ' ' || h.entm) - julianday(h.hddt || ' ' || h.sttm)) * 1440) AS INTEGER)
       + CASE WHEN h.entm <= h.sttm THEN 1440 ELSE 0 END AS dur_min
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
-- @msg    Age at consent works out under 18, or cannot be worked out (born {brthdt}, consent {icdt}). Please check both dates against source.
-- 1.0: Age in completed years. A blank date of birth is also a finding.
SELECT subjid, brthdt, icdt
FROM subj
WHERE CAST(strftime('%Y',icdt) AS INTEGER) - CAST(strftime('%Y',brthdt) AS INTEGER)
      - (strftime('%m-%d',icdt) < strftime('%m-%d',brthdt)) < 18
   OR brthdt IS NULL;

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
-- @msg    Consent form version {icver} was signed {icdt}. The version in use at the clinic that day was {usever}. Please check the signed form.
-- 1.0: Version in use at that clinic on the day of consent, from v_clinic. A blank version is also a finding.
SELECT subjid, icver, icdt, usever
FROM (SELECT s.subjid, s.icver, s.icdt, CASE WHEN s.icdt >= c.v2dt THEN '2.0' ELSE '1.0' END AS usever
      FROM subj s
      JOIN v_clinic c ON c.siteid = s.siteid)
WHERE icdt IS NOT NULL AND (icver IS NULL OR icver <> usever);

-- @check  SC-04
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening labs are dated {lbdt}, consent {icdt} and randomization {randdt}. Labs can be up to 30 days before consent and no later than randomization. Please check the dates.
-- 1.0: Protocol 4.2: routine labs may be used if drawn no more than 30 days before consent.
SELECT DISTINCT s.subjid, l.lbdt, s.icdt, r.randdt
FROM subj s
JOIN lab l ON l.subjid = s.subjid AND l.visit = 'SCR'
LEFT JOIN v_rand1 r ON r.subjid = s.subjid
WHERE julianday(s.icdt) - julianday(l.lbdt) > 30 OR l.lbdt > r.randdt;

-- @check  SC-05
-- @form   Randomization
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Randomization is stamped {rand_dtm} (Central) and consent is {icdt} {ictm} (clinic clock), which is later. Please check the consent date and time.
-- 1.0: Consent is on the clinic clock and randomization is stamped Central, so consent is moved to Central first.
SELECT s.subjid, r.rand_dtm, s.icdt, s.ictm
FROM subj s
JOIN v_clinic c ON c.siteid = s.siteid
JOIN v_rand1 r ON r.subjid = s.subjid
WHERE datetime(r.rand_dtm) < datetime(s.icdt || ' ' || s.ictm, c.to_ctl);

-- @check  SC-06
-- @form   Lab - screening
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, lbdt
-- @msg    Screening ferritin is {orres} ng/mL. The entry limit at the clinic on the day of consent was {lim}. Please check the result and eligibility.
-- 1.0: Limit by the version in use at the clinic on the day of consent: 500 under version 1.0, 400 under 2.0.
SELECT subjid, lbdt, orres, lim
FROM (SELECT l.subjid, l.lbdt, l.orres, l.val, CASE WHEN s.icdt >= c.v2dt THEN 400 ELSE 500 END AS lim
      FROM v_labn l
      JOIN subj s ON s.subjid = l.subjid
      JOIN v_clinic c ON c.siteid = s.siteid
      WHERE l.visit = 'SCR' AND l.testcd = 'FERR')
WHERE val > lim;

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
-- @msg    First hemodialysis {hdstdt} is blank or less than 90 days before consent {icdt}. Please check both dates.
-- 1.0: A blank first-dialysis date is also a finding.
SELECT subjid, hdstdt, icdt
FROM subj
WHERE julianday(icdt) - julianday(hdstdt) < 90 OR hdstdt IS NULL;


-- ======================================================================
-- RANDOMIZATION
-- ======================================================================
-- @check  RN-01
-- @form   Eligibility
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    Participant was randomized {rand_dtm}. Eligibility is recorded as {allmet}, confirmed {confdt}. The form has to be complete, with every criterion met, before randomization. Please review the eligibility form.
-- 1.0: Finds a missing form, a blank answer, and a form confirmed after randomization, as well as a No.
SELECT r.subjid, r.rand_dtm, e.allmet, e.confdt
FROM v_rand1 r
LEFT JOIN elig e ON e.subjid = r.subjid
WHERE e.allmet IS NULL OR e.allmet <> 'Y' OR e.confdt IS NULL OR e.confdt > r.randdt;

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
-- 1.0: NOT EXISTS, because NOT IN finds nothing once the export holds a released number with no participant.
SELECT d.subjid, d.doseno, d.dosdt
FROM dose d
WHERE NOT EXISTS (SELECT 1 FROM v_rand1 r WHERE r.subjid = d.subjid);

-- @check  RN-04
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} is recorded {dosdt} {dostm} (clinic clock) and randomization is stamped {rand_dtm} (Central). Please check the dose date and time.
-- 1.0: Dose time is on the clinic clock, so it is moved to Central first. Looks at every dose given, not only dose 1.
-- A dose on the day of randomization with no time is also a finding, because the order cannot be shown.
SELECT d.subjid, d.doseno, d.dosdt, d.dostm, r.rand_dtm
FROM dose d
JOIN v_rand1 r ON r.subjid = d.subjid
JOIN subj s ON s.subjid = d.subjid
JOIN v_clinic c ON c.siteid = s.siteid
WHERE d.given = 'Y'
  AND (datetime(d.dosdt || ' ' || d.dostm, c.to_ctl) < datetime(r.rand_dtm)
       OR (d.dostm IS NULL AND d.dosdt <= r.randdt));


-- ======================================================================
-- VISITS
-- ======================================================================
-- @check  VS-01
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is {off} days from the target date. Please check the visit date.
-- 1.0: Counts from the first randomization, so a participant with two numbers (RN-02) gives one finding.
SELECT v.subjid, v.visit, v.visdt,
       CAST(julianday(v.visdt) - julianday(r.randdt) - 7*CAST(SUBSTR(v.visit,2) AS INTEGER) AS INTEGER) AS off
FROM visit v
JOIN v_rand1 r ON r.subjid = v.subjid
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
-- 1.0: In a holiday week the mid-week session is the middle holiday run: Tuesday for MWF, Wednesday for TTS.
SELECT v.subjid, v.visit, v.visdt, s.sched
FROM visit v
JOIN subj s ON s.subjid = v.subjid
LEFT JOIN v_holiday h ON v.visdt BETWEEN h.d1 AND h.d2
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y'
  AND strftime('%w', v.visdt) <> CASE WHEN h.d1 IS NULL THEN CASE s.sched WHEN 'MWF' THEN '3' ELSE '4' END
                                      ELSE CASE s.sched WHEN 'MWF' THEN '2' ELSE '3' END END;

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
-- @status RETIRED
-- @key    subjid, visit
-- @msg    Visit {visit} is dated {visdt}, a Sunday. Please check the visit date.
-- Retired in 1.0: VS-03 finds every one of these. A Sunday is never the mid-week session, in a normal or a holiday week.
SELECT subjid, visit, visdt
FROM visit
WHERE visit GLOB 'W[0-9]*' AND done = 'Y' AND strftime('%w', visdt) = '0';

-- @check  VS-06
-- @form   Visit
-- @route  CRC
-- @status RETIRED
-- @key    subjid, visit
-- @msg    Visit {visit} on {visdt} is not later than visit {pv} on {pd}. Please check both dates.
-- Retired in 1.0: VS-01 finds every one of these. Two scheduled visits cannot be out of order unless one is more than 7 days off target.
SELECT v.subjid, v.visit, v.visdt, p.visit AS pv, p.visdt AS pd
FROM visit v
JOIN visit p ON p.subjid = v.subjid AND p.done = 'Y' AND p.visit GLOB 'W[0-9]*'
 AND CAST(SUBSTR(p.visit,2) AS INTEGER) < CAST(SUBSTR(v.visit,2) AS INTEGER)
WHERE v.visit GLOB 'W[0-9]*' AND v.done = 'Y' AND v.visdt <= p.visdt;

-- @check  VS-07
-- @form   Visit
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    There is no record for visit {visit}, due {target}. Please enter the visit, or record it as not done with the reason.
-- New in 1.0. Protocol 9.2 item 8. Opens the day after the visit window closes (target + 7 days). Stops at end of study.
SELECT t.subjid, t.visit, t.target
FROM (SELECT r.subjid, 'W' || k.n AS visit, date(r.randdt, '+' || (7*k.n) || ' days') AS target
      FROM v_rand1 r
      JOIN v_num k ON k.n % 4 = 0) t
LEFT JOIN eos e ON e.subjid = t.subjid
WHERE date(t.target, '+7 days') < :asof
  AND (e.eosdt IS NULL OR t.target <= e.eosdt)
  AND NOT EXISTS (SELECT 1 FROM visit v WHERE v.subjid = t.subjid AND v.visit = t.visit);


-- ======================================================================
-- DIALYSIS SESSIONS
-- ======================================================================
-- @check  HD-01
-- @form   Dialysis session
-- @route  CRC
-- @status RETIRED
-- @key    subjid, visit
-- @msg    Session start {sttm} and end {entm} on {hddt} do not run in order. Please check both times.
-- Retired in 1.0: HD-02 now finds every one of these on a day shift, and overnight runs are meant to end after midnight.
SELECT subjid, visit, hddt, sttm, entm
FROM hd
WHERE entm <= sttm;

-- @check  HD-02
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Session on {hddt} works out at {dur_min} minutes ({sttm} to {entm}), outside the range for shift {shift}. Please check the start and end times.
-- 1.0: Day shift 2 to 6 hours, nocturnal (shift N) 6 to 10 hours. A day session that ends at or before its start is always a finding.
SELECT subjid, visit, hddt, sttm, entm, dur_min, shift
FROM v_hd
WHERE (shift = 'N' AND dur_min NOT BETWEEN 360 AND 600)
   OR (shift <> 'N' AND (dur_min NOT BETWEEN 120 AND 360 OR entm <= sttm));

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
-- @status RETIRED
-- @key    subjid, visit
-- @msg    Post-dialysis BUN {bunpost} is not lower than pre-dialysis BUN {bunpre}. Please check both results.
-- Retired in 1.0: HD-08 finds every one of these. A post-dialysis BUN that is not lower gives a urea reduction of 0% or less.
SELECT subjid, visit, bunpre, bunpost
FROM hd
WHERE bunpost >= bunpre;

-- @check  HD-08
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    BUN {bunpre} before and {bunpost} after gives a urea reduction of {urr}%. Please check both results.
-- 1.0: Also takes over from HD-07.
SELECT subjid, visit, bunpre, bunpost, ROUND(100.0 * (bunpre - bunpost) / bunpre) AS urr
FROM hd
WHERE 100.0 * (bunpre - bunpost) / bunpre NOT BETWEEN 50 AND 90 OR bunpost >= bunpre;

-- @check  HD-09
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Recorded Kt/V is {ktv} and the values on the form give {calc}. Please check the Kt/V, BUNs, post-dialysis weight, fluid removed and session times.
-- 1.0: Daugirdas second generation: -ln(R - 0.008 t) + (4 - 3.5 R) UF/W, with R = post/pre BUN, t in hours, UF in L, W = post weight in kg.
-- Only Kt/V worked out from the BUNs (method 1); a machine clearance value (method 2) is not comparable.
-- Left out while a day session ends at or before its start: HD-02 asks about the times, and this check looks again once they are fixed.
SELECT subjid, visit, ktv, ROUND(calc, 2) AS calc
FROM (SELECT subjid, visit, ktv,
             -ln(1.0*bunpost/bunpre - 0.008*dur_min/60.0)
             + (4 - 3.5*bunpost/bunpre) * (uf_ml/1000.0)/postwt AS calc
      FROM v_hd
      WHERE ktvmeth = 1 AND NOT (shift <> 'N' AND entm <= sttm))
WHERE ABS(ktv - calc) > 0.10;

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
-- @status RETIRED
-- @key    subjid, visit, lbdt
-- @msg    Hemoglobin of {orres} on {lbdt} may be in g/L. Please check the unit.
-- Retired in 1.0: LB-01 finds every one of these and already asks for the unit to be checked.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'HGB' AND val > 25;

-- @check  LB-03
-- @form   Lab
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Ferritin of {orres} ng/mL on {lbdt} is outside the plausible range. Please check the result.
-- 1.0: Shows ferritin, so it goes to the unblinded desk.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'FERR' AND val NOT BETWEEN 5 AND 3000;

-- @check  LB-04
-- @form   Lab
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    TSAT of {tsat}% on {lbdt} does not agree with iron {iron} and TIBC {tibc}. Please check the three results.
-- 1.0: Shows TSAT, iron and TIBC, so it goes to the unblinded desk.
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
-- @msg    The lab panel for visit {visit} has a result for {n} of 6 tests. Please check whether all six were drawn.
-- 1.0: Scheduled visits from week 4, and the screening panel of every randomized participant (entry criteria cannot be judged without it).
-- Counts only tests with a usable result. Visits get 14 days: results take two working days and the lab file is loaded weekly.
SELECT v.subjid, v.visit, COUNT(DISTINCT l.testcd) AS n
FROM (SELECT subjid, visit FROM visit
      WHERE done = 'Y' AND visit GLOB 'W[0-9]*' AND visit <> 'W0' AND visdt <= date(:asof, '-14 days')
      UNION ALL
      SELECT subjid, 'SCR' FROM v_rand1) v
LEFT JOIN v_labn l ON l.subjid = v.subjid AND l.visit = v.visit AND l.val IS NOT NULL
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
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, visit, lbdt
-- @msg    Ferritin of {orres} ng/mL on {lbdt} is above 1,000. For safety review.
-- 1.0: Shows ferritin. Protocol 6.5 gives this review to the research pharmacist; the medical monitor is blinded.
SELECT subjid, visit, lbdt, orres
FROM v_labn
WHERE testcd = 'FERR' AND val > 1000;


-- ======================================================================
-- STUDY DOSES
-- ======================================================================
-- @check  DS-01
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    Dose {doseno} was given {dosdt}. The latest results reported before that day were ferritin {ferr} ng/mL and TSAT {tsat}%. The hold limits in use at the clinic were {lim}. Please check the dose record against the results used.
-- 1.0: Hold rule, protocol 6.3. Uses the latest ferritin and the latest TSAT reported on a day before the dose, and the limits of the
-- version in use at the clinic on the day of the dose: 1.0 = ferritin above 800 or TSAT above 45; 2.0 = ferritin above 700 or TSAT 40 or higher.
SELECT subjid, doseno, dosdt, ferr, tsat,
       CASE WHEN v2 THEN 'ferritin above 700 or TSAT 40% or higher' ELSE 'ferritin above 800 or TSAT above 45%' END AS lim
FROM (SELECT d.subjid, d.doseno, d.dosdt, COALESCE(d.dosdt >= c.v2dt, 0) AS v2,
        (SELECT x.orres FROM v_labn x WHERE x.subjid = d.subjid AND x.testcd = 'FERR' AND x.val IS NOT NULL AND x.rptdt < d.dosdt
         ORDER BY x.rptdt DESC, x.lbdt DESC, x.val DESC LIMIT 1) AS ferr,
        (SELECT x.val   FROM v_labn x WHERE x.subjid = d.subjid AND x.testcd = 'FERR' AND x.val IS NOT NULL AND x.rptdt < d.dosdt
         ORDER BY x.rptdt DESC, x.lbdt DESC, x.val DESC LIMIT 1) AS fval,
        (SELECT x.orres FROM v_labn x WHERE x.subjid = d.subjid AND x.testcd = 'TSAT' AND x.val IS NOT NULL AND x.rptdt < d.dosdt
         ORDER BY x.rptdt DESC, x.lbdt DESC, x.val DESC LIMIT 1) AS tsat,
        (SELECT x.val   FROM v_labn x WHERE x.subjid = d.subjid AND x.testcd = 'TSAT' AND x.val IS NOT NULL AND x.rptdt < d.dosdt
         ORDER BY x.rptdt DESC, x.lbdt DESC, x.val DESC LIMIT 1) AS tval
      FROM dose d
      JOIN subj s ON s.subjid = d.subjid
      JOIN v_clinic c ON c.siteid = s.siteid
      WHERE d.given = 'Y')
WHERE (v2 = 1 AND (fval > 700 OR tval >= 40))
   OR (v2 = 0 AND (fval > 800 OR tval > 45));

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
-- 1.0: In a holiday week the dialysis days are the holiday runs.
SELECT d.subjid, d.doseno, d.dosdt, s.sched
FROM dose d
JOIN subj s ON s.subjid = d.subjid
LEFT JOIN v_holiday h ON d.dosdt BETWEEN h.d1 AND h.d2
WHERE INSTR(CASE WHEN h.d1 IS NULL THEN CASE s.sched WHEN 'MWF' THEN '135' ELSE '246' END
                 ELSE CASE s.sched WHEN 'MWF' THEN '025' ELSE '136' END END, strftime('%w', d.dosdt)) = 0;

-- @check  DS-08
-- @form   Study dose
-- @route  UBN
-- @status ACTIVE
-- @key    subjid, doseno
-- @msg    There is no record for dose {doseno}, due about {due}. Please enter the dose record, given or not given. If it was entered under another participant ID, please correct the ID.
-- New in 1.0. Protocol 9.2 item 5. Due date is 14 days per dose from the last dose on record before it (dose 1: randomization).
-- Opens when the 3 days' leeway has passed. Stops at dose 12, at 24 weeks and at end of study.
SELECT t.subjid, t.doseno, t.due
FROM (SELECT r.subjid, r.randdt, k.n AS doseno,
             COALESCE((SELECT date(p.dosdt, '+' || (14*(k.n - p.doseno)) || ' days') FROM dose p
                       WHERE p.subjid = r.subjid AND p.doseno < k.n AND p.dosdt IS NOT NULL
                       ORDER BY p.doseno DESC, p.dosdt DESC LIMIT 1),
                      date(r.randdt, '+' || (14*(k.n - 1)) || ' days')) AS due
      FROM v_rand1 r
      JOIN v_num k ON k.n BETWEEN 1 AND 12) t
LEFT JOIN eos e ON e.subjid = t.subjid
WHERE date(t.due, '+3 days') < :asof
  AND t.due < date(t.randdt, '+168 days')
  AND (e.eosdt IS NULL OR t.due <= e.eosdt)
  AND NOT EXISTS (SELECT 1 FROM dose d WHERE d.subjid = t.subjid AND d.doseno = t.doseno);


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
-- @msg    Week {weekno}: product {prod}, dose {dose}, unit {unit}, no-ESA box {noneyn}. These do not fit each other, or the dose is outside the usual weekly range for the product. Please check them against source.
-- 1.0: Product, dose and unit have to fit each other, for all three products. Epoetin range as in the specification.
-- Darbepoetin 10 to 300 mcg and methoxy PEG-epoetin 30 to 360 mcg are working limits, to be confirmed by the medical monitor.
SELECT subjid, weekno, prod, dose, unit, noneyn
FROM esa
WHERE dose IS NOT NULL
  AND (noneyn = 'Y'
       OR NOT COALESCE((prod = 'EPO'   AND unit = 'U'   AND dose BETWEEN 500 AND 60000)
                    OR (prod = 'DARBE' AND unit = 'MCG' AND dose BETWEEN 10 AND 300)
                    OR (prod = 'MIRC'  AND unit = 'MCG' AND dose BETWEEN 30 AND 360), 0));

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

-- @check  ES-04
-- @form   ESA weekly
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, weekno
-- @msg    There is no ESA record for week {weekno} ({wkstart} to {wkend}). Please enter the dose or mark the week as no ESA given.
-- New in 1.0. Protocol 9.2 item 4. Opens when the clinic's seven days to enter the week have passed (protocol 5.5).
-- Expects every full week up to end of study, and for a participant who completed, the week they finished in as well.
SELECT t.subjid, t.weekno, t.wkstart, t.wkend
FROM (SELECT r.subjid, k.n AS weekno, date(r.randdt, '+' || (7*k.n - 7) || ' days') AS wkstart,
             date(r.randdt, '+' || (7*k.n - 1) || ' days') AS wkend
      FROM v_rand1 r
      JOIN v_num k ON k.n BETWEEN 1 AND 24) t
LEFT JOIN eos e ON e.subjid = t.subjid
WHERE date(t.wkend, '+7 days') < :asof
  AND (e.eosdt IS NULL OR t.wkend <= e.eosdt OR (e.reason = 'COMPLETED' AND t.wkstart <= e.eosdt))
  AND NOT EXISTS (SELECT 1 FROM esa x WHERE x.subjid = t.subjid AND x.weekno = t.weekno);


-- ======================================================================
-- ADVERSE EVENTS
-- ======================================================================
-- @check  AE-01
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: end date {endt} is before start date {stdt}. Please check both dates.
-- 1.0: With UN in a date, compares the latest the end could be with the earliest the start could be.
SELECT subjid, aeno, term, stdt, endt
FROM ae
WHERE CASE WHEN SUBSTR(endt,6,2) = 'UN' THEN SUBSTR(endt,1,4) || '-12-31'
           WHEN SUBSTR(endt,9,2) = 'UN' THEN SUBSTR(endt,1,7) || '-31' ELSE endt END
    < CASE WHEN SUBSTR(stdt,6,2) = 'UN' THEN SUBSTR(stdt,1,4) || '-01-01'
           WHEN SUBSTR(stdt,9,2) = 'UN' THEN SUBSTR(stdt,1,7) || '-01' ELSE stdt END;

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
-- @msg    {term}: admitted to hospital is Yes and serious is {ser}. Please check both answers. If the event is serious, an SAE report is due within 24 hours.
-- 1.0: Same test as 0.9. The text no longer tells the clinic what to answer.
SELECT subjid, aeno, term, ser
FROM ae
WHERE hosp = 'Y' AND COALESCE(ser,'N') <> 'Y';

-- @check  AE-05
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, aeno
-- @msg    {term}: clinic aware {awaredtm} (clinic clock), report received {rptdtm} (Central). The report is due within 24 hours. Please check the times and explain any delay.
-- 1.0: 24 hours by the clock, with the aware time moved to Central. Also finds a report never received and a blank aware time.
SELECT a.subjid, a.aeno, a.term, a.awaredtm, a.rptdtm
FROM ae a
JOIN subj s ON s.subjid = a.subjid
JOIN v_clinic c ON c.siteid = s.siteid
WHERE a.ser = 'Y'
  AND (a.awaredtm IS NULL
       OR strftime('%s', COALESCE(a.rptdtm, :asof)) - strftime('%s', a.awaredtm, c.to_ctl) > 86400);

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

-- @check  AE-09
-- @form   Adverse event
-- @route  CRC
-- @status ACTIVE
-- @key    subjid
-- @msg    End of study records a death on {died}, and there is no serious adverse event with a fatal outcome. Every death is reported as one. Please check both forms.
-- New in 1.0. Protocol 7.3 and 9.2 item 6. AE-06 looks the other way, from the event to the end-of-study form.
SELECT e.subjid, COALESCE(e.dthdt, e.eosdt) AS died
FROM eos e
WHERE (e.reason = 'DEATH' OR e.dthdt IS NOT NULL)
  AND NOT EXISTS (SELECT 1 FROM ae a WHERE a.subjid = e.subjid AND a.outc = 'FATAL' AND a.ser = 'Y');


-- ======================================================================
-- MEDICATIONS
-- ======================================================================
-- @check  CM-01
-- @form   Medications
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, cmno
-- @msg    {cmtrt} is listed from {stdt} to {stop}, and randomization was {randdt}. No iron from outside the study is allowed from randomization to end of study. Please check the medication and dates.
-- 1.0: Iron products by generic and brand name, taken on any day from randomization to end of study, including one started earlier and not stopped.
-- Sucroferric oxyhydroxide (Velphoro) is allowed. Medications are not coded: add new product names to the list as they turn up.
SELECT c.subjid, c.cmno, c.cmtrt, c.stdt, COALESCE(c.endt, 'no stop date') AS stop, r.randdt
FROM (SELECT cm.*, ' ' || REPLACE(REPLACE(REPLACE(REPLACE(LOWER(cmtrt),'-',' '),'(',' '),')',' '),',',' ') || ' ' AS nm FROM cm) c
JOIN v_rand1 r ON r.subjid = c.subjid
LEFT JOIN eos e ON e.subjid = c.subjid
WHERE COALESCE(c.endt, '9999') >= r.randdt
  AND (e.eosdt IS NULL OR c.stdt IS NULL OR c.stdt <= e.eosdt)
  AND c.nm NOT LIKE '%sucroferric%' AND c.nm NOT LIKE '%velphoro%'
  AND (c.nm LIKE '% iron %' OR c.nm LIKE '% fe %' OR c.nm LIKE '%ferr%' OR c.nm LIKE '%ferumoxytol%' OR c.nm LIKE '%feraheme%'
    OR c.nm LIKE '%venofer%' OR c.nm LIKE '%injectafer%' OR c.nm LIKE '%infed %' OR c.nm LIKE '%dexferrum%' OR c.nm LIKE '%triferic%'
    OR c.nm LIKE '%auryxia%' OR c.nm LIKE '%accrufer%' OR c.nm LIKE '%feosol%' OR c.nm LIKE '%fer in sol%' OR c.nm LIKE '%niferex%'
    OR c.nm LIKE '%hemocyte%' OR c.nm LIKE '%icar %' OR c.nm LIKE '%fergon%' OR c.nm LIKE '%monofer%');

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


-- ======================================================================
-- TRANSFUSIONS
-- ======================================================================
-- @check  TX-01
-- @form   Dialysis session
-- @route  CRC
-- @status ACTIVE
-- @key    subjid, visit
-- @msg    Visit {visit} on {hddt}: red cells transfused since the last visit is {txsince}, and there is no transfusion record from {since} to {hddt}. Please check both forms.
-- New in 1.0. Protocol 9.2 item 7. The record has to fall between the previous session and this one; an older transfusion does not count.
-- A blank answer is also a finding.
SELECT h.subjid, h.visit, h.hddt, h.txsince, h.since
FROM (SELECT x.*, (SELECT MAX(p.hddt) FROM hd p WHERE p.subjid = x.subjid AND p.hddt < x.hddt) AS since FROM hd x) h
WHERE COALESCE(h.txsince, 'Y') = 'Y'
  AND NOT EXISTS (SELECT 1 FROM tx t WHERE t.subjid = h.subjid AND t.txdt <= h.hddt AND t.txdt >= COALESCE(h.since, '0000'));


-- ======================================================================
-- BLINDING
-- ======================================================================
-- @check  BL-01
-- @form   Free text
-- @route  UDM
-- @status ACTIVE
-- @key    subjid, src, rec
-- @msg    {src} {rec} has text that may give away a masked iron result or a held dose: {txt}. Coordinators can see this form. Please review.
-- New in 1.0. Protocol 8 and 9.2 item 10. Reads the free-text fields on forms that blinded staff can see. UDM only.
SELECT subjid, src, rec, txt
FROM (SELECT v.subjid, 'Visit' AS src, v.visit AS rec, v.ndreas AS txt FROM visit v
      UNION ALL SELECT subjid, 'Adverse event', aeno, term FROM ae
      UNION ALL SELECT subjid, 'Medication', cmno, cmtrt FROM cm
      UNION ALL SELECT subjid, 'Medication indication', cmno, indic FROM cm
      UNION ALL SELECT subjid, 'Transfusion', txdt, reason FROM tx
      UNION ALL SELECT subjid, 'End of study', eosdt, reason FROM eos)
WHERE subjid IN (SELECT subjid FROM v_rand1)
  AND (txt LIKE '%ferritin%' OR txt LIKE '%tsat%' OR txt LIKE '%tibc%' OR txt LIKE '%transferrin%' OR txt LIKE '%iron sat%'
    OR txt LIKE '%iron level%' OR txt LIKE '%low iron%' OR txt LIKE '%high iron%' OR txt LIKE '%iron overload%'
    OR txt LIKE '%iron hold%' OR txt LIKE '%hold rule%' OR txt LIKE '%dose%held%' OR txt LIKE '%held%dose%'
    OR txt LIKE '%dose%on hold%' OR txt LIKE '%hold%dose%');
