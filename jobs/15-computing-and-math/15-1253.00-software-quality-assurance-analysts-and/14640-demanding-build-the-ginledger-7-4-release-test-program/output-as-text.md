# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## gl74\_checks.sql

[Open the file](output/gl74_checks.sql) · SQL code, 32 KB

```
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
```

## GL74\_note.docx

[Open the file](output/GL74_note.docx) · Word document, 38 KB

To: Heather Warren Copy: Priya Richardson From: QA 12 January 2026

**The program is ready and it fits the time we have. The upgrade script we were given is not ready: if draft 3 arrived unchanged on the 20th, my advice would be no-go.** I ran it on Sandy Bayou's file. It flags all 246 posted settlements to be recalculated, drops a cent on 66 of them, loses the delivery date on 19 loads and empties the operator's share on ten accounts. It also leaves the bank file, landlord statement, payables summary and patronage base on 7.3 figures. The fixes are short and are listed for Elijah in the workbook.

#### What it covers

59 cases: the upgrade and going back to 7.3, the new calculations, the five fixes in the tracker, regression and bad input. All 26 open settlements are worked out to the cent, and the SQL checks hold the posted ones to what the growers were paid. We also rehearse Charlotte's week: the 30 percent split on Monday, patronage on Tuesday, checks and the bank file on Friday.

The 26 come to \$7,204.31, up from \$6,481.69. Fourteen go up, ten go down and two stay the same. **One grower, Rome Road Planting Co. (S25-0272), goes from \$28.17 due to owing \$43.93.** That is right under the new rules, but Charlotte should hear it from us first.

#### What it leaves out

- **At the gin, nothing is posted and no bank file is made.** Growers would get texts, and the bank collects within 15 minutes. Both are tested on the office VM. So the first 7.4 checks on real stock, the first bank file and the first texts will be live ones. On the 30th, one of us should read the check run and bank file against the workbook before they go.

- **Close the season.** It locks the file for good, and 7.4 does not change it. Test it before March.

- **Security, warehouse export, help, screen sizes and the second scale head.** 7.4 does not touch them, and they need nearly three hours.

- **Two clerks saving at once (GL-3210)** gets five tries. It came and went in 7.3, so a pass does not rule it out.

#### What I need before the 20th

[TABLE]

#### Your call on Saturday

At 8:25 we know whether the money is right. If any check fails then, we go back to 7.3 and are done by 9:05. Otherwise I will have everything for you at **10:45**. Going back takes 40 minutes and Charlotte locks up at noon, so I need your answer by **11:15**. I would call no-go for a posted amount that moved, an open amount a cent off, a report or bank file on old figures, or a way back that failed on Thursday.

## GL74\_test\_program.xlsx

[Open the file](output/GL74_test_program.xlsx) · Excel workbook, 58 KB

**Sheet: Run order**

