/* ---------------------------------------------------------------
   ARQ-0217   Recalled implant - patients to contact
   Version    1.3
   Client     Harborcreek Orthopaedic Hospital (HOH)
   Source     HOH JRX extract (SQLite)
   Written    2017-02-13  A. Warren
   Changed    2017-02-20  A. Warren   1.1 drop deceased
              2017-03-06  A. Warren   1.2 drop revised hips
              2019-03-04  K. Padilla  1.3 Corvane added 4 lots
   Purpose    One row per living patient with a Strand femoral head from
              a lot in Corvane recall RA-2017-02 and no later hip revision.
   --------------------------------------------------------------- */
WITH recall_lot(lot_no) AS (VALUES
    ('C101775'), ('C145248'), ('C165425'), ('C194752'), ('C207229'), ('C227045'),
    ('C269433'), ('C282461'), ('C292044'), ('C295345'), ('C312651'), ('C325969'),
    ('C338608'), ('C357915'), ('C431515'), ('C436148'), ('C439530'), ('C441716'),
    ('C467214'), ('C493423'), ('C515523'), ('C544287'), ('C576547'), ('C601177'),
    ('C617771'), ('C619072'), ('C694387'), ('C694621'), ('C721069'), ('C725250'),
    ('C731677'), ('C731885'), ('C746495'), ('C757089'), ('C811308'), ('C912815'),
    ('C925816'), ('C936893'), ('C950938'), ('C964586'), ('C965711')
),
idx AS (
  SELECT   l.mrn, MIN(l.surg_dt) AS implant_dt, MIN(l.lot_no) AS lot_no
  FROM     implant_log l
  WHERE    l.mfr = 'CORVANE'
    AND    l.lot_no IN (SELECT lot_no FROM recall_lot)
  GROUP BY l.mrn
)
SELECT   p.mrn, p.last_name, p.first_name, p.dob, p.addr1, p.city, p.state,
         p.zip, p.phone, i.implant_dt, i.lot_no
FROM     idx i
JOIN     patient p ON p.mrn = i.mrn
WHERE    p.death_dt IS NULL
  AND    p.mrn NOT IN (
           SELECT c.mrn
           FROM   prof_charge c
           WHERE  c.mrn = i.mrn
             AND  c.cpt IN ('27132','27134','27137','27138','27090','27091')
             AND  c.dos > i.implant_dt)
ORDER BY p.last_name, p.first_name;
