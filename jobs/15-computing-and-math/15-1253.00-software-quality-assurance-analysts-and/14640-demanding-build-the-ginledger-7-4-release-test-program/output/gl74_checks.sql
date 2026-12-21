-- ======================================================================
-- gl74_checks.sql    GinLedger 7.4 checks on an upgraded gin file
--
-- RUN
--   sqlite3 -readonly upgraded.db "ATTACH 'copy_73.db' AS old" ".read gl74_checks.sql"
--
--   upgraded.db   the gin file after the 7.4 upgrade
--   copy_73.db    the 7.3 copy the installer took just before that upgrade.
--                 On Saturday use Saturday's copy, not the one from 12 January.
--
-- READ
--   Nothing printed = nothing wrong.
--   First one line per failing check with its count (marked ==), then one
--   line per item:  check | item | what | expected | found
--   A line starting "Error" or "Parse error" is also a failure: a table or
--   column that 7.4 should have is missing.
--
--   Before Settlements > Recalculate, one check is right and expected (its
--   == line and its detail):
--     F0 | 24 open settlements | still on 7.3 amounts ...
--   (On the 12 January file. 24, not 26: S25-0217 and S25-0253 come to the
--   same amounts under both sets of rules.) After Recalculate it must be gone.
--
-- WHAT IT COMPARES
--   Settlements POSTED or VOID in the 7.3 copy: every amount must be the
--   7.3 amount to the cent. They are never held against Revision F, and 7.3
--   payees that add to a cent more than the net are left alone.
--   All others: worked out here from loads, bales, rates and shares under
--   QRS-SR-01 Revision F, in whole numbers, half cents away from zero.
--   Rates, limits and shares are read from the file, not typed in here.
--
-- LIMITS
--   Writes only TEMP tables. Nothing in either gin file is changed.
--   Report views are assumed to keep their 7.3 column names, in dollars.
--   After an operator's settlement is voided, a later one already posted at
--   7.4 can show up here, because its season-to-date bales are counted again.
--   After a split is changed on an account, D1 lists that account; that is
--   the change itself, not a fault.
--   Needs SQLite 3.25 or later.
-- ======================================================================

DROP TABLE IF EXISTS temp.finding;
CREATE TEMP TABLE finding (chk TEXT, item TEXT, what TEXT, expected TEXT, found TEXT);

-- ---------------------------------------------------------------- helpers
-- 7.3 dates, M/D/YYYY with or without leading zeros, as YYYY-MM-DD
DROP TABLE IF EXISTS temp.old_date;
CREATE TEMP TABLE old_date (tbl TEXT, k TEXT, raw TEXT, iso TEXT, PRIMARY KEY (tbl, k));
INSERT INTO temp.old_date
WITH d(tbl, k, raw) AS (
  SELECT 'load.delivered_on', CAST(load_no AS TEXT), delivered_on FROM old.load
  UNION ALL SELECT 'bale.ginned_on', bale_no, ginned_on FROM old.bale WHERE ginned_on IS NOT NULL
  UNION ALL SELECT 'settlement.settled_on', settlement_no, settled_on FROM old.settlement
  UNION ALL SELECT 'rate.effective_from', rate_code||' '||effective_from, effective_from FROM old.rate
  UNION ALL SELECT 'settlement_payee.paid_on', settlement_no||' '||role, paid_on FROM old.settlement_payee WHERE paid_on IS NOT NULL),
p AS (SELECT *, instr(raw,'/') AS a, instr(substr(raw,instr(raw,'/')+1),'/') AS b FROM d)
SELECT tbl, k, raw, printf('%04d-%02d-%02d',
         CAST(substr(raw,a+b+1) AS INTEGER), CAST(substr(raw,1,a-1) AS INTEGER), CAST(substr(raw,a+1,b-1) AS INTEGER))
  FROM p;

-- Loads, with the true delivery date and the moisture on the ticket in tenths
DROP TABLE IF EXISTS temp.ld;
CREATE TEMP TABLE ld AS
SELECT l.load_no, l.account_no, l.settlement_no, l.seedcotton_lb, COALESCE(l.seed_lb,0) AS seed_lb,
       COALESCE(o.iso, l.delivered_on) AS delivered,
       (CAST(ROUND(l.moisture*100) AS INTEGER)+5)/10 AS ticket_tenths
  FROM main.load l LEFT JOIN temp.old_date o ON o.tbl='load.delivered_on' AND o.k=CAST(l.load_no AS TEXT);

-- Rates in cents (or tenths, for percent and miles), dates made good
DROP TABLE IF EXISTS temp.rt;
CREATE TEMP TABLE rt AS
SELECT r.rate_code, COALESCE(o.iso, r.effective_from) AS eff,
       CAST(ROUND(r.amount*100) AS INTEGER) AS c, CAST(ROUND(r.amount*10) AS INTEGER) AS t, CAST(ROUND(r.amount) AS INTEGER) AS n
  FROM main.rate r
  LEFT JOIN temp.old_date o ON o.tbl='rate.effective_from' AND o.iso=
       CASE WHEN r.effective_from GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' THEN r.effective_from END
       AND o.k LIKE r.rate_code||' %'
 UNION