| GinLedger 7.4 test program, Sandy Bayou pilot |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 59 cases in the order to run them. Thursday and Friday on the office VM, Saturday at the gin. The figures are for the Sandy Bayou file of 12 January 2026 under settlement rules Revision F. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One person tests. Minutes are from Kavita's sheet and Hassan's library. Run in order: later cases use what earlier ones leave behind. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SATURDAY, ON THE GIN'S PC: do not post a settlement (growers get a text), do not create a bank file (the bank picks it up within 15 minutes), do not close the season. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Start | End | Min | Where | Kind | Library case | Covers | Case | Data and steps | Expected result | If it is wrong, look for | Result | Seen, bug no. |
| Thu 22 Jan, Office VM. 1:00 pm to 4:30 pm: 210 minutes, 195 planned, 15 spare for retests. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 1:00 pm | 1:10 pm | 10 | Office VM | Setup | RL-095 in part | Baseline | Put the 12 January file on the VM | Put sandybayou\_20260112.db on the VM as the gin file. Keep a second copy as gin73.db. Run query Q1 (sheet Test data) on it. | Version 7.3. 278 settlements: 23 DRAFT, 3 HELD, 246 POSTED, 6 VOID. 1,297 loads, 16,825 bales. Still open \$6,481.71. | Different counts: somebody has used the file. Start again from a clean copy. |   |   |
| 2 | 1:10 pm | 1:20 pm | 10 | Office VM | Upgrade |   | CR-2252, CR-2253, CR-2247 | Run the 7.4 upgrade | Run the installer on the 12 January file. | Ends with no error line. Leaves its own copy of the 7.3 file, the same byte for byte as gin73.db. Version now 7.4. | Any "Error" line from sqlite3. Draft 3 carries on after an error and still stamps 7.4, so read the whole log. |   |   |
| 3 | 1:20 pm | 1:30 pm | 10 | Office VM | Upgrade |   | Rules 1, 7; all CRs | SQL checks, before Recalculate | Take a copy of the upgraded file as gin74.db. Run: sqlite3 -readonly gin74.db "ATTACH 'gin73.db' AS old" ".read gl74\_checks.sql" | Two lines only (a count and its detail), check F0: 24 open settlements still on 7.3 amounts. It is 24 and not 26 because S25-0217 and S25-0253 come to the same figures under both sets of rules. Nothing from checks A to E, G or H. | Draft 3 prints 11 failing checks here. See sheet Script draft 3. |   |   |
| 4 | 1:30 pm | 1:40 pm | 10 | Office VM | Upgrade |   | Rule 1 | Settlements &gt; Recalculate | Run the batch once. Write down how many it says it did. | 26 settlements recalculated, none posted, none void. The three HELD ones (S25-0244, S25-0270, S25-0276) are included and still HELD. | 272 done: posted settlements were flagged too (draft 3, line 57). Stop and report. This alone is a no-go. |   |   |
| 5 | 1:40 pm | 1:50 pm | 10 | Office VM | Upgrade | covers RL-020, 021, 022, 030, 031, 032, 035, 040, 041, 042, 046, 047, 048, 049, 055 | CR-2214, CR-2231, CR-2240, CR-2252; GL-3187, GL-3202; rules 2 to 5, 7 | SQL checks, after Recalculate | Run the same checks again on a fresh copy of the file. Keep that copy: it is the "clean 7.4 copy" Friday starts from. | Nothing printed at all. That means all 26 open settlements match sheet Open 26 to the cent, every charge, net and payee, and all 252 posted and void ones are where 7.3 left them. | Each line names the settlement, the figure expected and the figure found. Sheet Load detail shows the working, load by load. |   |   |
| 6 | 1:50 pm | 1:55 pm | 5 | Office VM | New calculation |   | Rule 8.1 | Open settlements screen | Open the screen. Read all 26 against sheet Open 26. | 26 lines. Net column adds to \$7,204.31. S25-0272 shows -\$43.93. | Adds to \$6,481.69: the screen is still reading the 7.3 dollar columns. |   |   |
| 7 | 1:55 pm | 2:00 pm | 5 | Office VM | New calculation |   | CR-2214, CR-2231, GL-3202; rules 2.2 to 2.4, 5.2, 7 | Settlement that crosses bale 650 | Statement for S25-0248, account 00228, Kinlock Farms. 64 bales; 632 already this season on three farms, so 18 at \$9.75 and 46 at \$9.15. Half and half: the half is exactly \$216.315. | Ginning \$2,943.69, bagging and ties \$288.00, drying \$80.40, hauling \$37.05, seed credit \$3,781.77, net \$432.63. Operator \$216.31, landlord \$216.32. | Ginning \$3,080.12: volume is still counted farm by farm. Both payees \$216.32: GL-3202 is not fixed. |   |   |
| 8 | 2:00 pm | 2:05 pm | 5 | Office VM | Fix |   | GL-3187; rule 3.2 | Drying where the ticket says 12.0 | Statement for S25-0274, account 00440. Load 251083 reads 11.97 on the probe and 12.0 on the ticket. Load 251214 reads 13.03. | Ginning \$1,878.83, bagging and ties \$175.50, drying \$129.92, hauling \$0.00, seed credit \$2,241.76, net \$57.51. Operator \$40.26, landlord \$17.25. Load 251083 carries \$59.28 of the drying. | Drying \$70.64 and net \$116.79: the code compares the raw probe reading, not the ticket figure. The developer note on GL-3187 and its unit test (moisture exactly 12.0) suggest this. |   |   |
| 9 | 2:05 pm | 2:10 pm | 5 | Office VM | New calculation |   | CR-2231, CR-2240, GL-3187 | All volume rate, new seed price, drying at the limit | Statement for S25-0266, account 00205, Holly Ridge Farms II. 1,563 bales before it. All six loads came in November. Load 251150 reads 11.98. | Ginning \$3,598.33, bagging and ties \$360.00, drying \$61.52, hauling \$0.00, seed credit \$4,566.26, net \$546.41. Operator \$409.81, landlord \$136.60. | Net \$607.93: no drying on load 251150. Seed credit \$4,805.19: priced by settlement date. |   |   |
| 10 | 2:10 pm | 2:15 pm | 5 | Office VM | New calculation |   | CR-2240, CR-2253; rule 4 | Seed price by delivery day, handheld load on the day of the change | Statement for S25-0218, account 00382. Three loads in October at \$186.00. Load 250854, from the handheld, dated 11/3/2025, the first day of \$172.00. | Ginning \$2,377.64, bagging and ties \$225.00, drying \$63.92, hauling \$0.00, seed credit \$2,978.06, net \$311.50. Operator \$272.56, landlord \$38.94. | Seed credit \$2,268.56: load 250854 has no price because its date did not convert. |   |   |
| 11 | 2:15 pm | 2:20 pm | 5 | Office VM | Fix | RL-055, new data | GL-3216; rule 5.4 | Open settlement below zero | Statement for S25-0272, account 00403, Rome Road Planting Co. (S25-0246, the one in the tracker, comes out above zero in 7.4 and no longer tests this.) | Ginning \$1,243.81, bagging and ties \$117.00, drying \$61.44, hauling \$0.00, seed credit \$1,378.32, net -\$43.93. Carried on the account as owed to the gin. Amount payable: nothing. | A payable of -\$43.93 or a check for \$0.00. |   |   |
| 12 | 2:20 pm | 2:25 pm | 5 | Office VM | Fix |   | GL-3202; rule 5.2 | Half and half where the halves do not come out even | Statements for S25-0251 (half is exactly \$141.935) and S25-0222, the one in the tracker (now an even \$101.24, so it would pass with the old fault still there). | S25-0251: net \$283.87, operator \$141.93, landlord \$141.94. S25-0222: net \$101.24, operator \$50.62, landlord \$50.62. | S25-0251 at \$141.94 twice. |   |   |
| 13 | 2:25 pm | 2:30 pm | 5 | Office VM | New calculation |   | CR-2247, GL-3187; rule 5.2 | One-third split | Statement for S25-0260, account 00531. Share on file is 33.33 percent. Load 250926 reads 11.96. Load 250821 is from the handheld. | Ginning \$3,878.55, bagging and ties \$364.50, drying \$70.00, hauling \$152.22, seed credit \$4,826.26, net \$360.99. Operator \$240.67, landlord \$120.32. | Net \$430.99: no drying on load 250926. Landlord \$120.33: an exact third was used and not the 33.33 on file. |   |   |
| 14 | 2:30 pm | 2:40 pm | 10 | Office VM | Regression | RL-033 | Rule 1 | Posted settlement does not move | Posted S25-0236, open and read. | Ginning \$2,877.88, net \$484.48, operator \$242.24, landlord \$242.24. Exactly as in 7.3. | Anything else is a no-go. |   |   |
| 15 | 2:40 pm | 2:50 pm | 10 | Office VM | Regression | RL-062, new result | CR-2252; rules 8.1, 8.3 | Payables summary | Whole gin. | Posted unpaid \$2,288.95; still open \$7,204.31. | Still open \$6,481.71: the report reads the 7.3 dollars. |   |   |
| 16 | 2:50 pm | 3:00 pm | 10 | Office VM | Regression | RL-072, new result | CR-2252, CR-2247; rule 8.1 | Landlord statement | Party 1069, Moorhead Switch Land Trust, all accounts. | 29 settlements, landlord share \$4,271.42 in all. S25-0259 \$98.35 and S25-0269 \$52.37. | \$4,271.38: the report works out its own share and comes 4 cents under what was paid (S25-0018, 0158, 0226, 0255). \$4,244.82: it still reads the 7.3 dollars. |   |   |
| 17 | 3:00 pm | 3:10 pm | 10 | Office VM | Regression | RL-071, new result | CR-2253, GL-3174 | Weekly receipts | Whole season. | 12 weeks, 2025-37 to 2025-48, 1,297 loads, 22,056,620 lb. No blank line: the 19 handheld loads are in their weeks. 2025-37 has 17 loads, 2025-44 has 160, 2025-48 has 15. | One blank line holding all 1,297 loads: the report still takes the date apart as MM/DD/YYYY. |   |   |
| 18 | 3:10 pm | 3:25 pm | 15 | Office VM | Regression | RL-081 | CR-2247; rule 8.2 | Patronage base at the shares on file | Parties 1010 and 1069. Run before the next case. | Indian Mound Farms II 55,719.75 lb; Moorhead Switch Land Trust 317,119.15 lb. Same as 7.3. | Anything else: shares or bale weights did not come across. |   |   |
| 19 | 3:25 pm | 3:35 pm | 10 | Office VM | New calculation | RL-045, figures added | CR-2247; rules 1, 8.2 | Charlotte's Monday: change the split on 00266 | Account screen, account 00266, landlord from 25 to 30 percent. Save. Look at S25-0259 and write down whether its payees moved at once. Leave the account at 30. | Saved. Share table shows operator 7000, landlord 3000. No other account changes. | A saved 30 on screen with 2500 still in the share table. |   |   |
| 20 | 3:35 pm | 3:45 pm | 10 | Office VM | Upgrade |   | Rule 1 | Recalculate a second time | Run Settlements &gt; Recalculate again. Then read S25-0259. | S25-0259 net \$393.38, operator \$275.37, landlord \$118.01. Every other settlement is unchanged; the Open settlements total is still \$7,204.31. | S25-0259 still \$295.03 and \$98.35: the batch only looks at flagged settlements and a split change does not flag one. Charlotte could not do her Monday job. |   |   |
| 21 | 3:45 pm | 3:50 pm | 5 | Office VM | New calculation |   | CR-2247; rule 8.1 | Landlord statement after the split change | Party 1069 again. | Total \$4,291.08. S25-0259 \$118.01 at 30 percent. Posted S25-0032 stays \$107.52 and S25-0039 stays \$149.23. | Posted ones showing \$129.03 and \$179.07: the report applies the new split to money already paid. |   |   |
| 22 | 3:50 pm | 3:55 pm | 5 | Office VM | New calculation | RL-081, new data | CR-2247; rule 8.2 | Charlotte's Tuesday: patronage after the split change | Parties 1010 and 1069 again. | Indian Mound Farms II 52,005.10 lb; Moorhead Switch Land Trust 320,833.80 lb. | 55,719.75 and 317,119.15: the report still reads the old percent. The directors would meet on wrong figures on the 28th. |   |   |
| 23 | 3:55 pm | 4:00 pm | 5 | Office VM | Bad input |   | CR-2247; rule 5.2 | Shares that cannot be right | Account 00266. Try landlord 101; then -5; then 30 with the operator at 60; then a landlord percent with no landlord named. | None is saved. A message each time. Share table still 7000 and 3000. | Any saved: every later settlement on the account is wrong. |   |   |
| 24 | 4:00 pm | 4:10 pm | 10 | Office VM | Upgrade | RL-095 in part | Release notes, Upgrade | Going back to 7.3: put the copy back | Put the installer's own copy back as the gin file. | Same file, byte for byte, as gin73.db. | If this fails Saturday has no way back. No-go. |   |   |
| 25 | 4:10 pm | 4:15 pm | 5 | Office VM | Upgrade |   | Release notes, Upgrade | Going back to 7.3: open it and read | Open the file in the 7.3 program. Read S25-0236 and S25-0273. Run Q1. | Opens in 7.3. S25-0236 net \$484.48. S25-0273 net \$312.86. Q1 as in the first case. | 7.3 will not open it: the program has to go back as well as the file, and Saturday needs minutes for that. |   |   |
| Fri 23 Jan, Office VM. 1:00 pm to 4:30 pm: 210 minutes, 165 planned, 45 spare for retests. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 | 1:00 pm | 1:10 pm | 10 | Office VM | Setup |   |   | Put the clean 7.4 copy on the VM | Put back the clean 7.4 copy from Thursday. If a corrected build came overnight, put back the 12 January 7.3 file here, then run the upgrade, SQL checks, Recalculate and SQL checks again. That takes 40 of the 45 spare minutes. | Version 7.4, 1,297 loads, 26 open settlements adding to \$7,204.31, account 00266 at 25 percent. |   |   |   |
| 27 | 1:10 pm | 1:25 pm | 15 | Office VM | Fix | RL-054, new result | GL-3195; rule 6; CR-2214, CR-2231, CR-2240 | Void and reissue a posted settlement | Void posted S25-0188, account 00248. Do not touch Load Edit. Straight away make a draft from its six loads (250495, 250544, 250574, 250712, 250813, 251000). | Reversal -\$145.20. The six loads show no settlement number after the void. Reissue takes S25-0279: 73 bales, all at the volume rate (1,667 before it), ginning \$3,279.27, bagging \$328.50, drying \$55.44, hauling \$0.00, seed credit \$4,290.93, net \$627.72, operator \$502.18, landlord \$125.54. S25-0188 … | The loads are not offered: GL-3195 is not fixed. Net \$355.74: the 7.3 rules. |   |   |
| 28 | 1:25 pm | 1:35 pm | 10 | Office VM | Regression | RL-044, new result | CR-2253, CR-2240 | Enter a new seed price | SEED \$183.00, effective 01/19/2026. | Saved with the date as 2026-01-19. Used from that day: load 259002 (below) is priced at \$183.00. | Saved as 01/19/2026: every price lookup after it is unreliable. |   |   |
| 29 | 1:35 pm | 1:40 pm | 5 | Office VM | Bad input |   | CR-2253; rule 4 | Seed prices that cannot be right | SEED \$184.00 effective 02/30/2026; SEED -5.00 effective 01/26/2026; SEED \$185.00 effective 01/19/2026 again. | None is saved. A message each time. Four SEED prices on file: \$186.00, \$172.00, \$181.00, \$183.00. |   |   |   |
| 30 | 1:40 pm | 1:55 pm | 15 | Office VM | Regression | RL-006, new result | CR-2253, GL-3174 | Import handheld load file | handheld\_test25.csv from Hassan. 25 loads, dates 9/8 to 12/3. | 25 loads added, source HANDHELD. Dates saved as YYYY-MM-DD with leading zeros, 2025-09-08 to 2025-12-03 (Q2 shows none in another form). Loads now 1,322. | 9/8/2025 in the file: the same fault that put loads on the blank line in 7.3, and now they would also have no seed price. |   |   |
| 31 | 1:55 pm | 2:00 pm | 5 | Office VM | Bad input |   | CR-2253; rules 3.2, 4 | Import a handheld file with bad rows | handheld\_bad.csv: 2 good rows and 8 bad ones. Build it ahead of time from sheet Test data. | Loads 259001 and 259002 are added, dated 2025-11-02 and 2026-01-19. The 8 bad rows are refused, each with a message. Loads now 1,324. Load 250854 is unchanged: account 00382, 15,980 lb. | Account 266 accepted: leading zeros lost. A blank or impossible date accepted: the load can never be priced. |   |   |
| 32 | 2:00 pm | 2:15 pm | 15 | Office VM | New calculation | RL-050, figures added | GL-3187, CR-2214, CR-2240; rules 3.2, 3.3, 7 | Make a draft from unsettled loads | Loads 259001 and 259002, account 00505. Key one bale on each, 423173190001 and 423173190002, 490 lb each. Fill in seed weights in Load Edit if the import did not. Open both tickets on screen, then make the draft. | Tickets read 11.9 and 12.0. Draft takes S25-0280 and holds both loads. Ginning \$95.55, bagging \$9.00, drying \$71.24 (load 259002 only), hauling \$63.84, seed credit \$1,566.86 (\$789.11 + \$777.75), net \$1,327.23, operator \$1,061.78, landlord \$265.45. | Ticket 11.9 for load 259002 and no drying: 11.95 is being rounded down. The Moisture log report does this today. |   |   |
| 33 | 2:15 pm | 2:25 pm | 10 | Office VM | Fix |   | GL-3210; rule 6 | Two seats make a draft at the same moment | Both seats. Five rounds, each on loads from handheld\_test25.csv, a different account at each seat. Rounds 1 and 2: open Make Draft on both, then save A, then B. Rounds 3 to 5: press Save on both together. | Ten drafts, S25-0281 to S25-0290. No number missing, none used twice, no draft lost, no message "number already used". | It came and went in 7.3, so five clean rounds lower the risk and do not rule it out. |   |   |
| 34 | 2:25 pm | 2:35 pm | 10 | Office VM | Regression | RL-051 | Rule 1 | Hold and release | HELD S25-0270, account 00306. Try to post it. Release it. Post it. | Refused while held. After release it posts at \$162.70: operator \$122.02, landlord \$40.68. |   |   |   |
| 35 | 2:35 pm | 2:45 pm | 10 | Office VM | Regression | RL-052, new result | CR-2240; rule 1 | Post a draft | Draft S25-0273, account 00336. | Posts at \$168.30, \$84.15 to each payee. Amounts locked. A text notice queued to each payee (the VM sends nothing). | \$312.86: the 7.3 figure was posted. |   |   |
| 36 | 2:45 pm | 2:50 pm | 5 | Office VM | Setup |   |   | Post five more, ready for payments | Post S25-0248, S25-0251, S25-0271, S25-0272 and S25-0279. | All five post, at \$432.63, \$283.87, \$167.13, -\$43.93 and \$627.72. |   |   |   |
| 37 | 2:50 pm | 2:55 pm | 5 | Office VM | Fix | RL-057 in part | GL-3216; rules 5.4, 8.1 | Check run list | Open the check run. Read the list. Do not print (the VM has no check printer). | 12 checks, \$1,696.18 in all. New ones: S25-0273 \$84.15 twice, S25-0248 operator \$216.31, S25-0270 operator \$122.02. Nothing for S25-0272, Rome Road Planting Co. | A line for S25-0272 at \$0.00 or -\$43.93: GL-3216 is not fixed. The fix is in the tracker but not in the release notes. |   |   |
| 38 | 2:55 pm | 3:10 pm | 15 | Office VM | Regression | RL-061, new data | CR-2252; rules 5.4, 8.1 | Create the ACH bank file | Create the file on the VM, after the postings above. (Run on the clean file it is still 4 items, \$1,099.40, and would pass with the fault below in place.) | 11 items, \$2,435.12. The four from before (\$1,099.40) and S25-0248 landlord \$216.32, S25-0251 \$141.93 and \$141.94, S25-0270 landlord \$40.68, S25-0271 \$167.13, S25-0279 \$502.18 and \$125.54. Items marked paid, dated YYYY-MM-DD. | 9 items, \$1,785.48: the bank file pays the 7.3 amounts and leaves out S25-0279 altogether. That is what draft 3 gives. |   |   |
| 39 | 3:10 pm | 3:20 pm | 10 | Office VM | Upgrade |   | All CRs and fixes | SQL checks on the worked file | Run the checks on a copy of the file as it stands, with the 12 January 7.3 file as old. | Nothing printed. | H2, load 259002, ticket 12.0 and report 11.9: the Moisture log view still rounds 11.95 down. |   |   |
| 40 | 3:20 pm | 3:25 pm | 5 | Office VM | Bad input | RL-002 |   | Load with zero or negative weight | New load, seed cotton 0 and then -20. | Not saved, message shown. |   |   |   |
| 41 | 3:25 pm | 3:30 pm | 5 | Office VM | Bad input | RL-003 |   | Duplicate load number | Load 250854 again. | Not saved, message shown. |   |   |   |
| 42 | 3:30 pm | 3:35 pm | 5 | Office VM | Bad input | RL-011 |   | 11-digit and duplicate bale tags | 423173100001, and 42317310001 (one digit dropped). | Neither saved. Bale count unchanged. |   |   |   |
| 43 | 3:35 pm | 3:45 pm | 10 | Office VM | Bad input |   | Release notes, Upgrade | Run the upgrade twice | Last case of the day. Run the installer again on the file that is already 7.4. | Refuses and changes nothing. File is the same byte for byte before and after. | Draft 3 runs again and scrambles every date in the file (2025-09-16 becomes 9-16-20-5-). |   |   |
| Sat 24 Jan, Sandy Bayou PC. 7:00 am to 12:00 pm: 300 minutes, 225 planned, 75 spare before the decision. See the end of the day, below. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 44 | 7:00 am | 7:20 am | 20 | Sandy Bayou PC | Setup | RL-095 in part |   | Back up the live file | Charlotte out of GinLedger. Ryan puts plain paper in the check printer. Back up the live 7.3 file and keep a copy as gin73.db. | Backup opens. Same size and byte for byte the same as the live file. | No good backup, no upgrade. |   |   |
| 45 | 7:20 am | 7:30 am | 10 | Sandy Bayou PC | Setup |   |   | What has changed since the 12th | Run Q1 and Q3 on the backup. Mark any settlement Charlotte has posted on sheet Open 26, column X. The totals below the table adjust. | Version 7.3. No new settlement after S25-0278, none newly void, account 00266 still at 25 percent, no date in a new form. Posting a few does not change the figures for the rest. | A new void, a new settlement or a changed split moves the expected figures. Work those out again before going on. |   |   |
| 46 | 7:30 am | 7:55 am | 25 | Sandy Bayou PC | Upgrade |   | CR-2247, CR-2252, CR-2253 | Run the 7.4 upgrade | Run the installer on the live file. | Ends with no error line. Version 7.4. | Any error: go back now. |   |   |
| 47 | 7:55 am | 8:05 am | 10 | Sandy Bayou PC | Upgrade |   | Rules 1, 7 | SQL checks, before Recalculate | Run the checks with this morning's gin73.db as old. | Only check F0 (a count and its detail): settlements waiting for Recalculate. 24 if Charlotte has posted none, less any she has, not counting S25-0217 and S25-0253. | Anything from A to E, G or H: go back now. |   |   |
| 48 | 8:05 am | 8:15 am | 10 | Sandy Bayou PC | Upgrade |   | Rule 1 | Settlements &gt; Recalculate | Run the batch once. | Does exactly the number still open on sheet Open 26, 26 if none has been posted. | More than that: posted ones were included. Go back now. |   |   |
| 49 | 8:15 am | 8:25 am | 10 | Sandy Bayou PC | Upgrade |   | All calculation CRs | SQL checks, after Recalculate | Same checks again. | Nothing printed. | STOP POINT, 8:25. Any line here and we go back. There is time to be done by 9:05. |   |   |
| 50 | 8:25 am | 8:45 am | 20 | Sandy Bayou PC | Setup |   |   | Back up the upgraded file | Back up the live file as it stands: upgraded, recalculated, checked, no test data in it. | Backup is byte for byte the same as the live file. |   |   |   |
| 51 | 8:45 am | 8:50 am | 5 | Sandy Bayou PC | Regression |   | Rule 8.1 | Open settlements screen on the live file | Read every line against sheet Open 26. | Net total equals the "still open" figure under the table on sheet Open 26 (\$7,204.31 if none has been posted). |   |   |   |
| 52 | 8:50 am | 8:55 am | 5 | Sandy Bayou PC | New calculation |   | CR-2214, CR-2231, GL-3202 | One statement on the live file | Statement for S25-0248, or the next one down that is still open. View, do not post. | Ginning \$2,943.69, bagging and ties \$288.00, drying \$80.40, hauling \$37.05, seed credit \$3,781.77, net \$432.63. Operator \$216.31, landlord \$216.32. |   |   |   |

… (9 more rows in the original file)

**Sheet: Open 26**

| The 26 open settlements at their 7.4 figures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked out from the loads, bales, rates and shares in the 12 January file under Revision F. Account 00266 is at 25 percent, as it stands until Monday the 26th. At 30 percent S25-0259 pays \$275.37 and \$118.01; its net does not change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 go up, 10 go down, 2 stay the same. S25-0272 goes below zero: nothing is payable and -\$43.93 is carried on the account. Two separate calculations, one in Python and one in gl74\_checks.sql, give the same figures; the same method on the 7.3 rules gives back every 7.3 amount in the file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settlement | Account | Status | Bales | Net lint lb | Bales before it this season, same operator | Bales at \$9.75 | Bales at \$9.15 | Ginning | Bagging and ties | Drying | Hauling | Seed credit | Net | Operator | Operator amount |
| S25-0217 | 00271 | DRAFT | 25 | 12233 | 131 | 25 | 0 | 1192.72 | 112.5 | 0 | 0 | 1440.07 | 134.85 | 1011 Triumph Farms II (ACH) | 134.85 |
| S25-0218 | 00382 | DRAFT | 50 | 24386 | 218 | 50 | 0 | 2377.64 | 225 | 63.92 | 0 | 2978.06 | 311.5 | 1026 Three Mile Planting Co. (ACH) | 272.56 |
| S25-0220 | 00141 | DRAFT | 26 | 12727 | 2392 | 0 | 26 | 1164.52 | 117 | 0 | 25.08 | 1519.79 | 213.19 | 1002 Cottondale Planting Co. (ACH) | 186.54 |
| S25-0222 | 00357 | DRAFT | 30 | 14781 | 33 | 30 | 0 | 1441.15 | 135 | 0 | 34.78 | 1712.17 | 101.24 | 1022 Dry Bayou Farms LLC (CHECK) | 50.62 |
| S25-0238 | 00239 | DRAFT | 85 | 41808 | 547 | 85 | 0 | 4076.28 | 382.5 | 71.36 | 0 | 4756.49 | 226.35 | 1006 Kinlock Farms (CHECK) | 226.35 |
| S25-0242 | 00362 | DRAFT | 69 | 33941 | 0 | 69 | 0 | 3309.25 | 310.5 | 0 | 0 | 4140.67 | 520.92 | 1023 Moorhead Switch Farms II (ACH) | 390.69 |
| S25-0244 | 00461 | HELD | 84 | 41121 | 213 | 84 | 0 | 4009.3 | 378 | 0 | 0 | 5029.81 | 642.51 | 1037 Holly Ridge Planting Co. (CHECK) | 642.51 |
| S25-0245 | 00493 | DRAFT | 81 | 39550 | 65 | 81 | 0 | 3856.13 | 364.5 | 74.88 | 172.74 | 4825.22 | 356.97 | 1041 Minot Farms (CHECK) | 285.58 |
| S25-0246 | 00159 | DRAFT | 27 | 13252 | 762 | 0 | 27 | 1212.56 | 121.5 | 0 | 46.74 | 1443.25 | 62.45 | 1003 Crooked Bend Farms (CHECK) | 46.84 |
| S25-0248 | 00228 | DRAFT | 64 | 31591 | 632 | 18 | 46 | 2943.69 | 288 | 80.4 | 37.05 | 3781.77 | 432.63 | 1006 Kinlock Farms (CHECK) | 216.31 |
| S25-0251 | 00454 | DRAFT | 54 | 26642 | 40 | 54 | 0 | 2597.6 | 243 | 0 | 0 | 3124.47 | 283.87 | 1035 Wildwood Farms (ACH) | 141.93 |
| S25-0253 | 00505 | DRAFT | 23 | 11414 | 49 | 23 | 0 | 1112.87 | 103.5 | 0 | 63.84 | 1321.82 | 41.61 | 1043 Kinlock Planting Co. (ACH) | 33.29 |
| S25-0254 | 00514 | DRAFT | 65 | 31906 | 55 | 65 | 0 | 3110.84 | 292.5 | 66.48 | 0 | 3847.66 | 377.84 | 1044 Linn Farms Partnership (CHECK) | 377.84 |
| S25-0259 | 00266 | DRAFT | 59 | 29105 | 92 | 59 | 0 | 2837.74 | 265.5 | 0 | 0 | 3496.62 | 393.38 | 1010 Indian Mound Farms II (ACH) | 295.03 |
| S25-0260 | 00531 | DRAFT | 81 | 39780 | 120 | 81 | 0 | 3878.55 | 364.5 | 70 | 152.22 | 4826.26 | 360.99 | 1046 Stillwater Farms (CHECK) | 240.67 |
| S25-0266 | 00205 | DRAFT | 80 | 39326 | 1563 | 0 | 80 | 3598.33 | 360 | 61.52 | 0 | 4566.26 | 546.41 | 1005 Holly Ridge Farms II (ACH) | 409.81 |
| S25-0269 | 00189 | DRAFT | 40 | 19835 | 1123 | 0 | 40 | 1814.9 | 180 | 64.16 | 0 | 2320.89 | 261.83 | 1004 Sandy Ridge Planting Partnership (ACH) | 209.46 |
| S25-0270 | 00306 | HELD | 37 | 18173 | 180 | 37 | 0 | 1771.87 | 166.5 | 0 | 0 | 2101.07 | 162.7 | 1015 Hopson Bayou Farms Partnership (CHECK) | 122.02 |
| S25-0271 | 00487 | DRAFT | 24 | 11877 | 61 | 24 | 0 | 1158.01 | 108 | 0 | 0 | 1433.14 | 167.13 | 1040 Turkey Brake Farms II (ACH) | 167.13 |
| S25-0272 | 00403 | DRAFT | 26 | 12757 | 274 | 26 | 0 | 1243.81 | 117 | 61.44 | 0 | 1378.32 | -43.93 | 1028 Rome Road Planting Co. (CHECK) | -43.93 |
| S25-0273 | 00336 | DRAFT | 49 | 24105 | 141 | 49 | 0 | 2350.24 | 220.5 | 0 | 25.08 | 2764.12 | 168.3 | 1019 Three Mile Farms (CHECK) | 84.15 |
| S25-0274 | 00440 | DRAFT | 39 | 19270 | 78 | 39 | 0 | 1878.83 | 175.5 | 129.92 | 0 | 2241.76 | 57.51 | 1033 Steiner Planting Partnership (CHECK) | 40.26 |
| S25-0275 | 00221 | DRAFT | 47 | 22931 | 1643 | 0 | 47 | 2098.19 | 211.5 | 0 | 0 | 2617.25 | 307.56 | 1005 Holly Ridge Farms II (ACH) | 230.67 |
| S25-0276 | 00121 | HELD | 56 | 27441 | 1650 | 0 | 56 | 2510.85 | 252 | 82.24 | 0 | 3243.06 | 397.97 | 1001 Rome Road Planting Partnership (CHECK) | 397.97 |
| S25-0277 | 00258 | DRAFT | 76 | 37331 | 1664 | 0 | 76 | 3415.79 | 342 | 0 | 203.52 | 4263.19 | 301.88 | 1007 Hopson Bayou Farms LLC (ACH) | 226.41 |
| S25-0278 | 00312 | DRAFT | 66 | 32476 | 217 | 66 | 0 | 3166.41 | 297 | 0 | 61.3 | 3941.36 | 416.65 | 1015 Hopson Bayou Farms Partnership (CHECK) | 364.57 |
| All 26 |   |   | 1363 | 669759 |   | 965 | 398 | 64128.1 | 6133.5 | 826.32 | 822.35 | 79114.6 | 7204.31 |   | 5750.13 |
| For Saturday. Put an x in the last column beside any settlement Charlotte has already posted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settlements still open |   |   |   |   |   |   |   |   |   |   |   |   | 26 |   |   |
| Waiting for Recalculate in the first SQL check (S25-0217 and S25-0253 never count) |   |   |   |   |   |   |   |   |   |   |   |   | 24 |   |   |
| Net still open, 7.4 |   |   |   |   |   |   |   |   |   |   |   |   | 7204.31 |   |   |