SELECT r.rate_code, o.iso, CAST(ROUND(r.amount*100) AS INTEGER), CAST(ROUND(r.amount*10) AS INTEGER), CAST(ROUND(r.amount) AS INTEGER)
  FROM old.rate r JOIN temp.old_date o ON o.tbl='rate.effective_from' AND o.k=r.rate_code||' '||r.effective_from
 WHERE NOT EXISTS (SELECT 1 FROM main.rate m WHERE m.rate_code=r.rate_code AND m.effective_from=o.iso);

-- Landlord share per account in basis points: the share table, or the 7.3 percent if that row is unusable
DROP TABLE IF EXISTS temp.sh;
CREATE TEMP TABLE sh AS
SELECT a.account_no, a.operator_id,
       COALESCE((SELECT x.party_id FROM main.account_share x WHERE x.account_no=a.account_no AND x.role='LANDLORD'), a.landlord_id) AS landlord_id,
       COALESCE((SELECT x.share_bp FROM main.account_share x WHERE x.account_no=a.account_no AND x.role='LANDLORD'),
                (SELECT 10000-x.share_bp FROM main.account_share x WHERE x.account_no=a.account_no AND x.role='OPERATOR'),
                CAST(ROUND(a.landlord_pct*100) AS INTEGER), 0) AS ll_bp
  FROM main.account a;

-- Closed in 7.3 = amounts are frozen
DROP TABLE IF EXISTS temp.frozen;
CREATE TEMP TABLE frozen AS SELECT settlement_no FROM old.settlement WHERE status IN ('POSTED','VOID');

-- ------------------------------------------------------ A. file and version
INSERT INTO finding
SELECT 'A1 version stamp', 'app_meta', 'schema_version', '7.4', COALESCE((SELECT value FROM main.app_meta WHERE key='schema_version'),'missing')
 WHERE COALESCE((SELECT value FROM main.app_meta WHERE key='schema_version'),'') <> '7.4';

INSERT INTO finding SELECT 'A2 row lost in upgrade','load '||load_no,'','present','missing' FROM old.load WHERE load_no NOT IN (SELECT load_no FROM main.load);
INSERT INTO finding SELECT 'A2 row lost in upgrade','bale '||bale_no,'','present','missing' FROM old.bale WHERE bale_no NOT IN (SELECT bale_no FROM main.bale);
INSERT INTO finding SELECT 'A2 row lost in upgrade','party '||party_id,'','present','missing' FROM old.party WHERE party_id NOT IN (SELECT party_id FROM main.party);
INSERT INTO finding SELECT 'A2 row lost in upgrade','account '||account_no,'','present','missing' FROM old.account WHERE account_no NOT IN (SELECT account_no FROM main.account);
INSERT INTO finding SELECT 'A2 row lost in upgrade','user '||user_id,'','present','missing' FROM old.app_user WHERE user_id NOT IN (SELECT user_id FROM main.app_user);
INSERT INTO finding SELECT 'A2 row lost in upgrade','check '||check_no,'','present','missing' FROM old.check_register WHERE check_no NOT IN (SELECT check_no FROM main.check_register);
INSERT INTO finding SELECT 'A2 row lost in upgrade','settlement '||settlement_no,'','present','missing' FROM old.settlement WHERE settlement_no NOT IN (SELECT settlement_no FROM main.settlement);
INSERT INTO finding SELECT 'A2 row lost in upgrade','payee '||settlement_no||' '||role,'','present','missing' FROM old.settlement_payee o
 WHERE NOT EXISTS (SELECT 1 FROM main.settlement_payee n WHERE n.settlement_no=o.settlement_no AND n.role=o.role);
INSERT INTO finding SELECT 'A2 row lost in upgrade','rates '||rate_code,'','at least '||COUNT(*)||' rows',(SELECT COUNT(*) FROM main.rate n WHERE n.rate_code=o.rate_code)||' rows'
  FROM old.rate o GROUP BY rate_code HAVING (SELECT COUNT(*) FROM main.rate n WHERE n.rate_code=o.rate_code) < COUNT(*);

INSERT INTO finding SELECT 'A3 value changed that should not','load '||o.load_no,'account, weights, moisture or source',
       printf('%s %s lb %s%% seed %s %s',o.account_no,o.seedcotton_lb,o.moisture,o.seed_lb,o.source), printf('%s %s lb %s%% seed %s %s',n.account_no,n.seedcotton_lb,n.moisture,n.seed_lb,n.source)
  FROM old.load o JOIN main.load n USING (load_no)
 WHERE n.account_no IS NOT o.account_no OR n.seedcotton_lb IS NOT o.seedcotton_lb OR n.moisture IS NOT o.moisture OR n.seed_lb IS NOT o.seed_lb OR n.source IS NOT o.source;
INSERT INTO finding SELECT 'A3 value changed that should not','bale '||o.bale_no,'load or net weight',o.load_no||' '||o.net_lb||' lb',n.load_no||' '||n.net_lb||' lb'
  FROM old.bale o JOIN main.bale n USING (bale_no) WHERE n.load_no IS NOT o.load_no OR n.net_lb IS NOT o.net_lb;