… (more columns in the original file)

**Sheet: Load detail**

| Working behind the 26, load by load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Drying, hauling and seed credit are rounded on each load (rules 3.2, 3.3 and 4). Orange: ticket reads 12.0 or more, so drying is charged. "Probe" is what the file holds; "Ticket" is that figure rounded to one decimal, and it is the one that counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settlement | Account | Load | Delivered | Source | Seed cotton lb | Probe % | Ticket % | Drying | Miles one way | Hauling | Seed lb | Price \$/ton | Seed credit | Bales |
| S25-0217 | 00271 | 250950 | 2025-11-06 | SCALE | 17800 | 11.93 | 11.9 | 0 | 6.5 | 0 | 8724 | 172 | 750.26 | 13 |
| S25-0217 | 00271 | 251109 | 2025-11-15 | SCALE | 16140 | 11.37 | 11.4 | 0 | 6.5 | 0 | 8021 | 172 | 689.81 | 12 |
| S25-0217 total |   |   |   |   |   |   |   | 0 |   | 0 |   |   | 1440.07 | 25 |
| S25-0218 | 00382 | 250723 | 2025-10-28 | SCALE | 16620 | 10.52 | 10.5 | 0 | 4.4 | 0 | 8485 | 186 | 789.11 | 13 |
| S25-0218 | 00382 | 250737 | 2025-10-28 | SCALE | 16760 | 11.17 | 11.2 | 0 | 4.4 | 0 | 8362 | 186 | 777.67 | 13 |
| S25-0218 | 00382 | 250812 | 2025-10-31 | SCALE | 15000 | 11.87 | 11.9 | 0 | 4.4 | 0 | 7546 | 186 | 701.78 | 11 |
| S25-0218 | 00382 | 250854 | 2025-11-03 | HANDHELD | 15980 | 12.36 | 12.4 | 63.92 | 4.4 | 0 | 8250 | 172 | 709.5 | 13 |
| S25-0218 total |   |   |   |   |   |   |   | 63.92 |   | 0 |   |   | 2978.06 | 50 |
| S25-0220 | 00141 | 251276 | 2025-11-29 | SCALE | 17680 | 11.01 | 11 | 0 | 19.4 | 12.54 | 8655 | 172 | 744.33 | 13 |
| S25-0220 | 00141 | 251285 | 2025-12-01 | SCALE | 17280 | 10.58 | 10.6 | 0 | 19.4 | 12.54 | 9017 | 172 | 775.46 | 13 |
| S25-0220 total |   |   |   |   |   |   |   | 0 |   | 25.08 |   |   | 1519.79 | 26 |
| S25-0222 | 00357 | 251060 | 2025-11-12 | SCALE | 19880 | 9.2 | 9.2 | 0 | 21.1 | 17.39 | 10032 | 172 | 862.75 | 15 |
| S25-0222 | 00357 | 251211 | 2025-11-21 | SCALE | 19960 | 9.48 | 9.5 | 0 | 21.1 | 17.39 | 9877 | 172 | 849.42 | 15 |
| S25-0222 total |   |   |   |   |   |   |   | 0 |   | 34.78 |   |   | 1712.17 | 30 |
| S25-0238 | 00239 | 250871 | 2025-11-03 | SCALE | 15300 | 10.66 | 10.7 | 0 | 2.7 | 0 | 7572 | 172 | 651.19 | 12 |
| S25-0238 | 00239 | 250985 | 2025-11-08 | HANDHELD | 17120 | 10.42 | 10.4 | 0 | 2.7 | 0 | 8819 | 172 | 758.43 | 13 |
| S25-0238 | 00239 | 250988 | 2025-11-08 | SCALE | 14820 | 10.44 | 10.4 | 0 | 2.7 | 0 | 7227 | 172 | 621.52 | 11 |
| S25-0238 | 00239 | 251048 | 2025-11-11 | SCALE | 14460 | 11.47 | 11.5 | 0 | 2.7 | 0 | 7286 | 172 | 626.6 | 11 |
| S25-0238 | 00239 | 251202 | 2025-11-21 | SCALE | 17840 | 12 | 12 | 71.36 | 2.7 | 0 | 8741 | 172 | 751.73 | 14 |
| S25-0238 | 00239 | 251278 | 2025-11-29 | SCALE | 16160 | 10.78 | 10.8 | 0 | 2.7 | 0 | 8471 | 172 | 728.51 | 12 |
| S25-0238 | 00239 | 251282 | 2025-11-29 | SCALE | 14720 | 9.5 | 9.5 | 0 | 2.7 | 0 | 7192 | 172 | 618.51 | 12 |
| S25-0238 total |   |   |   |   |   |   |   | 71.36 |   | 0 |   |   | 4756.49 | 85 |
| S25-0242 | 00362 | 250151 | 2025-10-02 | SCALE | 19180 | 11.88 | 11.9 | 0 | 7.7 | 0 | 9983 | 186 | 928.42 | 15 |
| S25-0242 | 00362 | 250171 | 2025-10-04 | SCALE | 15360 | 9.06 | 9.1 | 0 | 7.7 | 0 | 7634 | 186 | 709.96 | 12 |
| S25-0242 | 00362 | 250211 | 2025-10-06 | SCALE | 17740 | 10.01 | 10 | 0 | 7.7 | 0 | 8933 | 186 | 830.77 | 13 |
| S25-0242 | 00362 | 250366 | 2025-10-13 | SCALE | 18100 | 10.49 | 10.5 | 0 | 7.7 | 0 | 9033 | 186 | 840.07 | 14 |
| S25-0242 | 00362 | 251008 | 2025-11-10 | SCALE | 19040 | 10.78 | 10.8 | 0 | 7.7 | 0 | 9668 | 172 | 831.45 | 15 |
| S25-0242 total |   |   |   |   |   |   |   | 0 |   | 0 |   |   | 4140.67 | 69 |
| S25-0244 | 00461 | 250713 | 2025-10-27 | SCALE | 20320 | 9.92 | 9.9 | 0 | 5.3 | 0 | 10623 | 186 | 987.94 | 15 |
| S25-0244 | 00461 | 250758 | 2025-10-29 | SCALE | 18600 | 9.64 | 9.6 | 0 | 5.3 | 0 | 9579 | 186 | 890.85 | 15 |
| S25-0244 | 00461 | 250794 | 2025-10-31 | SCALE | 16160 | 10.12 | 10.1 | 0 | 5.3 | 0 | 8438 | 186 | 784.73 | 12 |
| S25-0244 | 00461 | 250982 | 2025-11-08 | SCALE | 17460 | 9.61 | 9.6 | 0 | 5.3 | 0 | 8718 | 172 | 749.75 | 13 |
| S25-0244 | 00461 | 251157 | 2025-11-18 | SCALE | 18560 | 9.89 | 9.9 | 0 | 5.3 | 0 | 9360 | 172 | 804.96 | 14 |
| S25-0244 | 00461 | 251277 | 2025-11-29 | SCALE | 19400 | 11.87 | 11.9 | 0 | 5.3 | 0 | 9437 | 172 | 811.58 | 15 |
| S25-0244 total |   |   |   |   |   |   |   | 0 |   | 0 |   |   | 5029.81 | 84 |
| S25-0245 | 00493 | 250769 | 2025-10-30 | SCALE | 14800 | 9.21 | 9.2 | 0 | 25.1 | 28.79 | 7567 | 186 | 703.73 | 11 |
| S25-0245 | 00493 | 250817 | 2025-10-31 | SCALE | 19420 | 9.96 | 10 | 0 | 25.1 | 28.79 | 9598 | 186 | 892.61 | 15 |
| S25-0245 | 00493 | 250832 | 2025-11-01 | SCALE | 16940 | 9.5 | 9.5 | 0 | 25.1 | 28.79 | 8675 | 186 | 806.78 | 13 |
| S25-0245 | 00493 | 250893 | 2025-11-04 | SCALE | 18720 | 12.02 | 12 | 74.88 | 25.1 | 28.79 | 9495 | 172 | 816.57 | 15 |
| S25-0245 | 00493 | 251140 | 2025-11-17 | SCALE | 17580 | 10 | 10 | 0 | 25.1 | 28.79 | 9017 | 172 | 775.46 | 13 |
| S25-0245 | 00493 | 251289 | 2025-12-01 | SCALE | 19320 | 10.03 | 10 | 0 | 25.1 | 28.79 | 9652 | 172 | 830.07 | 14 |
| S25-0245 total |   |   |   |   |   |   |   | 74.88 |   | 172.74 |   |   | 4825.22 | 81 |
| S25-0246 | 00159 | 250942 | 2025-11-06 | SCALE | 17520 | 11.72 | 11.7 | 0 | 23.2 | 23.37 | 8465 | 172 | 727.99 | 14 |
| S25-0246 | 00159 | 251076 | 2025-11-13 | SCALE | 16600 | 11.66 | 11.7 | 0 | 23.2 | 23.37 | 8317 | 172 | 715.26 | 13 |
| S25-0246 total |   |   |   |   |   |   |   | 0 |   | 46.74 |   |   | 1443.25 | 27 |
| S25-0248 | 00228 | 251001 | 2025-11-10 | SCALE | 16700 | 8.57 | 8.6 | 0 | 17.6 | 7.41 | 8325 | 172 | 715.95 | 12 |
| S25-0248 | 00228 | 251055 | 2025-11-11 | SCALE | 15020 | 10.68 | 10.7 | 0 | 17.6 | 7.41 | 7756 | 172 | 667.02 | 11 |
| S25-0248 | 00228 | 251078 | 2025-11-13 | SCALE | 16020 | 11.3 | 11.3 | 0 | 17.6 | 7.41 | 7909 | 172 | 680.17 | 12 |
| S25-0248 | 00228 | 251126 | 2025-11-17 | SCALE | 20100 | 12.67 | 12.7 | 80.4 | 17.6 | 7.41 | 10508 | 172 | 903.69 | 15 |
| S25-0248 | 00228 | 251134 | 2025-11-17 | SCALE | 19160 | 10.32 | 10.3 | 0 | 17.6 | 7.41 | 9476 | 172 | 814.94 | 14 |
| S25-0248 total |   |   |   |   |   |   |   | 80.4 |   | 37.05 |   |   | 3781.77 | 64 |
| S25-0251 | 00454 | 250863 | 2025-11-03 | HANDHELD | 17800 | 11.82 | 11.8 | 0 | 6.9 | 0 | 8831 | 172 | 759.47 | 13 |
| S25-0251 | 00454 | 251099 | 2025-11-14 | SCALE | 19480 | 10.56 | 10.6 | 0 | 6.9 | 0 | 9591 | 172 | 824.83 | 15 |
| S25-0251 | 00454 | 251104 | 2025-11-14 | SCALE | 18020 | 11.4 | 11.4 | 0 | 6.9 | 0 | 8794 | 172 | 756.28 | 13 |
| S25-0251 | 00454 | 251274 | 2025-11-28 | SCALE | 17660 | 11.06 | 11.1 | 0 | 6.9 | 0 | 9115 | 172 | 783.89 | 13 |
| S25-0251 total |   |   |   |   |   |   |   | 0 |   | 0 |   |   | 3124.47 | 54 |
| S25-0253 | 00505 | 251086 | 2025-11-13 | SCALE | 16540 | 10.31 | 10.3 | 0 | 26.2 | 31.92 | 8232 | 172 | 707.95 | 12 |

… (74 more rows in the original file)

**Sheet: Library changes**

| Library cases whose expected result changes in 7.4 |   |   |   |   |
|---|---|---|---|---|
| For Hassan Wagner. 15 of the 52 cases change. All on the 12 January file, account 00266 at 25 percent. The other 37 keep the result they have; sheet Library, all cases goes through every one. |   |   |   |   |
| Case | Title | Expected in 7.3 (library today) | Expected in 7.4 | Why |
| RL-006 | Import handheld load file | 25 loads added, source HANDHELD, delivery dates saved as typed on the handheld (M/D/YYYY) | 25 loads added, source HANDHELD, delivery dates saved as YYYY-MM-DD with leading zeros (2025-09-08 to 2025-12-03) | CR-2253 |
| RL-022 | Load at the limit is not charged | No drying on this load; S25-0274 drying total \$70.64 | Drying \$59.28 on load 251083; S25-0274 drying total \$129.92. Retitle: "Load at the limit is charged". (Probe 11.97, ticket 12.0.) | GL-3187; rule 3.2 |
| RL-030 | Ginning charge, standard rate | Ginning \$2,597.69 | Ginning \$2,597.60 | CR-2214 |
| RL-032 | Ginning charge, farm under 650 bales stays at standard rate | Ginning \$3,639.89 | Ginning \$3,415.79. All 76 bales at \$9.15: the operator has 1,664 on other farms before it. Retitle: "Farm under 650, operator past 650". | CR-2231, CR-2214 |
| RL-040 | Seed credit, deliveries before and after the November price change | Seed credit \$2,807.30 | Seed credit \$2,978.06. Three loads at \$186.00, one at \$172.00. | CR-2240 |
| RL-042 | Seed credit, settled after the December price change | Seed credit \$2,908.76 | Seed credit \$2,764.12. All four loads came in November, at \$172.00. | CR-2240 |
| RL-044 | Enter a new seed price | Price saved with the date as MM/DD/YYYY and used from that day | Price saved with the date as YYYY-MM-DD (2026-01-19) and used for loads delivered from that day | CR-2253, CR-2240 |
| RL-046 | Half and half split | Operator \$141.89, landlord \$141.89 | Operator \$141.93, landlord \$141.94 | CR-2214, GL-3202 |
| RL-047 | One-third split | Operator \$201.91, landlord \$100.94 | Operator \$240.67, landlord \$120.32 | CR-2214, CR-2240, GL-3187 |
| RL-052 | Post a draft | Posts at \$312.86; amounts locked; text notice queued to each payee | Posts at \$168.30, \$84.15 to each payee; amounts locked; text notice queued to each payee | CR-2214, CR-2240 |
| RL-054 | Void and reissue a posted settlement | Reversal -\$145.20; reissue S25-0279 nets \$355.74 | Reversal -\$145.20 (no change); reissue S25-0279 nets \$627.72, operator \$502.18, landlord \$125.54. Take "free its loads in Load Edit" out of the steps: the void does it. | CR-2214, CR-2231, CR-2240, GL-3195 |
| RL-055 | Settlement that nets below zero | Net -\$17.11; nothing owed to the payees | S25-0246 now nets \$62.45, operator \$46.84, landlord \$15.61, and no longer tests this. Use draft S25-0272: net -\$43.93, carried on the account, nothing payable, no check or bank item. | CR-2231, CR-2214; GL-3216 |
| RL-062 | Payables summary | Posted unpaid \$2,288.95; still open \$6,481.71 | Posted unpaid \$2,288.95 (no change); still open \$7,204.31 | All calculation changes |
| RL-071 | Weekly receipts | 12 weeks, 2025-37 to 2025-48, 1,297 loads, with the known blank line of 19 handheld loads (GL-3174) | 12 weeks, 2025-37 to 2025-48, 1,297 loads, no blank line. The date conversion puts the 19 in their weeks, which settles GL-3174 for this report a release early. | CR-2253 |
| RL-072 | Landlord statement | 29 settlements, landlord share \$4,244.82 in all | 29 settlements, landlord share \$4,271.42 in all. S25-0259 and S25-0269 move by \$26.56. The other 4 cents: the 7.3 report worked out its own share and came a cent under what was paid on S25-0018, 0158, 0226 and 0255. | CR-2240, CR-2231, CR-2214; rule 8.1 |
| Result stays the same, but the case needs a word |   |   |   |   |
| Case | Title | Expected, unchanged | What to add | Why |
| RL-045 | Change the split on an account | Open settlement S25-0259 payees follow the split on file | After 30 percent and Recalculate: S25-0259 pays operator \$275.37, landlord \$118.01. Posted S25-0032 and S25-0039 do not move. | The figures make it a real test |
| RL-061 | Create the ACH bank file | 4 items, \$1,099.40; items marked paid | Post a few 7.4 settlements first. On the clean file it passes even if the bank file still pays 7.3 amounts. | CR-2252; rule 8.1 |
| RL-081 | Patronage base | Indian Mound Farms II 55,719.75 lb; Moorhead Switch Land Trust 317,119.15 lb | Add a run after a split change. With 00266 at 30 percent: Indian Mound Farms II 52,005.10 lb, Moorhead Switch Land Trust 320,833.80 lb. | CR-2247; rule 8.2 |