INSERT INTO finding SELECT 'A3 value changed that should not','party '||o.party_id,'name, TIN, phone, pay method or bank','as in 7.3 copy','changed'
  FROM old.party o JOIN main.party n USING (party_id)
 WHERE n.name IS NOT o.name OR n.kind IS NOT o.kind OR n.tin IS NOT o.tin OR n.phone IS NOT o.phone OR n.pay_method IS NOT o.pay_method OR n.routing IS NOT o.routing OR n.bank_acct IS NOT o.bank_acct;
INSERT INTO finding SELECT 'A3 value changed that should not','account '||o.account_no,'operator, landlord or miles',printf('%s %s %s',o.operator_id,o.landlord_id,o.miles),printf('%s %s %s',n.operator_id,n.landlord_id,n.miles)
  FROM old.account o JOIN main.account n USING (account_no) WHERE n.operator_id IS NOT o.operator_id OR n.landlord_id IS NOT o.landlord_id OR n.miles IS NOT o.miles;
INSERT INTO finding SELECT 'A3 value changed that should not','user '||o.user_id,'role or active',o.role||' '||o.active,n.role||' '||n.active
  FROM old.app_user o JOIN main.app_user n USING (user_id) WHERE n.role IS NOT o.role OR n.active IS NOT o.active;
INSERT INTO finding SELECT 'A3 value changed that should not','check '||o.check_no,'settlement, party or amount',printf('%s %s %.2f',o.settlement_no,o.party_id,o.amount),printf('%s %s %.2f',n.settlement_no,n.party_id,n.amount)
  FROM old.check_register o JOIN main.check_register n USING (check_no) WHERE n.settlement_no IS NOT o.settlement_no OR n.party_id IS NOT o.party_id OR n.amount IS NOT o.amount;
INSERT INTO finding SELECT 'A3 value changed that should not','settlement '||o.settlement_no,'account, status, bales or lint',printf('%s %s %s %s',o.account_no,o.status,o.bales,o.lint_lb),printf('%s %s %s %s',n.account_no,n.status,n.bales,n.lint_lb)
  FROM old.settlement o JOIN main.settlement n USING (settlement_no)
 WHERE n.account_no IS NOT o.account_no OR n.bales IS NOT o.bales OR n.lint_lb IS NOT o.lint_lb
    OR (o.status='VOID' AND n.status<>'VOID') OR (o.status='POSTED' AND n.status NOT IN ('POSTED','VOID'));
INSERT INTO finding SELECT 'A3 value changed that should not','rate '||m.rate_code||' '||o.iso,'amount',printf('%.2f',r.amount),printf('%.2f',m.amount)
  FROM old.rate r JOIN temp.old_date o ON o.tbl='rate.effective_from' AND o.k=r.rate_code||' '||r.effective_from
  JOIN main.rate m ON m.rate_code=r.rate_code AND m.effective_from=o.iso WHERE m.amount IS NOT r.amount;

-- ---------------------------------------------------------------- B. dates
DROP TABLE IF EXISTS temp.new_date;
CREATE TEMP TABLE new_date AS
  SELECT 'load.delivered_on' AS tbl, CAST(load_no AS TEXT) AS k, 'load '||load_no AS item, delivered_on AS d FROM main.load
  UNION ALL SELECT 'bale.ginned_on', bale_no, 'bale '||bale_no, ginned_on FROM main.bale WHERE ginned_on IS NOT NULL
  UNION ALL SELECT 'settlement.settled_on', settlement_no, settlement_no, settled_on FROM main.settlement
  UNION ALL SELECT 'rate.effective_from', NULL, 'rate '||rate_code, effective_from FROM main.rate
  UNION ALL SELECT 'settlement_payee.paid_on', settlement_no||' '||role, settlement_no||' '||role, paid_on FROM main.settlement_payee WHERE paid_on IS NOT NULL;