**Sheet: Library, all cases**

| Every library case: run or not, and why |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 52 cases. Numbers in "Run as" are the case numbers on sheet Run order. Priority is as it stands in the library; it was set when each case was first written, so the choice here goes by what 7.4 touches. |   |   |   |   |   |   |   |   |
| Case | Area | Title | Priority | Minutes | In the program | Run as | Result changes in 7.4 | Reason |
| RL-001 | Loads | Capture load weight from scale head | P1 | 15 | Yes | 55 | No | The load date is now written as YYYY-MM-DD. |
| RL-002 | Loads | Reject load with zero or negative weight | P3 | 5 | Yes | 40 | No | Bad input. |
| RL-003 | Loads | Reject duplicate load number | P3 | 5 | Yes | 41 | No | Bad input. |
| RL-005 | Loads | Print load ticket | P2 | 10 | Yes | 54 | No | The ticket is what decides drying under rule 3.2. |
| RL-006 | Loads | Import handheld load file | P2 | 15 | Yes | 30 | Yes | New date form. Handheld dates are the weak spot. |
| RL-010 | Bales | Scan bale tag at the press | P2 | 15 | Yes | 56 | No | The ginning date is now written as YYYY-MM-DD. |
| RL-011 | Bales | Reject 11-digit and duplicate tags | P2 | 5 | Yes | 42 | No | Bad input. |
| RL-012 | Bales | Bale weight limits | P3 | 10 | No |   | No | Load screens only, not changed by 7.4. First to run if the spare time on Friday is not needed (10 min). |
| RL-013 | Bales | Bale inventory report | P3 | 10 | No |   | No | Report does not read a date, a share or money. The SQL checks hold its count and pounds (16,825 bales). |
| RL-014 | Bales | Warehouse receipt export | P1 | 25 | No |   | No | 25 minutes. Reads bale number and weight only, which 7.4 does not touch. The SQL checks hold the view behind it. |
| RL-015 | Bales | Move a bale to another load | P3 | 10 | No |   | No | Not changed by 7.4. Second to run if time is left on Friday (10 min). |
| RL-020 | Drying | Wet load is charged | P2 | 10 | By SQL checks | 5 | No | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-021 | Drying | Load under the limit is not charged | P2 | 10 | By SQL checks | 5 | No | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-022 | Drying | Load at the limit is not charged | P2 | 10 | By SQL checks | 5 | Yes | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-030 | Ginning charge | Ginning charge, standard rate | P1 | 10 | By SQL checks | 5 | Yes | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-031 | Ginning charge | Ginning charge, small settlement | P1 | 10 | By SQL checks | 5 | No | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-032 | Ginning charge | Ginning charge, farm under 650 bales stays at standard rate | P1 | 10 | By SQL checks | 5 | Yes | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-033 | Ginning charge | Ginning charge, farm past 650 bales | P1 | 10 | Yes | 14 | No | Posted money must not move. |
| RL-035 | Hauling | Hauling past 15 miles | P2 | 10 | By SQL checks | 5 | No | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-040 | Seed | Seed credit, deliveries before and after the November price change | P1 | 10 | By SQL checks | 5 | Yes | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-041 | Seed | Seed credit, one price | P1 | 10 | By SQL checks | 5 | No | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-042 | Seed | Seed credit, settled after the December price change | P1 | 10 | By SQL checks | 5 | Yes | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-044 | Setup | Enter a new seed price | P2 | 10 | Yes | 28 | Yes | New date form; the price lookup depends on it. |
| RL-045 | Shares | Change the split on an account | P2 | 10 | Yes | 19 | No | Share table. Charlotte does this on Monday the 26th. |
| RL-046 | Shares | Half and half split | P1 | 10 | By SQL checks | 5 | Yes | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-047 | Shares | One-third split | P1 | 10 | By SQL checks | 5 | Yes | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-048 | Shares | One-fifth split | P1 | 10 | By SQL checks | 5 | No | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-049 | Shares | Owner-operated account, no landlord | P2 | 10 | By SQL checks | 5 | No | Covered by the SQL checks after Recalculate, which hold every open settlement to the cent. Not run by hand. |
| RL-050 | Settlements | Make a draft from unsettled loads | P1 | 15 | Yes | 32 | No | First draft made new in 7.4, with loads that sit on the limits. |
| RL-051 | Settlements | Hold and release | P2 | 10 | Yes | 34 | No | A held settlement is recalculated like any draft. |
| RL-052 | Settlements | Post a draft | P1 | 10 | Yes | 35 | Yes | Posts a 7.4 figure. |
| RL-054 | Settlements | Void and reissue a posted settlement | P1 | 15 | Yes | 27 | Yes | GL-3195, and a reissue follows the new rules. |
| RL-055 | Settlements | Settlement that nets below zero | P2 | 10 | Yes | 5, 11 | Yes | Run on S25-0272. |
| RL-057 | Checks | Print a check run | P1 | 25 | In part | 37 | No | As written it posts two drafts on the gin's PC, and real growers would get texts. Split in two: the list is read on the VM, the printer is tried on Saturday with a check already paid. |
| RL-058 | Checks | Void and reprint a check | P2 | 15 | Yes | 57 | No | On Saturday, with check 18404 and plain paper. |
| RL-061 | Bank file | Create the ACH bank file | P1 | 15 | Yes | 38 | No | First money out is Friday the 30th. On the VM only. |
| RL-062 | Reports | Payables summary | P2 | 10 | Yes | 15, 53 | Yes | Reads money. |
| RL-071 | Reports | Weekly receipts | P3 | 10 | Yes | 17 | Yes | Reads dates. |
| RL-072 | Reports | Landlord statement | P1 | 10 | Yes | 16 | Yes | Reads money and shares. |
| RL-073 | Reports | Moisture log | P3 | 10 | No |   | No | The SQL checks hold all the moisture figures. Case Make a draft tries the one value that goes wrong (11.95). |
| RL-074 | Reports | User list | P3 | 5 | No |   | No | Not touched by 7.4. The SQL checks confirm the six users and their roles are unchanged. |
| RL-081 | Year end | Patronage base | P1 | 15 | Yes | 18, 22 | No | Reads shares. Charlotte runs it on Tuesday the 27th. |
| RL-083 | Year end | Close the season | P1 | 25 | No |   | No | Locks the file for good and needs all 26 posted or voided first. Not changed by 7.4, and the season closes well after the pilot. Run it on the VM before general release in March. |
| RL-090 | Security | Login, lockout, password reset | P1 | 20 | No |   | No | Security is not changed by 7.4. 20 minutes. |
| RL-091 | Security | Role permissions | P1 | 45 | No |   | No | Security is not changed by 7.4. 45 minutes, the longest case in the library. |
| RL-092 | Security | Inactive user cannot log in | P2 | 5 | No |   | No | Security is not changed by 7.4. |
| RL-094 | Setup | Company name and logo on forms | P3 | 10 | No |   | No | Forms are not changed by 7.4. The logo will be seen on the ticket and check printed on Saturday. |
| RL-095 | Setup | Back up and restore the gin file | P1 | 20 | In part | 1, 24, 44, 58 | No | Backing up and putting back happens for real on all three days; the planned minutes are Kavita's. |
| RL-096 | Setup | Add and edit a party | P2 | 10 | No |   | No | Not changed by 7.4. Third to run if time is left on Friday (10 min). |
| RL-097 | Setup | Screen sizes 1280 and 1920 | P3 | 30 | No |   | No | 30 minutes. Only the Account screen changes layout for the share table, and it is used in three cases. |
| RL-098 | Scale | Second scale head failover | P3 | 20 | No |   | No | 20 minutes at the gin. Scale screens are not changed and the scale is idle until spring. |
| RL-099 | Help | Help pages open from every menu | P3 | 30 | No |   | No | 30 minutes. Help is not changed by 7.4. |

**Sheet: Script draft 3**

| What draft 3 of the upgrade script does to the Sandy Bayou file |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| I ran draft 3 as it stands on a copy of the 12 January file, then ran gl74\_checks.sql. This is what it found. Nobody has to wait for the 20th to fix these. "Blocks" means no-go if it is still there. |   |   |   |   |   |   |
| Weight | What goes wrong | Where | What it does at Sandy Bayou | Suggested fix | Found by | For |
| Blocks | All 246 posted settlements are flagged for Recalculate | Line 57: WHERE status &lt;&gt; 'VOID' | If the batch goes by the flag, 244 of the 246 posted nets change. They are final (rule 1) and the auditor has been through them. | WHERE status IN ('DRAFT','HELD') | E1 | Elijah |
| Blocks | Cents are cut off, not rounded | Lines 25 to 34: CAST(x \* 100 AS INTEGER) | 66 posted and 2 void settlements lose a cent somewhere (84 amounts). Example: S25-0002 goes from \$612.80 to \$612.79. | CAST(ROUND(x \* 100) AS INTEGER) | C1, F1 | Elijah |
| Blocks | Handheld dates come out scrambled | Line 9 takes fixed positions; 19 handheld loads have no leading zeros. 9/18/2025 becomes 025-9/-8/ | 19 loads have no usable date, so no seed price. Six are on open settlements (S25-0218, 0238, 0251, 0260, 0274, 0277) with \$4,545.05 of seed credit between them. | Split on the slashes and pad, as gl74\_checks.sql does in table old\_date | B1 | Elijah |
| Blocks | Ten accounts lose the operator's share | Line 48: 100 - landlord\_pct, where landlord\_pct is empty | Share is empty on 00121, 00192, 00239, 00261, 00271, 00299, 00334, 00386, 00482, 00487. Four have open settlements: S25-0217, 0238, 0271, 0276. | 100 - IFNULL(landlord\_pct, 0) | D1, D2 | Elijah |
| Blocks | Bank file reads the 7.3 dollars | View v\_ach\_batch, not in the script. 7.4 does not write the dollar columns. | On Friday the 30th the file would pay 7.3 amounts: 18 of the 21 ACH payees on the open 26 are different in 7.4. A settlement made new in 7.4 is left out. The release notes list the bank file as no change. | Rebuild the view on amount\_cents | H6, H8 | Elijah, Wei |
| Blocks | Patronage base reads the old percent | View v\_patronage\_base, not in the script. The Account screen writes the share table. | After Charlotte's change on Monday the 26th, the report on Tuesday the 27th still uses 25 percent for 00266. Indian Mound Farms II would be 3,714.65 lb too high and Moorhead Switch the same too low. | Rebuild the view on account\_share | H7, H8 | Elijah, Wei |
| Blocks | Landlord statement and payables summary read the 7.3 dollars | Views v\_landlord\_statement and v\_payables\_summary, not in the script | Both show the old figures for the open settlements after Recalculate, and nothing for new ones. | Rebuild on the cents columns. For the landlord amount, read settlement\_payee; do not work it out again. | H4, H5, H8 | Elijah, Wei |
| Serious | Weekly receipts shows one blank line | View v\_weekly\_receipts takes MM/DD/YYYY apart; the script changes the dates under it | All 1,297 loads on one line with no week. | strftime('%Y-%W', delivered\_on) | H1 | Elijah |
| Serious | Paid dates are not converted | Section 1 leaves out settlement\_payee.paid\_on | 416 paid dates stay MM/DD/YYYY while new ones go in as YYYY-MM-DD. | Add the fifth UPDATE | B1 | Elijah |
| Serious | Nothing stops a half-done or repeated upgrade | Whole script: no BEGIN and COMMIT, no .bail on, no version check | An error part way is passed over and the file is still stamped 7.4. Run a second time, every date in the file is destroyed. | One transaction, .bail on, refuse if schema\_version is not 7.3 | Run twice | Elijah |
| Minor | Moisture log prints 11.95 as 11.9 | View v\_moisture\_log; 11.95 is stored a hair below | Every load now on file prints right; a load at 11.95 would not. Rule 7 makes it 12.0, and 12.0 is charged for drying. | Round on whole hundredths | H2 | Elijah |
| Minor | Landlord statement a cent under what was paid | Same view; it works out its own share. In 7.3 already. | 16 posted settlements. Goes away with the fix above. | As above | H4 | Elijah |
| Questions the files do not answer |   |   |   |   |   |   |
| GL-3187 | Does the fix compare the ticket figure or the raw probe reading? The tracker says "&gt;= 12.0" and the unit test uses exactly 12.0. On the raw reading, loads 251083 (11.97), 251150 (11.98) and 250926 (11.96) go uncharged: \$190.80 on three open settlements. |   |   |   |   | Elijah |
| GL-3216 | Fixed in the tracker on 8 January, but not in the release notes. Is it in the build? |   |   |   |   | Wei |
| Recalculate | Does it go by recalc\_due? Does it clear the flag? Does a split change on the Account screen set it? S25-0259 depends on that on Monday the 26th. |   |   |   |   | Wei |
| Check register | check\_register.amount gets no cents column. What does a 7.4 check write there? |   |   |   |   | Wei |