-- paid_on is one line: a column that was missed shows up on every row
INSERT INTO finding
SELECT 'B1 date not a real YYYY-MM-DD', n||' of '||(SELECT COUNT(*) FROM temp.new_date WHERE tbl='settlement_payee.paid_on')||' paid dates',
       'settlement_payee.paid_on','YYYY-MM-DD', 'like '||eg
  FROM (SELECT COUNT(*) AS n, MIN(d) AS eg FROM temp.new_date WHERE tbl='settlement_payee.paid_on'
           AND NOT (d GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' AND date(d) IS d)) WHERE n>0;
INSERT INTO finding
SELECT 'B1 date not a real YYYY-MM-DD', n.item, n.tbl, COALESCE(o.iso,'YYYY-MM-DD'), COALESCE(n.d,'empty')
  FROM temp.new_date n LEFT JOIN temp.old_date o ON o.tbl=n.tbl AND o.k=n.k
 WHERE n.tbl<>'settlement_payee.paid_on'
   AND NOT (COALESCE(n.d,'') GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' AND date(n.d) IS n.d);
INSERT INTO finding
SELECT 'B2 date is a different day from 7.3', n.item, n.tbl, o.iso, n.d
  FROM temp.new_date n JOIN temp.old_date o ON o.tbl=n.tbl AND o.k=n.k
 WHERE n.d GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' AND date(n.d) IS n.d AND n.d<>o.iso;
INSERT INTO finding
SELECT 'B2 date is a different day from 7.3', 'rate '||r.rate_code, 'rate.effective_from', o.iso, 'no such row'
  FROM old.rate r JOIN temp.old_date o ON o.tbl='rate.effective_from' AND o.k=r.rate_code||' '||r.effective_from
 WHERE NOT EXISTS (SELECT 1 FROM main.rate m WHERE m.rate_code=r.rate_code AND m.effective_from=o.iso);

-- ------------------------------------- C. closed settlements, to the cent
DROP TABLE IF EXISTS temp.amt;
CREATE TEMP TABLE amt AS      -- all amounts, 7.3 dollars as cents beside 7.4 cents
WITH s AS (
  SELECT n.settlement_no, n.status, o.settlement_no AS was,
         o.gin_charge g0,o.bag_tie b0,o.drying d0,o.hauling h0,o.seed_credit s0,o.net_amount n0,
         n.gin_cents g1,n.bagtie_cents b1,n.drying_cents d1,n.hauling_cents h1,n.seed_cents s1,n.net_cents n1
    FROM main.settlement n LEFT JOIN old.settlement o USING (settlement_no))
            SELECT settlement_no, status, 1 AS seq, 'ginning' AS what, CAST(ROUND(g0*100) AS INTEGER) AS c73, g1 AS c74 FROM s
  UNION ALL SELECT settlement_no, status, 2, 'bagging and ties', CAST(ROUND(b0*100) AS INTEGER), b1 FROM s
  UNION ALL SELECT settlement_no, status, 3, 'drying',           CAST(ROUND(d0*100) AS INTEGER), d1 FROM s
  UNION ALL SELECT settlement_no, status, 4, 'hauling',          CAST(ROUND(h0*100) AS INTEGER), h1 FROM s
  UNION ALL SELECT settlement_no, status, 5, 'seed credit',      CAST(ROUND(s0*100) AS INTEGER), s1 FROM s
  UNION ALL SELECT settlement_no, status, 6, 'net',              CAST(ROUND(n0*100) AS INTEGER), n1 FROM s
  UNION ALL SELECT n.settlement_no, s.status, CASE n.role WHEN 'OPERATOR' THEN 7 ELSE 8 END, 'payee '||n.role,
                   CAST(ROUND(o.amount*100) AS INTEGER), n.amount_cents
              FROM main.settlement_payee n JOIN main.settlement s USING (settlement_no)
              LEFT JOIN old.settlement_payee o ON o.settlement_no=n.settlement_no AND o.role=n.role;
CREATE INDEX temp.ix_amt ON amt(settlement_no);

INSERT INTO finding
SELECT 'C1 posted or void amount moved', settlement_no||' '||status, what, printf('%.2f',c73/100.0), CASE WHEN c74 IS NULL THEN 'empty' ELSE printf('%.2f',c74/100.0) END
  FROM temp.amt WHERE settlement_no IN (SELECT settlement_no FROM temp.frozen) AND c74 IS NOT c73;
INSERT INTO finding
SELECT 'C2 not a whole number of cents', settlement_no||' '||status, what, 'integer', typeof(c74)||' '||COALESCE(c74,'')
  FROM temp.amt WHERE typeof(c74)<>'integer' AND NOT (c74 IS NULL AND settlement_no IN (SELECT settlement_no FROM temp.frozen));
INSERT INTO finding
SELECT 'C3 7.3 dollar amount overwritten on a closed settlement', o.settlement_no, 'old dollar columns', 'as in 7.3 copy', 'changed'
  FROM old.settlement o JOIN main.settlement n USING (settlement_no) JOIN temp.frozen USING (settlement_no)
 WHERE n.gin_charge IS NOT o.gin_charge OR n.bag_tie IS NOT o.bag_tie OR n.drying IS NOT o.drying OR n.hauling IS NOT o.hauling OR n.seed_credit IS NOT o.seed_credit OR n.net_amount IS NOT o.net_amount;
INSERT INTO finding
SELECT 'C4 payee or paid date changed on a closed settlement', o.settlement_no||' '||o.role, 'party, or paid date gone', o.party_id||' '||COALESCE(o.paid_on,'unpaid'), n.party_id||' '||COALESCE(n.paid_on,'unpaid')
  FROM old.settlement_payee o JOIN main.settlement_payee n ON n.settlement_no=o.settlement_no AND n.role=o.role JOIN temp.frozen f ON f.settlement_no=o.settlement_no
 WHERE n.party_id IS NOT o.party_id OR (o.paid_on IS NOT NULL AND n.paid_on IS NULL);

-- ---------------------------------------------------------- D. share table
INSERT INTO finding
SELECT 'D1 share does not match the 7.3 split', 'account '||a.account_no, 'OPERATOR '||a.operator_id,
       CAST(10000-CAST(ROUND(COALESCE(a.landlord_pct,0)*100) AS INTEGER) AS TEXT), COALESCE(x.party_id||' at '||COALESCE(x.share_bp,'empty'),'no row')
  FROM old.account a LEFT JOIN main.account_share x ON x.account_no=a.account_no AND x.role='OPERATOR'
 WHERE x.share_bp IS NOT 10000-CAST(ROUND(COALESCE(a.landlord_pct,0)*100) AS INTEGER) OR x.party_id IS NOT a.operator_id;
INSERT INTO finding
SELECT 'D1 share does not match the 7.3 split', 'account '||a.account_no, 'LANDLORD '||COALESCE(a.landlord_id,'none'),
       CAST(CAST(ROUND(COALESCE(a.landlord_pct,0)*100) AS INTEGER) AS TEXT), COALESCE(x.party_id||' at '||COALESCE(x.share_bp,'empty'),'no row')
  FROM old.account a LEFT JOIN main.account_share x ON x.account_no=a.account_no AND x.role='LANDLORD'
 WHERE COALESCE(x.share_bp,0) <> CAST(ROUND(COALESCE(a.landlord_pct,0)*100) AS INTEGER)
    OR (a.landlord_pct>0 AND x.party_id IS NOT a.landlord_id);
INSERT INTO finding
SELECT 'D2 shares do not add to 10000', 'account '||a.account_no, 'basis points', '10000', COALESCE(SUM(x.share_bp),'empty')
  FROM main.account a LEFT JOIN main.account_share x ON x.account_no=a.account_no GROUP BY a.account_no HAVING SUM(x.share_bp) IS NOT 10000;
INSERT INTO finding
SELECT 'D3 share outside 0 to 10000', 'account '||account_no, role, '0 to 10000', share_bp FROM main.account_share WHERE share_bp<0 OR share_bp>10000;

-- --------------------------------------------------- E. Recalculate flags
INSERT INTO finding
SELECT 'E1 closed settlement flagged for Recalculate', COUNT(*)||' '||status, MIN(settlement_no)||' to '||MAX(settlement_no), '0 flagged', COUNT(*)||' flagged'
  FROM main.settlement WHERE status NOT IN ('DRAFT','HELD') AND recalc_due<>0 GROUP BY status;

-- ------------------------------------- F. open settlements under Revision F
DROP TABLE IF EXISTS temp.live;     -- everything 7.4 is answerable for
CREATE TEMP TABLE live AS
SELECT s.settlement_no, s.status, s.account_no, s.recalc_due, a.operator_id, h.ll_bp, h.landlord_id, CAST(ROUND(a.miles*10) AS INTEGER) AS miles10
  FROM main.settlement s JOIN main.account a USING (account_no) JOIN temp.sh h USING (account_no)
 WHERE s.status<>'VOID' AND s.settlement_no NOT IN (SELECT settlement_no FROM temp.frozen);

DROP TABLE IF EXISTS temp.revf;
CREATE TEMP TABLE revf AS
WITH lim AS (SELECT
       (SELECT n FROM temp.rt WHERE rate_code='VOL_OVER')  AS over,
       (SELECT c FROM temp.rt WHERE rate_code='GIN_STD')   AS std,
       (SELECT c FROM temp.rt WHERE rate_code='GIN_VOL')   AS vol,
       (SELECT c FROM temp.rt WHERE rate_code='BAG_TIE')   AS bag,
       (SELECT c FROM temp.rt WHERE rate_code='DRY')       AS dry,
       (SELECT t FROM temp.rt WHERE rate_code='DRY_AT')    AS dry_at,
       (SELECT t FROM temp.rt WHERE rate_code='HAUL_FREE') AS free10,
       (SELECT c FROM temp.rt WHERE rate_code='HAUL_MILE') AS mile),
prior AS (      -- 2.3: lower number, same operator on any account, not VOID
  SELECT v.settlement_no, COALESCE((SELECT SUM(p.bales) FROM main.settlement p JOIN main.account pa ON pa.account_no=p.account_no
          WHERE pa.operator_id=v.operator_id AND p.status<>'VOID' AND p.settlement_no<v.settlement_no),0) AS std_bales
    FROM temp.live v),
b AS (          -- 2.2: in bale number order
  SELECT v.settlement_no, b.net_lb, pr.std_bales + ROW_NUMBER() OVER (PARTITION BY v.settlement_no ORDER BY b.bale_no) AS nth
    FROM temp.live v JOIN prior pr USING (settlement_no) JOIN temp.ld l ON l.settlement_no=v.settlement_no JOIN main.bale b ON b.load_no=l.load_no),
g AS (          -- 2.4: both rates together, rounded once. lb x cents / 100
  SELECT settlement_no, COUNT(*) AS bales, SUM(net_lb) AS lint,
         (SUM(net_lb * CASE WHEN nth<=over THEN std ELSE vol END)+50)/100 AS gin, COUNT(*)*bag AS bagtie
    FROM b, lim GROUP BY settlement_no),
l AS (          -- 3.2, 3.3 and 4: load by load
  SELECT v.settlement_no,
         SUM(CASE WHEN l.ticket_tenths>=dry_at THEN (l.seedcotton_lb*dry+50)/100 ELSE 0 END) AS drying,
         SUM(CASE WHEN v.miles10>free10 THEN ((v.miles10-free10)*mile+5)/10 ELSE 0 END) AS hauling,
         SUM((l.seed_lb*(SELECT r.c FROM temp.rt r WHERE r.rate_code='SEED' AND r.eff<=l.delivered ORDER BY r.eff DESC LIMIT 1)+1000)/2000) AS seed
    FROM temp.live v JOIN temp.ld l ON l.settlement_no=v.settlement_no, lim GROUP BY v.settlement_no),
n AS (SELECT v.*, COALESCE(g.bales,0) AS bales, COALESCE(g.lint,0) AS lint, COALESCE(g.gin,0) AS gin, COALESCE(g.bagtie,0) AS bagtie,
             l.drying, l.hauling, l.seed, l.seed-COALESCE(g.gin,0)-COALESCE(g.bagtie,0)-l.drying-l.hauling AS net
        FROM temp.live v LEFT JOIN g USING (settlement_no) LEFT JOIN l USING (settlement_no))
SELECT n.*, CASE WHEN net<0 THEN -((-net*ll_bp+5000)/10000) ELSE (net*ll_bp+5000)/10000 END AS landlord FROM n;   -- 5.2

DROP TABLE IF EXISTS temp.want;
CREATE TEMP TABLE want AS
            SELECT settlement_no, 1 AS seq, 'ginning' AS what, gin AS c FROM temp.revf
  UNION ALL SELECT settlement_no, 2, 'bagging and ties', bagtie  FROM temp.revf
  UNION ALL SELECT settlement_no, 3, 'drying',  drying  FROM temp.revf
  UNION ALL SELECT settlement_no, 4, 'hauling', hauling FROM temp.revf
  UNION ALL SELECT settlement_no, 5, 'seed credit', seed FROM temp.revf
  UNION ALL SELECT settlement_no, 6, 'net', net FROM temp.revf
  UNION ALL SELECT settlement_no, 7, 'payee OPERATOR', net-landlord FROM temp.revf
  UNION ALL SELECT settlement_no, 8, 'payee LANDLORD', landlord FROM temp.revf WHERE ll_bp>0;

-- Still waiting for Recalculate: flagged, every amount still the 7.3 one, and not yet right
DROP TABLE IF EXISTS temp.waiting;
CREATE TEMP TABLE waiting AS
SELECT v.settlement_no FROM temp.live v
 WHERE v.status IN ('DRAFT','HELD') AND v.recalc_due=1
   AND NOT EXISTS (SELECT 1 FROM temp.amt a WHERE a.settlement_no=v.settlement_no AND a.c74 IS NOT a.c73);
-- (if the upgrade moved a cent on an open one it is not "waiting": F1 says so below)
INSERT INTO finding
SELECT 'F0 waiting for Recalculate', n||' open settlements', 'still on 7.3 amounts; right before Recalculate, wrong after', '0 waiting', n||' waiting'
  FROM (SELECT COUNT(*) AS n FROM temp.waiting WHERE settlement_no IN
         (SELECT w.settlement_no FROM temp.want w LEFT JOIN temp.amt a ON a.settlement_no=w.settlement_no AND a.what=w.what WHERE a.c74 IS NOT w.c))
 WHERE n>0;

-- flagged and never recalculated, but not the 7.3 amount either: the upgrade changed it
INSERT INTO finding
SELECT 'F1 open amount did not come across to the cent', a.settlement_no||' '||a.status, a.what, printf('%.2f',a.c73/100.0)||' (7.3)', CASE WHEN a.c74 IS NULL THEN 'empty' ELSE printf('%.2f',a.c74/100.0) END
  FROM temp.amt a JOIN temp.live v USING (settlement_no) LEFT JOIN temp.want w ON w.settlement_no=a.settlement_no AND w.what=a.what
 WHERE v.recalc_due=1 AND v.status IN ('DRAFT','HELD') AND a.c73 IS NOT NULL AND a.c74 IS NOT a.c73 AND a.c74 IS NOT w.c AND (a.c74 IS NULL OR abs(a.c74-a.c73)=1);

INSERT INTO finding
SELECT 'F2 not the Revision F amount', w.settlement_no||' '||v.status, w.what, CASE WHEN w.c IS NULL THEN 'cannot be worked out: check load dates and rates' ELSE printf('%.2f',w.c/100.0) END, CASE WHEN a.c74 IS NULL THEN 'empty or no row' ELSE printf('%.2f',a.c74/100.0) END
  FROM temp.want w JOIN temp.live v USING (settlement_no) LEFT JOIN temp.amt a ON a.settlement_no=w.settlement_no AND a.what=w.what
 WHERE (a.c74 IS NOT w.c OR w.c IS NULL)
   AND w.settlement_no NOT IN (SELECT settlement_no FROM temp.waiting)
   AND NOT (v.recalc_due=1 AND v.status IN ('DRAFT','HELD')          -- flagged, only the upgrade has touched it: F1 covers it
            AND NOT EXISTS (SELECT 1 FROM temp.amt z WHERE z.settlement_no=w.settlement_no AND (z.c74 IS NULL OR z.c73 IS NULL OR abs(z.c74-z.c73)>1)));

INSERT INTO finding
SELECT 'F3 bales or lint on the settlement do not match its loads', f.settlement_no, 'bales, lint lb', f.bales||', '||f.lint, s.bales||', '||s.lint_lb
  FROM temp.revf f JOIN main.settlement s USING (settlement_no) WHERE COALESCE(s.bales,0)<>f.bales OR COALESCE(s.lint_lb,0)<>f.lint;
INSERT INTO finding
SELECT 'F4 wrong payee on the settlement', y.settlement_no||' '||y.role, 'party', CASE y.role WHEN 'OPERATOR' THEN v.operator_id ELSE COALESCE(v.landlord_id,'none') END, y.party_id
  FROM main.settlement_payee y JOIN temp.live v USING (settlement_no)
 WHERE y.party_id IS NOT CASE y.role WHEN 'OPERATOR' THEN v.operator_id ELSE v.landlord_id END OR (y.role='LANDLORD' AND v.ll_bp=0);

-- ------------------------------------------------------------- G. the fixes
INSERT INTO finding
SELECT 'G1 GL-3195 load still tied to a void settlement', 'load '||l.load_no, l.settlement_no, 'no settlement number', l.settlement_no
  FROM main.load l JOIN main.settlement s USING (settlement_no) WHERE s.status='VOID';
INSERT INTO finding
SELECT 'G2 load tied to a settlement that is not there', 'load '||load_no, '', 'a settlement on file', settlement_no
  FROM main.load WHERE settlement_no IS NOT NULL AND settlement_no NOT IN (SELECT settlement_no FROM main.settlement);
INSERT INTO finding
SELECT 'G3 GL-3202 payees do not add up to the net', v.settlement_no||' '||v.status, 'sum of payees', printf('%.2f',s.net_cents/100.0), CASE WHEN SUM(y.amount_cents) IS NULL THEN 'empty' ELSE printf('%.2f',SUM(y.amount_cents)/100.0) END
  FROM temp.live v JOIN main.settlement s USING (settlement_no) LEFT JOIN main.settlement_payee y USING (settlement_no)
 WHERE v.settlement_no NOT IN (SELECT settlement_no FROM temp.waiting)      -- the 7.3 cent is still there until Recalculate
   AND NOT (v.recalc_due=1 AND NOT EXISTS (SELECT 1 FROM temp.amt z WHERE z.settlement_no=v.settlement_no AND (z.c74 IS NULL OR z.c73 IS NULL OR abs(z.c74-z.c73)>1)))
 GROUP BY v.settlement_no HAVING SUM(y.amount_cents) IS NOT s.net_cents;
INSERT INTO finding
SELECT 'G4 GL-3216 check written at or below zero', 'check '||check_no, settlement_no, 'no check', CASE WHEN amount IS NULL THEN 'empty' ELSE printf('%.2f',amount) END
  FROM main.check_register WHERE check_no NOT IN (SELECT check_no FROM old.check_register) AND COALESCE(amount,0)<=0;

-- --------------------------------------------- H. reports and the bank file
INSERT INTO finding          -- weekly receipts, against true delivery dates
WITH w AS (SELECT strftime('%Y-%W',delivered) AS week, COUNT(*) AS n, SUM(seedcotton_lb) AS lb FROM temp.ld GROUP BY 1)
SELECT 'H1 weekly receipts', 'week '||COALESCE(w.week,'(blank)'), 'loads, lb', w.n||', '||w.lb, COALESCE(v.loads||', '||v.seedcotton_lb,'week missing')
  FROM w LEFT JOIN main.v_weekly_receipts v ON v.week IS w.week WHERE v.loads IS NOT w.n OR v.seedcotton_lb IS NOT w.lb
UNION ALL
SELECT 'H1 weekly receipts', 'week '||COALESCE(v.week,'(blank)'), 'loads, lb', 'no such line', v.loads||', '||v.seedcotton_lb
  FROM main.v_weekly_receipts v WHERE NOT EXISTS (SELECT 1 FROM w WHERE w.week IS v.week);

INSERT INTO finding
SELECT 'H2 moisture log', 'load '||l.load_no, 'moisture to one decimal', printf('%d.%d',l.ticket_tenths/10,l.ticket_tenths%10), COALESCE(v.moisture_ticket,'no line')
  FROM temp.ld l LEFT JOIN main.v_moisture_log v ON v.load_no=l.load_no WHERE v.moisture_ticket IS NOT printf('%d.%d',l.ticket_tenths/10,l.ticket_tenths%10);

INSERT INTO finding
SELECT 'H3 bale inventory', 'whole season', 'bales, lb', x.r, v.r
  FROM (SELECT COUNT(*)||', '||SUM(net_lb) AS r FROM main.bale) x, (SELECT COUNT(*)||', '||SUM(net_lb) AS r FROM main.v_bale_inventory) v WHERE v.r IS NOT x.r;

INSERT INTO finding          -- 8.1: the landlord amount on the settlement, not a fresh percentage of the net
SELECT 'H4 landlord statement', y.settlement_no||' '||s.status, 'net, landlord amount', printf('%.2f, %.2f',s.net_cents/100.0,y.amount_cents/100.0),
       CASE WHEN v.net_amount IS NULL OR v.landlord_share IS NULL THEN 'line missing or empty' ELSE printf('%.2f, %.2f',v.net_amount,v.landlord_share) END
  FROM main.settlement_payee y JOIN main.settlement s USING (settlement_no) LEFT JOIN main.v_landlord_statement v ON v.settlement_no=y.settlement_no
 WHERE y.role='LANDLORD' AND s.status<>'VOID' AND y.settlement_no NOT IN (SELECT settlement_no FROM temp.waiting)
   AND (CAST(ROUND(v.net_amount*100) AS INTEGER) IS NOT s.net_cents OR CAST(ROUND(v.landlord_share*100) AS INTEGER) IS NOT y.amount_cents);

INSERT INTO finding          -- payables summary. A posted amount below zero may sit in either column, so that party is held to the total
WITH e AS (SELECT y.party_id, SUM(CASE WHEN s.status='POSTED' THEN y.amount_cents ELSE 0 END) AS pu, SUM(CASE WHEN s.status IN ('DRAFT','HELD') THEN y.amount_cents ELSE 0 END) AS so,
                  MAX(s.status='POSTED' AND y.amount_cents<0) AS neg
             FROM main.settlement_payee y JOIN main.settlement s USING (settlement_no) WHERE y.paid_on IS NULL AND s.status<>'VOID' GROUP BY y.party_id)
SELECT 'H5 payables summary', 'party '||e.party_id, 'posted unpaid, still open', printf('%.2f, %.2f',e.pu/100.0,e.so/100.0), CASE WHEN v.posted_unpaid IS NULL OR v.still_open IS NULL THEN 'line missing or empty' ELSE printf('%.2f, %.2f',v.posted_unpaid,v.still_open) END
  FROM e LEFT JOIN main.v_payables_summary v ON v.party_id=e.party_id
 WHERE CAST(ROUND((v.posted_unpaid+v.still_open)*100) AS INTEGER) IS NOT e.pu+e.so
    OR (e.neg=0 AND CAST(ROUND(v.still_open*100) AS INTEGER) IS NOT e.so);

INSERT INTO finding          -- bank file: what it holds against what it should hold
WITH e AS (SELECT y.settlement_no, y.role, y.amount_cents AS c FROM main.settlement_payee y JOIN main.settlement s USING (settlement_no) JOIN main.party p USING (party_id)
            WHERE s.status='POSTED' AND y.paid_on IS NULL AND p.pay_method='ACH' AND y.amount_cents>0)
SELECT 'H6 bank file', e.settlement_no||' '||e.role, 'amount', printf('%.2f',e.c/100.0), CASE WHEN v.amount IS NULL THEN 'not in the file' ELSE printf('%.2f',v.amount) END
  FROM e LEFT JOIN main.v_ach_batch v ON v.settlement_no=e.settlement_no AND v.role=e.role WHERE CAST(ROUND(v.amount*100) AS INTEGER) IS NOT e.c
UNION ALL
SELECT 'H6 bank file', v.settlement_no||' '||v.role, 'amount', 'not in the file', printf('%.2f',v.amount)
  FROM main.v_ach_batch v WHERE NOT EXISTS (SELECT 1 FROM e WHERE e.settlement_no=v.settlement_no AND e.role=v.role);

INSERT INTO finding          -- patronage base, at the share table
WITH lint AS (SELECT l.account_no, SUM(b.net_lb) AS lb FROM main.bale b JOIN main.load l USING (load_no) GROUP BY l.account_no),
e AS (SELECT party_id, SUM(x) AS base FROM (
        SELECT h.operator_id AS party_id, lint.lb*(10000-h.ll_bp) AS x FROM temp.sh h JOIN lint USING (account_no)
        UNION ALL SELECT h.landlord_id, lint.lb*h.ll_bp FROM temp.sh h JOIN lint USING (account_no) WHERE h.ll_bp>0) GROUP BY party_id),
v AS (SELECT party_id, SUM(base_lb) AS base FROM main.v_patronage_base GROUP BY party_id)
SELECT 'H7 patronage base', 'party '||e.party_id, 'lb', printf('%.2f',e.base/10000.0), CASE WHEN v.base IS NULL THEN 'line missing or empty' ELSE printf('%.2f',v.base) END
  FROM e LEFT JOIN v USING (party_id) WHERE v.base IS NULL OR abs(v.base-e.base/10000.0)>0.006;

-- Reports that still read a column 7.4 no longer writes. They look right today and go wrong at the next change.
INSERT INTO finding
SELECT 'H8 report reads a column 7.4 does not write', name, CASE name WHEN 'v_patronage_base' THEN 'shares' ELSE 'money' END,
       CASE name WHEN 'v_patronage_base' THEN 'account_share' ELSE 'the cents columns' END,
       CASE name WHEN 'v_patronage_base' THEN 'account.landlord_pct' ELSE 'the 7.3 dollar columns' END
  FROM main.sqlite_master
 WHERE type='view' AND ((name='v_patronage_base' AND sql NOT LIKE '%account_share%')
        OR (name IN ('v_ach_batch','v_payables_summary','v_landlord_statement') AND sql NOT LIKE '%\_cents%' ESCAPE '\'));

-- ------------------------------------------------------------------ output
SELECT '== '||chk||': '||COUNT(*)||CASE COUNT(*) WHEN 1 THEN ' line' ELSE ' lines' END FROM temp.finding GROUP BY chk ORDER BY chk;
SELECT substr(chk,1,2)||' | '||item||' | '||what||' | expected '||expected||' | found '||found FROM temp.finding ORDER BY chk, item, what;