**Sheet: Time and coverage**

| Time used, and what covers what |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Minutes given are from Kavita's sheet. The spare time is for retests; on Friday it is enough to take a corrected build through upgrade, checks, Recalculate and checks again (40 minutes). |   |   |   |   |   |   |   |
| Session | Where | From | To | Minutes given | Planned | Spare | Last case ends |
| Thu 22 Jan | Office VM | 1:00 pm | 4:30 pm | 210 | 195 | 15 | 4:15 pm |
| Fri 23 Jan | Office VM | 1:00 pm | 4:30 pm | 210 | 165 | 45 | 3:45 pm |
| Sat 24 Jan, tests | Sandy Bayou PC | 7:00 am | 12:00 pm | 300 | 225 | 75 | 10:45 am |
| Sat 24 Jan, if no-go | Sandy Bayou PC | 7:00 am | 12:00 pm | 300 | 275 | 25 | 11:35 am, with 10 min to decide and 40 to go back |
| Change or fix | Cases |   |   |   |   |   |   |
| CR-2214 Ginning rounded once | 3, 5, 7, 27, 32, 39, 49, 52, 59 |   |   |   |   |   |   |
| CR-2231 Volume by operator | 3, 5, 7, 9, 27, 39, 49, 52, 59 |   |   |   |   |   |   |
| CR-2240 Seed price by delivery day | 3, 5, 9, 10, 27, 28, 32, 35, 39, 49, 59 |   |   |   |   |   |   |
| CR-2247 Share table | 2, 3, 13, 16, 18, 19, 21, 22, 23, 39, 46, 59 |   |   |   |   |   |   |
| CR-2252 Whole cents | 2, 3, 5, 15, 16, 38, 39, 46, 53, 57, 59 |   |   |   |   |   |   |
| CR-2253 Dates | 2, 3, 10, 17, 28, 29, 30, 31, 39, 46, 55, 56, 59 |   |   |   |   |   |   |
| GL-3187 Drying at 12.0 | 5, 8, 9, 13, 32, 39, 54, 59 |   |   |   |   |   |   |
| GL-3195 Void frees loads | 27, 39 |   |   |   |   |   |   |
| GL-3202 Odd cent | 5, 7, 12, 39, 52, 59 |   |   |   |   |   |   |
| GL-3210 Two seats | 33 |   |   |   |   |   |   |
| GL-3216 Below zero, no check | 11, 37, 39 |   |   |   |   |   |   |
| Going back to 7.3 | 24, 25 |   |   |   |   |   |   |
| Posted money does not move | 3, 5, 14, 21, 39, 47, 49, 59 |   |   |   |   |   |   |
| Bad input | 23, 29, 31, 40, 41, 42, 43 |   |   |   |   |   |   |
| What I assumed |   |   |   |   |   |   |   |
| A settlement below zero keeps its minus amount on the payee line (rules 5.2 and 8.3 need it there); "nothing payable" is about checks, bank items and what the statement says is due. |   |   |   |   |   |   |   |
| One-third accounts are settled at the 33.33 percent on file. An exact third would pay the S25-0260 landlord \$120.33, not \$120.32. |   |   |   |   |   |   |   |
| Recalculate works on the settlements flagged recalc\_due. The SQL file does not mind whether the flag is cleared afterwards. |   |   |   |   |   |   |   |
| No document says what 7.4 does with shares, prices or handheld rows that cannot be right. I expect "not saved, message shown", as the library has it for loads and tags. |   |   |   |   |   |   |   |
| Report views keep their 7.3 names and columns, in dollars, because the release notes say the reports do not change. |   |   |   |   |   |   |   |
| The handheld test file is the one Hassan used on 12 January. It was not in the folder, so I have its counts and dates from the library and nothing more. |   |   |   |   |   |   |   |
| Bales and loads can be keyed at a seat with no scale or scanner, as RL-002 and RL-011 do now. |   |   |   |   |   |   |   |

**Sheet: Test data**

| Test data and the short queries |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| For cases 31 and 32, handheld\_bad.csv: same columns and order as handheld\_test25.csv. Build it before Thursday. Keep the dates exactly as typed here. |   |   |   |   |   |   |
| Load | Account | Delivered | Seed cotton lb | Moisture | Seed lb | What it tries |
| 259001 | 00505 | 11/2/2025 | 17800 | 11.94 | 8485 | Good. No leading zero on the day. Last day of the \$186.00 price. Ticket 11.9, no drying. |
| 259002 | 00505 | 1/19/2026 | 17810 | 11.95 | 8500 | Good. First day of the \$183.00 price entered on Friday. Ticket 12.0, drying charged. |
| 259003 | 266 | 11/10/2025 | 17000 | 10.10 | 8300 | Account without its leading zeros |
| 259004 | 00505 | 13/5/2025 | 17000 | 10.10 | 8300 | There is no month 13 (day first) |
| 259005 | 00505 | (blank) | 17000 | 10.10 | 8300 | No date |
| 259006 | 00505 | 2/30/2026 | 17000 | 10.10 | 8300 | A day that does not exist |
| 259007 | 00505 | 11/10/2025 | 17000 | (blank) | 8300 | No moisture |
| 259008 | 00505 | 11/10/2025 | 17000 | 112.0 | 8300 | Moisture over 100 |
| 259009 | 00505 | 11/10/2025 | 0 | 10.10 | 8300 | No weight |
| 250854 | 00505 | 11/10/2025 | 17000 | 10.10 | 8300 | Load number already on file |
| Queries. Run with: sqlite3 -readonly &lt;file&gt; "&lt;query&gt;" |   |   |   |   |   |   |
| Q1 | Counts and version. Works on 7.3 and 7.4. |   |   |   |   |   |
|   | SELECT value FROM app\_meta WHERE key='schema\_version'; SELECT status, COUNT(\*) FROM settlement GROUP BY status; SELECT COUNT(\*) FROM load; SELECT COUNT(\*) FROM bale; SELECT ROUND(SUM(still\_open),2), ROUND(SUM(posted\_unpaid),2) FROM v\_payables\_summary; SELECT status FROM check\_register WHERE … |   |   |   |   |   |
| Q2 | Dates as stored, newest loads and bales. On an upgraded file only. |   |   |   |   |   |
|   | SELECT COUNT(\*) AS wrong\_form FROM load WHERE delivered\_on NOT GLOB '20\[0-9\]\[0-9\]-\[0-1\]\[0-9\]-\[0-3\]\[0-9\]'; SELECT load\_no, account\_no, delivered\_on, source FROM load ORDER BY rowid DESC LIMIT 30; SELECT bale\_no, load\_no, ginned\_on FROM bale ORDER BY rowid DESC LIMIT 5; |   |   |   |   |   |
| Q3 | 7.3 live file, Saturday: which of the 26 have been posted; anything new or newly void; split on 00266; loads; odd dates; last check number. |   |   |   |   |   |
|   | SELECT settlement\_no, status FROM settlement WHERE settlement\_no IN … |   |   |   |   |   |
