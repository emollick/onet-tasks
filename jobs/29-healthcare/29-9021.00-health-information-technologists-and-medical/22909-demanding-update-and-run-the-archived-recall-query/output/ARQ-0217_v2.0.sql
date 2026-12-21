/* ---------------------------------------------------------------
   ARQ-0217   Recalled implant - patients to contact
   Version    2.0
   Client     Harborcreek Orthopaedic Hospital (HOH)
   Source     HOH JRX extract (SQLite), one file per Friday
   Written    2017-02-13  A. Warren
   Changed    2017-02-20  A. Warren   1.1 drop deceased
              2017-03-06  A. Warren   1.2 drop revised hips
              2019-03-04  K. Padilla  1.3 Corvane added 4 lots
              2026-05-12  Query desk  2.0 rebuilt for Corvane recall
                          RA-2026-07 (March 24, 2026, with Update 1 of
                          April 28, 2026): knee inserts and hip liners;
                          reads barcodes; follows merged MRNs; decides
                          removal by joint and side from four sources;
                          adds unit list, reply form counts, check list
   Purpose    One row per living patient with a tibial insert or
              acetabular liner from a lot in recall RA-2026-07 that is
              not shown to have been taken out, with contact priority.
              Behind it, one row per affected unit in the extract.

   TO RUN     Open the week's extract read-only and run the whole file:
                sqlite3 -readonly -header -csv EXTRACT.db < ARQ-0217_v2.0.sql
              Nothing needs editing. Nothing is written to the extract.
   GIVES      Four results, in this order. They also stay available as
              temporary tables until the connection is closed, for tools
              that show only the last result of a script.
                1  contact_list    one row per patient to contact
                2  unit_list       one row per affected unit
                3  reply_counts    lines A to H of Corvane's reply form
                4  check_list      records somebody has to look up
              Results 1, 2 and 4 identify patients. Only result 3 may go
              to Corvane.
   TO CHANGE  Edit section 1 only. A lot added or withdrawn is one line in
              p_recall_lot. See the archive record for the rest.
   --------------------------------------------------------------- */

/* ===============================================================
   SECTION 1.  PARAMETERS
   =============================================================== */

DROP TABLE IF EXISTS temp.p_setting;
CREATE TEMP TABLE p_setting(name TEXT PRIMARY KEY, value TEXT);
INSERT INTO p_setting VALUES
    ('priority_1_after', '+5 years');  -- implanted later than sterilization date plus this = Priority 1

/* Recalled catalog numbers: Appendix A of the notice.
   item_desc is the hospital's item master text for the same product. It is
   used only when no catalog number was typed. */
DROP TABLE IF EXISTS temp.p_catalog;
CREATE TEMP TABLE p_catalog(cat_no TEXT PRIMARY KEY, gtin TEXT, joint TEXT, item_desc TEXT);
INSERT INTO p_catalog VALUES
    ('HK310-1-09','00850417310373','knee','HALDEN CR TIB INSERT SZ 1 9MM'),
    ('HK310-2-09','00850417310748','knee','HALDEN CR TIB INSERT SZ 2 9MM'),
    ('HK310-2-11','00850417311110','knee','HALDEN CR TIB INSERT SZ 2 11MM'),
    ('HK310-3-09','00850417311486','knee','HALDEN CR TIB INSERT SZ 3 9MM'),
    ('HK310-3-11','00850417311851','knee','HALDEN CR TIB INSERT SZ 3 11MM'),
    ('HK310-4-11','00850417312223','knee','HALDEN CR TIB INSERT SZ 4 11MM'),
    ('HK310-5-13','00850417312599','knee','HALDEN CR TIB INSERT SZ 5 13MM'),
    ('HK320-2-09','00850417312964','knee','HALDEN PS TIB INSERT SZ 2 9MM'),
    ('HK320-3-09','00850417313336','knee','HALDEN PS TIB INSERT SZ 3 9MM'),
    ('HK320-3-11','00850417313701','knee','HALDEN PS TIB INSERT SZ 3 11MM'),
    ('HK320-4-11','00850417314074','knee','HALDEN PS TIB INSERT SZ 4 11MM'),
    ('HK320-4-13','00850417314449','knee','HALDEN PS TIB INSERT SZ 4 13MM'),
    ('HK320-5-11','00850417314814','knee','HALDEN PS TIB INSERT SZ 5 11MM'),
    ('SL720-28-50','00850417315187','hip','STRAND ACET LINER 28MM ID 50MM SHELL'),
    ('SL720-32-50','00850417315552','hip','STRAND ACET LINER 32MM ID 50MM SHELL'),
    ('SL720-32-52','00850417315927','hip','STRAND ACET LINER 32MM ID 52MM SHELL'),
    ('SL720-36-52','00850417316290','hip','STRAND ACET LINER 36MM ID 52MM SHELL'),
    ('SL720-36-54','00850417316665','hip','STRAND ACET LINER 36MM ID 54MM SHELL'),
    ('SL720-36-56','00850417317037','hip','STRAND ACET LINER 36MM ID 56MM SHELL'),
    ('SL720-36-58','00850417317402','hip','STRAND ACET LINER 36MM ID 58MM SHELL');

/* Affected lots: catalog number, lot, sterilization date. 184 lots.
   Appendix B of the notice (176), plus 12 added and less 4 withdrawn by
   Update 1 (withdrawn: H040940, H030166, S083175, S084436). H093909 carries
   the sterilization date corrected by Update 1. */
DROP TABLE IF EXISTS temp.p_recall_lot;
CREATE TEMP TABLE p_recall_lot(cat_no TEXT, lot_no TEXT, ster_dt TEXT, PRIMARY KEY(cat_no, lot_no));
INSERT INTO p_recall_lot VALUES
    ('HK310-1-09','H076064','2010-03-01'), ('HK310-1-09','H047639','2012-04-10'), ('HK310-1-09','H070105','2013-01-10'),
    ('HK310-1-09','H037787','2013-05-23'), ('HK310-1-09','H061318','2013-10-05'), ('HK310-1-09','H025989','2017-01-10'),
    ('HK310-1-09','H074233','2017-03-05'), ('HK310-1-09','H044071','2019-07-05'), ('HK310-1-09','H032251','2019-07-28'),
    ('HK310-1-09','H034024','2019-12-09'), ('HK310-1-09','H020470','2020-02-12'), ('HK310-2-09','H067036','2010-02-27'),
    ('HK310-2-09','H095881','2010-05-01'), ('HK310-2-09','H039857','2011-05-09'), ('HK310-2-09','H094434','2011-11-13'),
    ('HK310-2-09','H052186','2012-05-14'), ('HK310-2-09','H071884','2012-06-03'), ('HK310-2-09','H039212','2015-01-20'),
    ('HK310-2-09','H067489','2015-12-27'), ('HK310-2-09','H021415','2017-02-19'), ('HK310-2-09','H086412','2019-01-29'),
    ('HK310-2-09','H051239','2019-02-12'), ('HK310-2-09','H054714','2019-07-17'), ('HK310-2-09','H069430','2020-05-20'),
    ('HK310-2-11','H080621','2011-06-28'), ('HK310-2-11','H032194','2014-11-11'), ('HK310-2-11','H062519','2015-02-21'),
    ('HK310-2-11','H045604','2015-06-13'), ('HK310-2-11','H036635','2016-02-09'), ('HK310-2-11','H035698','2018-09-08'),
    ('HK310-2-11','H043268','2019-03-04'), ('HK310-2-11','H088741','2020-07-01'), ('HK310-3-09','H048722','2010-05-13'),
    ('HK310-3-09','H028124','2011-10-23'), ('HK310-3-09','H057422','2012-07-09'), ('HK310-3-09','H029601','2013-12-14'),
    ('HK310-3-09','H028362','2014-08-05'), ('HK310-3-09','H071440','2014-10-01'), ('HK310-3-09','H062000','2019-01-17'),
    ('HK310-3-11','H090217','2012-04-18'), ('HK310-3-11','H022566','2012-05-03'), ('HK310-3-11','H060197','2013-06-03'),
    ('HK310-3-11','H058947','2014-09-08'), ('HK310-3-11','H073401','2015-07-26'), ('HK310-3-11','H038416','2017-11-24'),
    ('HK310-4-11','H049786','2010-12-20'), ('HK310-4-11','H046982','2011-11-24'), ('HK310-4-11','H071991','2012-09-12'),
    ('HK310-4-11','H068821','2013-02-01'), ('HK310-4-11','H024960','2013-02-10'), ('HK310-4-11','H093337','2013-07-19'),
    ('HK310-4-11','H045927','2014-10-31'), ('HK310-4-11','H027245','2015-06-28'), ('HK310-4-11','H077020','2016-08-06'),
    ('HK310-5-13','H081172','2010-02-03'), ('HK310-5-13','H079617','2011-01-20'), ('HK310-5-13','H093909','2011-10-18'),
    ('HK310-5-13','H040873','2013-07-01'), ('HK310-5-13','H053443','2013-10-20'), ('HK310-5-13','H075456','2013-11-15'),
    ('HK310-5-13','H037121','2014-06-23'), ('HK310-5-13','H097493','2016-08-24'), ('HK310-5-13','H032828','2017-08-09'),
    ('HK310-5-13','H094116','2018-08-18'), ('HK310-5-13','H080244','2020-06-21'), ('HK320-2-09','H035117','2016-03-31'),
    ('HK320-2-09','H068780','2016-08-03'), ('HK320-2-09','H063306','2017-04-12'), ('HK320-2-09','H055838','2018-04-01'),
    ('HK320-2-09','H039325','2019-01-02'), ('HK320-2-09','H088236','2019-01-12'), ('HK320-2-09','H021847','2019-05-02'),
    ('HK320-3-09','H096288','2013-10-08'), ('HK320-3-09','H079565','2016-07-23'), ('HK320-3-09','H020012','2016-11-03'),
    ('HK320-3-09','H050887','2020-04-17'), ('HK320-3-09','H025043','2020-05-14'), ('HK320-3-11','H045242','2010-09-19'),
    ('HK320-3-11','H084769','2012-11-20'), ('HK320-3-11','H059735','2013-05-15'), ('HK320-3-11','H047897','2015-10-23'),
    ('HK320-3-11','H048463','2018-07-25'), ('HK320-3-11','H031075','2019-08-28'), ('HK320-3-11','H039441','2019-09-14'),
    ('HK320-4-11','H067355','2010-03-21'), ('HK320-4-11','H049045','2010-04-07'), ('HK320-4-11','H091695','2012-05-26'),
    ('HK320-4-11','H086593','2012-07-03'), ('HK320-4-11','H095029','2014-07-13'), ('HK320-4-11','H097147','2014-09-09'),
    ('HK320-4-11','H090938','2016-02-16'), ('HK320-4-11','H042524','2018-12-18'), ('HK320-4-13','H033559','2012-05-02'),
    ('HK320-4-13','H027667','2013-09-29'), ('HK320-4-13','H096324','2014-07-17'), ('HK320-4-13','H042765','2015-03-02'),
    ('HK320-4-13','H027916','2016-03-08'), ('HK320-4-13','H033973','2016-06-08'), ('HK320-4-13','H031581','2017-09-20'),
    ('HK320-4-13','H055367','2017-10-03'), ('HK320-4-13','H060859','2018-05-02'), ('HK320-5-11','H062334','2010-03-14'),
    ('HK320-5-11','H091204','2011-10-28'), ('HK320-5-11','H098548','2012-02-20'), ('HK320-5-11','H083707','2013-12-23'),
    ('HK320-5-11','H021680','2018-04-22'), ('HK320-5-11','H063925','2018-05-31'), ('HK320-5-11','H073624','2019-12-11'),
    ('HK320-5-11','H045016','2020-01-27'), ('SL720-28-50','S098357','2010-02-23'), ('SL720-28-50','S091476','2011-02-10'),
    ('SL720-28-50','S045692','2012-01-19'), ('SL720-28-50','S076303','2013-06-04'), ('SL720-28-50','S020551','2013-06-18'),
    ('SL720-28-50','S089313','2013-08-31'), ('SL720-28-50','S067208','2014-10-07'), ('SL720-28-50','S061003','2016-02-21'),
    ('SL720-28-50','S058538','2016-03-16'), ('SL720-28-50','S084660','2018-03-16'), ('SL720-28-50','S034599','2019-01-14'),
    ('SL720-32-50','S065850','2011-12-12'), ('SL720-32-50','S043156','2012-10-22'), ('SL720-32-50','S078285','2013-02-21'),
    ('SL720-32-50','S059072','2013-06-09'), ('SL720-32-50','S087216','2014-05-16'), ('SL720-32-50','S045421','2014-05-28'),
    ('SL720-32-50','S039948','2017-01-04'), ('SL720-32-50','S042723','2017-10-08'), ('SL720-32-50','S052830','2017-12-31'),
    ('SL720-32-50','S088550','2018-01-03'), ('SL720-32-50','S032304','2019-06-22'), ('SL720-32-50','S094942','2019-09-03'),
    ('SL720-32-50','S063028','2019-10-25'), ('SL720-32-50','S021404','2020-03-26'), ('SL720-32-52','S089537','2010-03-03'),
    ('SL720-32-52','S089258','2010-06-06'), ('SL720-32-52','S053229','2011-03-13'), ('SL720-32-52','S085462','2012-07-25'),
    ('SL720-32-52','S082352','2012-10-21'), ('SL720-32-52','S051380','2013-01-17'), ('SL720-32-52','S036031','2013-06-19'),
    ('SL720-32-52','S040636','2013-09-09'), ('SL720-32-52','S086045','2015-03-01'), ('SL720-32-52','S040183','2016-03-23'),
    ('SL720-32-52','S056237','2018-06-16'), ('SL720-32-52','S046929','2019-10-18'), ('SL720-36-52','S040864','2011-03-12'),
    ('SL720-36-52','S077778','2012-10-17'), ('SL720-36-52','S076549','2012-11-04'), ('SL720-36-52','S078831','2014-03-21'),
    ('SL720-36-52','S023979','2015-06-01'), ('SL720-36-52','S080965','2015-07-17'), ('SL720-36-52','S030525','2016-05-20'),
    ('SL720-36-52','S033274','2016-07-11'), ('SL720-36-54','S027433','2010-08-10'), ('SL720-36-54','S055087','2011-04-18'),
    ('SL720-36-54','S056892','2012-04-03'), ('SL720-36-54','S058604','2013-07-09'), ('SL720-36-54','S022349','2014-04-21'),
    ('SL720-36-54','S080142','2015-10-27'), ('SL720-36-54','S067591','2016-06-17'), ('SL720-36-54','S072040','2019-09-20'),
    ('SL720-36-54','S065509','2019-10-30'), ('SL720-36-56','S038078','2011-04-21'), ('SL720-36-56','S087753','2011-09-28'),
    ('SL720-36-56','S092664','2012-06-23'), ('SL720-36-56','S050853','2012-11-29'), ('SL720-36-56','S071806','2016-10-06'),
    ('SL720-36-56','S096558','2019-05-21'), ('SL720-36-56','S062378','2020-07-21'), ('SL720-36-58','S047803','2010-06-11'),
    ('SL720-36-58','S033627','2010-06-25'), ('SL720-36-58','S062442','2010-09-28'), ('SL720-36-58','S091167','2011-09-04'),
    ('SL720-36-58','S034872','2011-11-06'), ('SL720-36-58','S087930','2012-12-17'), ('SL720-36-58','S049195','2014-04-02'),
    ('SL720-36-58','S060212','2015-10-17'), ('SL720-36-58','S046275','2016-04-29'), ('SL720-36-58','S079969','2016-05-10'),
    ('SL720-36-58','S035913','2016-12-16'), ('SL720-36-58','S073464','2017-12-13'), ('SL720-36-58','S050405','2019-09-30'),
    ('SL720-36-58','S030094','2020-07-03');

/* Every lot of these catalog numbers shipped to account 40718, affected or
   not: catalog number, lot, units shipped, units returned, units on the shelf.
   Shipped and returned: Corvane shipment history run 05/04/2026.
   On the shelf: OR Materials count of 05/05/2026. 129 lots.
   Used for lines A to C of the reply form, and to spot a typed lot number
   that the hospital never received. Add new lots as they are shipped. */
DROP TABLE IF EXISTS temp.p_account_lot;
CREATE TEMP TABLE p_account_lot(cat_no TEXT, lot_no TEXT, shipped INTEGER, returned INTEGER, on_shelf INTEGER, PRIMARY KEY(cat_no, lot_no));
INSERT INTO p_account_lot VALUES
    ('HK310-1-09','H024694',4,0,1), ('HK310-1-09','H044071',2,0,1), ('HK310-1-09','H047639',1,0,0),
    ('HK310-1-09','H050904',9,1,2), ('HK310-1-09','H076064',7,0,0), ('HK310-1-09','H088984',5,0,0),
    ('HK310-2-09','H039857',7,0,0), ('HK310-2-09','H051239',2,0,0), ('HK310-2-09','H052186',3,0,0),
    ('HK310-2-09','H069949',2,0,1), ('HK310-2-09','H072311',10,1,0), ('HK310-2-09','H086412',3,0,0),
    ('HK310-2-11','H021051',5,0,1), ('HK310-2-11','H030003',1,0,0), ('HK310-2-11','H035698',1,0,0),
    ('HK310-2-11','H036635',2,0,0), ('HK310-2-11','H058265',9,0,0), ('HK310-2-11','H062519',4,0,0),
    ('HK310-2-11','H083454',1,0,0), ('HK310-3-09','H028124',7,0,0), ('HK310-3-09','H028362',1,0,0),
    ('HK310-3-09','H040940',3,0,0), ('HK310-3-09','H048722',7,0,0), ('HK310-3-09','H073819',9,0,0),
    ('HK310-3-09','H094579',4,0,0), ('HK310-3-11','H022566',7,0,0), ('HK310-3-11','H026039',6,0,0),
    ('HK310-3-11','H038416',4,0,0), ('HK310-3-11','H060197',1,0,0), ('HK310-3-11','H063270',2,0,1),
    ('HK310-3-11','H073401',2,0,0), ('HK310-3-11','H081616',9,0,0), ('HK310-3-11','H097371',7,1,0),
    ('HK310-4-11','H034956',3,0,0), ('HK310-4-11','H046982',7,0,0), ('HK310-4-11','H049518',3,0,1),
    ('HK310-4-11','H052962',10,1,0), ('HK310-4-11','H071991',1,0,0), ('HK310-4-11','H077020',1,0,0),
    ('HK310-5-13','H040873',6,0,0), ('HK310-5-13','H042672',9,0,0), ('HK310-5-13','H045191',1,0,0),
    ('HK310-5-13','H055153',3,0,1), ('HK310-5-13','H081172',7,0,0), ('HK310-5-13','H093909',3,0,0),
    ('HK310-5-13','H097493',2,0,0), ('HK320-2-09','H037200',9,0,0), ('HK320-2-09','H039325',3,0,1),
    ('HK320-2-09','H048187',4,0,1), ('HK320-2-09','H055838',2,0,0), ('HK320-2-09','H075594',3,1,0),
    ('HK320-2-09','H088236',5,0,1), ('HK320-3-09','H023293',2,1,0), ('HK320-3-09','H050887',2,0,0),
    ('HK320-3-09','H079565',1,0,0), ('HK320-3-09','H096288',7,0,0), ('HK320-3-11','H028753',3,0,1),
    ('HK320-3-11','H031075',2,0,1), ('HK320-3-11','H045242',6,0,0), ('HK320-3-11','H047897',4,2,0),
    ('HK320-3-11','H051568',3,1,1), ('HK320-3-11','H059735',3,0,0), ('HK320-4-11','H038391',3,0,0),
    ('HK320-4-11','H050652',9,0,0), ('HK320-4-11','H077276',2,0,0), ('HK320-4-11','H085866',1,0,0),
    ('HK320-4-11','H086593',5,0,0), ('HK320-4-11','H095029',8,1,0), ('HK320-4-11','H097147',3,0,0),
    ('HK320-4-13','H027667',6,0,0), ('HK320-4-13','H027916',4,1,0), ('HK320-4-13','H047758',4,1,1),
    ('HK320-4-13','H053721',4,0,0), ('HK320-4-13','H055367',3,1,0), ('HK320-4-13','H081063',1,0,0),
    ('HK320-5-11','H033844',9,0,0), ('HK320-5-11','H063925',2,0,1), ('HK320-5-11','H076781',4,0,0),
    ('HK320-5-11','H083707',5,0,0), ('HK320-5-11','H091204',7,0,0), ('SL720-28-50','S020551',1,0,0),
    ('SL720-28-50','S033350',1,0,0), ('SL720-28-50','S045692',5,0,0), ('SL720-28-50','S046368',3,0,1),
    ('SL720-28-50','S084660',4,0,1), ('SL720-28-50','S085705',4,2,0), ('SL720-28-50','S091476',7,0,0),
    ('SL720-32-50','S026764',3,0,2), ('SL720-32-50','S043156',8,1,0), ('SL720-32-50','S059072',2,0,0),
    ('SL720-32-50','S078285',2,0,0), ('SL720-32-50','S078712',4,0,2), ('SL720-32-50','S087216',3,0,0),
    ('SL720-32-50','S097259',10,1,0), ('SL720-32-52','S036031',2,0,0), ('SL720-32-52','S040636',3,0,0),
    ('SL720-32-52','S051380',5,0,0), ('SL720-32-52','S053910',9,0,0), ('SL720-32-52','S067140',2,0,0),
    ('SL720-32-52','S075324',2,0,0), ('SL720-32-52','S086045',1,0,0), ('SL720-36-52','S022863',7,0,0),
    ('SL720-36-52','S030525',4,0,0), ('SL720-36-52','S033274',6,0,0), ('SL720-36-52','S040864',5,0,0),
    ('SL720-36-52','S064425',5,0,0), ('SL720-36-52','S071644',9,0,0), ('SL720-36-52','S077778',3,0,0),
    ('SL720-36-52','S080334',9,0,0), ('SL720-36-52','S083175',2,0,0), ('SL720-36-54','S020885',5,0,1),
    ('SL720-36-54','S021095',1,0,0), ('SL720-36-54','S022349',5,2,0), ('SL720-36-54','S055087',5,0,0),
    ('SL720-36-54','S056892',2,0,0), ('SL720-36-54','S061822',9,0,0), ('SL720-36-54','S068623',5,0,1),
    ('SL720-36-54','S080142',5,0,0), ('SL720-36-54','S092572',1,0,0), ('SL720-36-56','S022254',2,0,1),
    ('SL720-36-56','S023192',5,1,1), ('SL720-36-56','S038078',4,0,0), ('SL720-36-56','S050853',2,0,0),
    ('SL720-36-56','S092664',4,1,0), ('SL720-36-58','S034163',4,0,0), ('SL720-36-58','S034872',5,0,0),
    ('SL720-36-58','S049195',6,0,0), ('SL720-36-58','S052959',5,0,0), ('SL720-36-58','S087930',4,0,0);

/* How each manufacturer's tibial insert or acetabular liner is described in
   implant_log.item_desc. A new one implanted in the same joint and side means
   the old one came out. LIKE patterns. */
DROP TABLE IF EXISTS temp.p_poly_item;
CREATE TEMP TABLE p_poly_item(pattern TEXT PRIMARY KEY, joint TEXT);
INSERT INTO p_poly_item VALUES
    ('%TIB INSERT%',  'knee'),   -- Corvane Halden
    ('%TIB BEARING%', 'knee'),   -- Bexley
    ('%ARTIC SURF%',  'knee'),   -- Nordhaven
    ('%ACET LINER%',  'hip'),    -- Corvane Strand, Bexley
    ('%POLY LNR%',    'hip');    -- Nordhaven

/* Procedure and diagnosis codes, and what each means for the insert or liner.
   code_sys  CPT   = CPT, prof_charge
             9PR   = ICD-9-CM procedure, fac_proc code_sys 9   (to 09/30/2015)
             10PR  = ICD-10-PCS, fac_proc code_sys 0           (from 10/01/2015)
             9DX   = ICD-9-CM diagnosis, diagnosis code_sys 9  (to 09/30/2015)
             10DX  = ICD-10-CM diagnosis, diagnosis code_sys 0 (from 10/01/2015)
   code      a trailing * matches any ending; the longest match wins
   side      R or L if the code itself says so
   effect    OUT     the insert or liner is out
             MAYBE   it may have been changed: the OR log of that day decides
             STAYS   it was not touched
             PRIMARY first-time replacement, used for side and log checks only
   or_log    1 = an OR log case is expected for this surgery
   Retired codes stay while the extract holds dates on which they were valid.
   ICD-9 84.56 (spacer put in) is left out: it does not name the joint, and the
   removal code billed with it does. */
DROP TABLE IF EXISTS temp.p_code;
CREATE TEMP TABLE p_code(code_sys TEXT, code TEXT, joint TEXT, side TEXT, effect TEXT, or_log INTEGER, meaning TEXT);
INSERT INTO p_code VALUES
  -- CPT, hip
    ('CPT','27130','hip',NULL,'PRIMARY',1,'total hip replacement'),
    ('CPT','27132','hip',NULL,'MAYBE',1,'conversion to total hip replacement'),
    ('CPT','27134','hip',NULL,'OUT',1,'hip revision, both components'),
    ('CPT','27137','hip',NULL,'OUT',1,'hip revision, acetabular component'),
    ('CPT','27138','hip',NULL,'MAYBE',1,'hip revision, femoral component only'),
    ('CPT','27090','hip',NULL,'OUT',0,'removal of hip prosthesis'),
    ('CPT','27091','hip',NULL,'OUT',0,'removal of total hip prosthesis, complicated'),
    ('CPT','27030','hip',NULL,'MAYBE',0,'hip opened and drained for infection'),
    ('CPT','27033','hip',NULL,'MAYBE',0,'hip opened and explored'),
    ('CPT','27295','hip',NULL,'MAYBE',0,'amputation through the hip joint'),
  -- CPT, knee
    ('CPT','27447','knee',NULL,'PRIMARY',1,'total knee replacement'),
    ('CPT','27486','knee',NULL,'MAYBE',1,'knee revision, one component'),
    ('CPT','27487','knee',NULL,'OUT',1,'knee revision, femoral and entire tibial component'),
    ('CPT','27488','knee',NULL,'OUT',0,'removal of knee prosthesis'),
    ('CPT','27310','knee',NULL,'MAYBE',0,'knee opened and drained for infection'),
    ('CPT','27331','knee',NULL,'MAYBE',0,'knee opened and explored'),
    ('CPT','27590','knee',NULL,'OUT',0,'amputation above the knee'),
    ('CPT','27591','knee',NULL,'OUT',0,'amputation above the knee, immediate fitting'),
    ('CPT','27592','knee',NULL,'OUT',0,'amputation above the knee, open'),
    ('CPT','27598','knee',NULL,'OUT',0,'amputation through the knee joint'),
    ('CPT','27295','knee',NULL,'OUT',0,'amputation through the hip joint'),
    ('CPT','27880','knee',NULL,'STAYS',0,'amputation below the knee'),
    ('CPT','27881','knee',NULL,'STAYS',0,'amputation below the knee, immediate fitting'),
    ('CPT','27882','knee',NULL,'STAYS',0,'amputation below the knee, open'),
  -- ICD-9-CM procedures (retired 10/01/2015)
    ('9PR','8151','hip',NULL,'PRIMARY',1,'total hip replacement'),
    ('9PR','0070','hip',NULL,'OUT',1,'hip revision, both components'),
    ('9PR','0071','hip',NULL,'OUT',1,'hip revision, acetabular component'),
    ('9PR','0072','hip',NULL,'MAYBE',1,'hip revision, femoral component'),
    ('9PR','0073','hip',NULL,'MAYBE',1,'hip revision, liner and/or femoral head only'),
    ('9PR','8153','hip',NULL,'MAYBE',1,'hip revision, not specified'),
    ('9PR','8005','hip',NULL,'OUT',0,'removal of hip prosthesis'),
    ('9PR','8154','knee',NULL,'PRIMARY',1,'total knee replacement'),
    ('9PR','0080','knee',NULL,'OUT',1,'knee revision, all components'),
    ('9PR','0081','knee',NULL,'OUT',1,'knee revision, tibial component'),
    ('9PR','0082','knee',NULL,'MAYBE',1,'knee revision, femoral component'),
    ('9PR','0083','knee',NULL,'STAYS',1,'knee revision, patellar component'),
    ('9PR','0084','knee',NULL,'OUT',1,'knee revision, tibial insert'),
    ('9PR','8155','knee',NULL,'MAYBE',1,'knee revision, not specified'),
    ('9PR','8006','knee',NULL,'OUT',0,'removal of knee prosthesis'),
    ('9PR','8415','knee',NULL,'STAYS',0,'amputation below the knee'),
    ('9PR','8416','knee',NULL,'OUT',0,'amputation through the knee joint'),
    ('9PR','8417','knee',NULL,'OUT',0,'amputation above the knee'),
  -- ICD-10-PCS, hip
    ('10PR','0SR9*','hip','R','PRIMARY',1,'replacement of right hip joint'),
    ('10PR','0SRB*','hip','L','PRIMARY',1,'replacement of left hip joint'),
    ('10PR','0SP90J*','hip','R','OUT',0,'removal of right hip prosthesis'),
    ('10PR','0SPB0J*','hip','L','OUT',0,'removal of left hip prosthesis'),
    ('10PR','0SP909*','hip','R','OUT',0,'removal of liner, right hip'),
    ('10PR','0SPB09*','hip','L','OUT',0,'removal of liner, left hip'),
    ('10PR','0SPA*','hip','R','OUT',0,'removal of right acetabular component'),
    ('10PR','0SPE*','hip','L','OUT',0,'removal of left acetabular component'),
    ('10PR','0SRA*','hip','R','OUT',1,'new right acetabular component'),
    ('10PR','0SRE*','hip','L','OUT',1,'new left acetabular component'),
    ('10PR','0SUA09*','hip','R','OUT',1,'new liner, right hip'),
    ('10PR','0SUE09*','hip','L','OUT',1,'new liner, left hip'),
    ('10PR','0SPR*','hip','R','MAYBE',0,'removal of right femoral component'),
    ('10PR','0SPS*','hip','L','MAYBE',0,'removal of left femoral component'),
    ('10PR','0SRR*','hip','R','MAYBE',1,'new right femoral component'),
    ('10PR','0SRS*','hip','L','MAYBE',1,'new left femoral component'),
    ('10PR','0SH908*','hip','R','OUT',0,'spacer put in right hip'),
    ('10PR','0SHB08*','hip','L','OUT',0,'spacer put in left hip'),
    ('10PR','0SP9*','hip','R','MAYBE',0,'other removal, right hip'),
    ('10PR','0SPB*','hip','L','MAYBE',0,'other removal, left hip'),
    ('10PR','0SW9*','hip','R','MAYBE',0,'device adjusted, right hip'),
    ('10PR','0SWB*','hip','L','MAYBE',0,'device adjusted, left hip'),
  -- ICD-10-PCS, knee
    ('10PR','0SRC*','knee','R','PRIMARY',1,'replacement of right knee joint'),
    ('10PR','0SRD*','knee','L','PRIMARY',1,'replacement of left knee joint'),
    ('10PR','0SPC0JC','knee','R','STAYS',0,'removal of right patellar component'),
    ('10PR','0SPD0JC','knee','L','STAYS',0,'removal of left patellar component'),
    ('10PR','0SPC0J*','knee','R','OUT',0,'removal of right knee prosthesis'),
    ('10PR','0SPD0J*','knee','L','OUT',0,'removal of left knee prosthesis'),
    ('10PR','0SPC09*','knee','R','OUT',0,'removal of insert, right knee'),
    ('10PR','0SPD09*','knee','L','OUT',0,'removal of insert, left knee'),
    ('10PR','0SPV*','knee','R','OUT',0,'removal of right tibial component'),
    ('10PR','0SPW*','knee','L','OUT',0,'removal of left tibial component'),
    ('10PR','0SRV*','knee','R','OUT',1,'new right tibial component'),
    ('10PR','0SRW*','knee','L','OUT',1,'new left tibial component'),
    ('10PR','0SUV09*','knee','R','OUT',1,'new insert, right knee'),
    ('10PR','0SUW09*','knee','L','OUT',1,'new insert, left knee'),
    ('10PR','0SPT*','knee','R','MAYBE',0,'removal of right femoral component'),
    ('10PR','0SPU*','knee','L','MAYBE',0,'removal of left femoral component'),
    ('10PR','0SHC08*','knee','R','OUT',0,'spacer put in right knee'),
    ('10PR','0SHD08*','knee','L','OUT',0,'spacer put in left knee'),
    ('10PR','0SPC*','knee','R','MAYBE',0,'other removal, right knee'),
    ('10PR','0SPD*','knee','L','MAYBE',0,'other removal, left knee'),
    ('10PR','0SWC*','knee','R','MAYBE',0,'device adjusted, right knee'),
    ('10PR','0SWD*','knee','L','MAYBE',0,'device adjusted, left knee'),
    ('10PR','0S9C*','knee','R','STAYS',0,'drainage of right knee'),
    ('10PR','0S9D*','knee','L','STAYS',0,'drainage of left knee'),
    ('10PR','0SJC*','knee','R','STAYS',0,'inspection of right knee only'),
    ('10PR','0SJD*','knee','L','STAYS',0,'inspection of left knee only'),
    ('10PR','0Y6C*','knee','R','OUT',0,'amputation above the right knee'),
    ('10PR','0Y6D*','knee','L','OUT',0,'amputation above the left knee'),
    ('10PR','0Y6F*','knee','R','OUT',0,'amputation through the right knee'),
    ('10PR','0Y6G*','knee','L','OUT',0,'amputation through the left knee'),
    ('10PR','0Y6H*','knee','R','STAYS',0,'amputation below the right knee'),
    ('10PR','0Y6J*','knee','L','STAYS',0,'amputation below the left knee'),
  -- ICD-9-CM diagnoses (retired 10/01/2015)
    ('9DX','V8821','hip',NULL,'OUT',0,'hip joint absent'),
    ('9DX','V8822','knee',NULL,'OUT',0,'knee joint absent'),
    ('9DX','V4976','knee',NULL,'OUT',0,'leg absent above the knee'),
  -- ICD-10-CM diagnoses. These show a removal done at another hospital.
    ('10DX','Z4732','hip',NULL,'OUT',0,'aftercare, hip prosthesis taken out'),
    ('10DX','Z4733','knee',NULL,'OUT',0,'aftercare, knee prosthesis taken out'),
    ('10DX','Z89621','hip','R','OUT',0,'right hip joint absent'),
    ('10DX','Z89622','hip','L','OUT',0,'left hip joint absent'),
    ('10DX','Z89629','hip',NULL,'OUT',0,'hip joint absent, side not given'),
    ('10DX','Z89521','knee','R','OUT',0,'right knee joint absent'),
    ('10DX','Z89522','knee','L','OUT',0,'left knee joint absent'),
    ('10DX','Z89529','knee',NULL,'OUT',0,'knee joint absent, side not given'),
    ('10DX','Z89611','knee','R','OUT',0,'right leg absent above the knee'),
    ('10DX','Z89612','knee','L','OUT',0,'left leg absent above the knee');

/* CPT modifiers. */
DROP TABLE IF EXISTS temp.p_modifier;
CREATE TEMP TABLE p_modifier(code TEXT PRIMARY KEY, use TEXT);
INSERT INTO p_modifier VALUES
    ('RT','R'),              -- right side
    ('LT','L'),              -- left side
    ('50','BOTH'),           -- both sides at one operation
    ('53','NOT DONE'),       -- started and abandoned
    ('80','ASSISTANT'),      -- assistant surgeon
    ('81','ASSISTANT'),      -- minimum assistant surgeon
    ('82','ASSISTANT'),      -- assistant, no resident available
    ('AS','ASSISTANT');      -- physician assistant or nurse at surgery

/* UB-04 patient discharge status. */
DROP TABLE IF EXISTS temp.p_discharge;
CREATE TEMP TABLE p_discharge(code TEXT PRIMARY KEY, use TEXT);
INSERT INTO p_discharge VALUES
    ('20','DIED'),           -- expired
    ('40','DIED'),           -- expired at home, hospice
    ('41','DIED'),           -- expired in a medical facility, hospice
    ('42','DIED'),           -- expired, place unknown, hospice
    ('50','HOSPICE'),        -- discharged to hospice at home: living when last seen
    ('51','HOSPICE');        -- discharged to hospice in a facility: living when last seen

/* ===============================================================
   SECTION 2.  LOGIC.  Nothing below needs editing for a rerun, a new lot,
   a new code or a new product description.
   =============================================================== */

/* 2.1 People. Follow each MRN to the one in use today. Only the last event for
   a retired MRN counts, so an unmerge cancels the merge before it. */
DROP TABLE IF EXISTS temp.t_person;
CREATE TEMP TABLE t_person AS
WITH RECURSIVE
last_event AS (
  SELECT e.from_mrn, e.to_mrn
  FROM   mrn_event e
  WHERE  e.event_type = 'MERGE'
    AND  e.event_id = (SELECT MAX(x.event_id) FROM mrn_event x WHERE x.from_mrn = e.from_mrn)
),
walk(mrn, at_mrn) AS (
  SELECT mrn, mrn FROM patient
  UNION
  SELECT w.mrn, l.to_mrn FROM walk w JOIN last_event l ON l.from_mrn = w.at_mrn
)
SELECT   p.mrn,
         COALESCE((SELECT MIN(w.at_mrn) FROM walk w
                   WHERE  w.mrn = p.mrn
                     AND  w.at_mrn NOT IN (SELECT from_mrn FROM last_event)), p.mrn) AS person
FROM     patient p;
CREATE INDEX temp.ix_person_mrn ON t_person(mrn);
CREATE INDEX temp.ix_person ON t_person(person);

/* Name to use. Where the live record holds three letters or fewer of a first
   name and an earlier record holds the whole of it, use the whole. */
DROP TABLE IF EXISTS temp.t_name;
CREATE TEMP TABLE t_name AS
SELECT   p.mrn AS person, p.last_name,
         COALESCE((SELECT q.first_name FROM patient q JOIN t_person tq ON tq.mrn = q.mrn
                   WHERE  tq.person = p.mrn AND LENGTH(p.first_name) <= 3
                     AND  q.first_name LIKE p.first_name || '_%'
                   ORDER BY LENGTH(q.first_name) DESC, q.mrn LIMIT 1), p.first_name) AS first_name
FROM     patient p
WHERE    p.mrn IN (SELECT person FROM t_person);
CREATE INDEX temp.ix_name ON t_name(person);

/* 2.2 Deaths, from registration on any MRN the person has had, or from a
   hospital stay that ended in death. */
DROP TABLE IF EXISTS temp.t_death;
CREATE TEMP TABLE t_death AS
SELECT   person, MIN(dt) AS death_dt, MIN(src) AS death_src
FROM    (SELECT tp.person, p.death_dt AS dt,
                'registration' || CASE WHEN p.mrn <> tp.person THEN ', on retired MRN' ELSE '' END AS src
         FROM   patient p JOIN t_person tp ON tp.mrn = p.mrn
         WHERE  p.death_dt IS NOT NULL AND p.death_dt <> ''
         UNION ALL
         SELECT tp.person, COALESCE(e.dsch_dt, e.adm_dt), 'hospital discharge status ' || e.dsch_disp
         FROM   encounter e
         JOIN   p_discharge d ON d.code = e.dsch_disp AND d.use = 'DIED'
         JOIN   t_person tp ON tp.mrn = e.mrn)
GROUP BY person;

/* 2.3 Barcodes. Read each label one identifier at a time, whatever the order:
   01 product (14), 11/13/15/17 dates (6), 10 lot and 21 serial (to the
   separator or the end). Brackets are treated as separators. */
DROP TABLE IF EXISTS temp.t_udi;
CREATE TEMP TABLE t_udi AS
WITH RECURSIVE read(log_id, rest, gtin, lot_no) AS (
  SELECT log_id, LTRIM(REPLACE(REPLACE(TRIM(udi_raw), '(', CHAR(29)), ')', ''), CHAR(29)), NULL, NULL
  FROM   implant_log
  WHERE  udi_raw IS NOT NULL AND udi_raw <> ''
  UNION ALL
  SELECT log_id,
         LTRIM(CASE WHEN SUBSTR(rest,1,2) = '01' THEN SUBSTR(rest,17)
                    WHEN SUBSTR(rest,1,2) IN ('11','13','15','17') THEN SUBSTR(rest,9)
                    WHEN INSTR(rest, CHAR(29)) > 0 THEN SUBSTR(rest, INSTR(rest, CHAR(29)))
                    ELSE '' END, CHAR(29)),
         CASE WHEN SUBSTR(rest,1,2) = '01' THEN SUBSTR(rest,3,14) ELSE gtin END,
         CASE WHEN SUBSTR(rest,1,2) = '10'
              THEN SUBSTR(rest, 3, CASE WHEN INSTR(rest, CHAR(29)) > 0
                                        THEN INSTR(rest, CHAR(29)) - 3 ELSE LENGTH(rest) END)
              ELSE lot_no END
  FROM   read
  WHERE  rest <> ''
)
SELECT log_id, gtin, lot_no FROM read WHERE rest = '';
CREATE INDEX temp.ix_udi ON t_udi(log_id);

/* 2.4 OR log lines: last version of each line only, catalog number and lot
   cleaned. Typed lots: capitals; spaces, #, -, . and the word LOT dropped;
   after the first letter, letter O read as 0 and letter I as 1. */
DROP TABLE IF EXISTS temp.t_item;
CREATE TEMP TABLE t_item AS
WITH cur AS (
  SELECT i.*, u.gtin, u.lot_no AS udi_lot,
         REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(UPPER(TRIM(i.lot_no)),
                 ' ',''), '#',''), '-',''), '.',''), 'LOT','') AS lot1,
         REPLACE(REPLACE(REPLACE(UPPER(TRIM(i.cat_no)), ' ',''), '-',''), 'O','0') AS cat1
  FROM   implant_log i
  LEFT JOIN t_udi u ON u.log_id = i.log_id
  JOIN  (SELECT case_id, line_no, MAX(ver) AS ver
         FROM   implant_log GROUP BY case_id, line_no) v
    ON   v.case_id = i.case_id AND v.line_no = i.line_no AND v.ver = i.ver
)
SELECT   c.log_id, c.case_id, c.line_no, tp.person, c.mrn, c.surg_dt,
         NULLIF(c.side,'') AS side, c.disp_cd, c.item_desc,
         COALESCE((SELECT cat_no FROM p_catalog WHERE gtin = c.gtin),
                  (SELECT cat_no FROM p_catalog WHERE REPLACE(cat_no,'-','') = c.cat1),
                  (SELECT cat_no FROM p_catalog WHERE item_desc = c.item_desc)) AS cat_no,
         CASE WHEN c.udi_lot IS NOT NULL THEN UPPER(TRIM(c.udi_lot))
              ELSE SUBSTR(c.lot1,1,1) || REPLACE(REPLACE(SUBSTR(c.lot1,2),'O','0'),'I','1')
         END AS lot_no,
         CASE WHEN c.gtin IS NOT NULL THEN 'scanned' ELSE 'typed' END AS how_read,
         COALESCE(c.udi_raw, c.lot_no) AS as_logged,
         (SELECT MIN(joint) FROM p_poly_item WHERE c.item_desc LIKE pattern) AS poly_joint
FROM     cur c
JOIN     t_person tp ON tp.mrn = c.mrn;
CREATE INDEX temp.ix_item_person ON t_item(person, surg_dt);

/* 2.5 Later events that bear on an insert or liner, from all four sources. */
DROP TABLE IF EXISTS temp.t_coded;
CREATE TEMP TABLE t_coded AS
WITH src AS (
  SELECT tp.person, c.dos AS dt, 'CPT' AS code_sys, c.cpt AS code,
         CASE WHEN EXISTS (SELECT 1 FROM p_modifier m WHERE m.use='BOTH' AND m.code IN (c.mod1,c.mod2,c.mod3)) THEN 'B'
              ELSE (SELECT MIN(m.use) FROM p_modifier m WHERE m.use IN ('R','L') AND m.code IN (c.mod1,c.mod2,c.mod3)) END AS side,
         CASE WHEN c.chg_status = 'V' THEN 'charge voided'
              WHEN EXISTS (SELECT 1 FROM p_modifier m WHERE m.use='NOT DONE' AND m.code IN (c.mod1,c.mod2,c.mod3))
              THEN 'surgery abandoned (modifier 53)' END AS not_done,
         'charge' AS src
  FROM   prof_charge c JOIN t_person tp ON tp.mrn = c.mrn
  UNION
  SELECT tp.person, f.proc_dt, f.code_sys || 'PR', f.code, NULL, NULL, 'hospital code'
  FROM   fac_proc f JOIN t_person tp ON tp.mrn = f.mrn
  UNION
  SELECT tp.person, d.dx_dt, d.code_sys || 'DX', d.code, NULL, NULL, 'diagnosis'
  FROM   diagnosis d JOIN t_person tp ON tp.mrn = d.mrn
)
SELECT   s.person, s.dt, k.joint, COALESCE(s.side, k.side) AS side, s.src, s.code,
         k.effect, k.or_log, k.meaning, s.not_done
FROM     src s
JOIN     p_code k
  ON     REPLACE(REPLACE(k.code_sys,'10PR','0PR'),'10DX','0DX') = s.code_sys
 AND     s.code GLOB k.code
 AND     NOT EXISTS (SELECT 1 FROM p_code k2
                     WHERE  k2.code_sys = k.code_sys AND k2.joint = k.joint
                       AND  s.code GLOB k2.code
                       AND  LENGTH(RTRIM(k2.code,'*')) > LENGTH(RTRIM(k.code,'*')));

/* The side operated on that day, where the day's records agree on one side. */
DROP TABLE IF EXISTS temp.t_dayside;
CREATE TEMP TABLE t_dayside AS
SELECT   person, dt, MIN(side) AS side
FROM    (SELECT person, surg_dt AS dt, side FROM t_item WHERE side IS NOT NULL
         UNION
         SELECT person, dt, side FROM t_coded WHERE side IS NOT NULL)
GROUP BY person, dt
HAVING   COUNT(*) = 1 AND MIN(side) <> 'B';
CREATE INDEX temp.ix_dayside ON t_dayside(person, dt);

DROP TABLE IF EXISTS temp.t_event;
CREATE TEMP TABLE t_event AS
WITH both_sides AS (
  SELECT person, dt, joint, side, src, code, effect, or_log, meaning, not_done FROM t_coded WHERE side IS NULL OR side <> 'B'
  UNION ALL SELECT person, dt, joint, 'R', src, code, effect, or_log, meaning, not_done FROM t_coded WHERE side = 'B'
  UNION ALL SELECT person, dt, joint, 'L', src, code, effect, or_log, meaning, not_done FROM t_coded WHERE side = 'B'
  UNION ALL
  SELECT person, surg_dt, poly_joint, side, 'OR log', item_desc, 'OUT', 1,
         CASE disp_cd WHEN 'X' THEN 'taken out, lot ' || COALESCE(lot_no,'not given')
                      ELSE 'new one implanted' END, NULL
  FROM   t_item WHERE poly_joint IS NOT NULL AND disp_cd IN ('I','X')
)
SELECT   b.person, b.dt, b.joint, COALESCE(b.side, ds.side) AS side, b.src, b.code,
         b.effect, b.or_log, b.meaning, b.not_done,
         EXISTS (SELECT 1 FROM t_item i WHERE i.person = b.person AND i.surg_dt = b.dt) AS has_log
FROM     both_sides b
LEFT JOIN t_dayside ds ON ds.person = b.person AND ds.dt = b.dt;
CREATE INDEX temp.ix_event ON t_event(person, joint, dt);

/* 2.6 Units. Every logged unit of a recalled catalog number, except those put
   back on the shelf unopened (they are logged again when used) and lines that
   record a removal.
   lot_status  AFFECTED     catalog number and lot are together on the list
               UNCONFIRMED  not on the list, and never shipped to the hospital
               OTHER LOT    a lot the hospital received that is not recalled */
DROP TABLE IF EXISTS temp.t_unit;
CREATE TEMP TABLE t_unit AS
SELECT   i.log_id, i.case_id, i.line_no, i.person, i.mrn, i.surg_dt, c.joint,
         COALESCE(i.side, ds.side) AS side,
         CASE WHEN i.side IS NULL AND ds.side IS NOT NULL THEN 1 ELSE 0 END AS side_derived,
         i.disp_cd, i.cat_no, i.lot_no, i.how_read, i.as_logged, i.item_desc,
         CASE WHEN r.lot_no IS NOT NULL THEN 'AFFECTED'
              WHEN a.lot_no IS NULL THEN 'UNCONFIRMED' ELSE 'OTHER LOT' END AS lot_status,
         r.ster_dt,
         CASE WHEN i.surg_dt > DATE(r.ster_dt, (SELECT value FROM p_setting WHERE name='priority_1_after'))
              THEN 1 ELSE 2 END AS priority
FROM     t_item i
JOIN     p_catalog c          ON c.cat_no = i.cat_no
LEFT JOIN p_recall_lot r      ON r.cat_no = i.cat_no AND r.lot_no = i.lot_no
LEFT JOIN p_account_lot a     ON a.cat_no = i.cat_no AND a.lot_no = i.lot_no
LEFT JOIN t_dayside ds        ON ds.person = i.person AND ds.dt = i.surg_dt
WHERE    i.disp_cd IN ('I','W');

/* 2.7 Was it taken out? Same person, same joint, same side, later date.
   out_dt     first date on which something shows it out
   doubt_dt   first later date on which it may have come out, but the side is
              not recorded anywhere, or there is no OR log for that surgery */
DROP TABLE IF EXISTS temp.t_fate;
CREATE TEMP TABLE t_fate AS
SELECT   u.*, d.death_dt, d.death_src,
        (SELECT MIN(e.dt) FROM t_event e
         WHERE  e.person = u.person AND e.joint = u.joint AND e.dt > u.surg_dt
           AND  e.effect = 'OUT' AND e.not_done IS NULL AND e.side = u.side) AS out_dt,
        (SELECT MIN(e.dt) FROM t_event e
         WHERE  e.person = u.person AND e.joint = u.joint AND e.dt > u.surg_dt AND e.not_done IS NULL
           AND ((e.effect = 'OUT' AND (e.side IS NULL OR u.side IS NULL))
             OR (e.effect = 'MAYBE' AND e.has_log = 0
                 AND (e.side = u.side OR e.side IS NULL OR u.side IS NULL)))) AS doubt_dt
FROM     t_unit u
LEFT JOIN t_death d ON d.person = u.person
WHERE    u.lot_status IN ('AFFECTED','UNCONFIRMED');

DROP TABLE IF EXISTS temp.t_status;
CREATE TEMP TABLE t_status AS
SELECT   f.*,
         CASE WHEN f.disp_cd = 'W' THEN 'D'
              WHEN f.out_dt IS NOT NULL THEN 'E'
              WHEN f.death_dt IS NOT NULL THEN 'F'
              ELSE 'G' END AS form_line,
        (SELECT GROUP_CONCAT(txt, '; ') FROM
           (SELECT DISTINCT e.src || ' ' || e.code || ' (' || e.meaning || ')' AS txt
            FROM   t_event e
            WHERE  e.person = f.person AND e.joint = f.joint AND e.dt = f.out_dt
              AND  e.effect = 'OUT' AND e.not_done IS NULL AND e.side = f.side
            ORDER BY txt)) AS out_basis,
        (SELECT GROUP_CONCAT(txt, '; ') FROM
           (SELECT DISTINCT e.dt || ' ' || e.src || ' ' || e.code || ' (' || e.meaning || ')' ||
                   CASE WHEN e.not_done IS NOT NULL THEN ': ' || e.not_done
                        WHEN e.side IS NULL THEN ': side not recorded'
                        WHEN e.side <> f.side THEN ': other side'
                        WHEN e.effect = 'MAYBE' AND e.has_log = 0 THEN ': no OR log for that day'
                        WHEN e.effect = 'MAYBE' THEN ': OR log shows no new one implanted'
                        ELSE ': does not involve it' END AS txt
            FROM   t_event e
            WHERE  e.person = f.person AND e.joint = f.joint AND e.dt > f.surg_dt
              AND  e.effect IN ('OUT','MAYBE','STAYS')
              AND  NOT (e.src = 'OR log' AND e.side <> f.side)
            ORDER BY txt)) AS later_events
FROM     t_fate f;

/* Two live MRNs with the same name and date of birth: perhaps one person. */
DROP TABLE IF EXISTS temp.t_twin;
CREATE TEMP TABLE t_twin AS
SELECT   a.mrn AS person, MIN(b.mrn) AS other_mrn
FROM     patient a
JOIN     patient b ON b.last_name = a.last_name AND b.first_name = a.first_name
                  AND b.dob = a.dob AND b.mrn <> a.mrn
WHERE    a.mrn IN (SELECT person FROM t_person)
  AND    b.mrn IN (SELECT person FROM t_person)
GROUP BY a.mrn;

/* Last stay that ended in discharge to hospice. */
DROP TABLE IF EXISTS temp.t_hospice;
CREATE TEMP TABLE t_hospice AS
SELECT   tp.person, MAX(e.dsch_dt) AS dsch_dt
FROM     encounter e
JOIN     p_discharge d ON d.code = e.dsch_disp AND d.use = 'HOSPICE'
JOIN     t_person tp ON tp.mrn = e.mrn
GROUP BY tp.person;

/* Units shipped but not traced, by lot. */
DROP TABLE IF EXISTS temp.t_untraced;
CREATE TEMP TABLE t_untraced AS
SELECT   a.cat_no, a.lot_no,
         CASE WHEN r.lot_no IS NULL THEN 'not recalled' ELSE 'RECALLED' END AS recalled,
         a.shipped - a.returned - a.on_shelf
           - (SELECT COUNT(*) FROM t_unit u WHERE u.cat_no = a.cat_no AND u.lot_no = a.lot_no) AS units
FROM     p_account_lot a
LEFT JOIN p_recall_lot r ON r.cat_no = a.cat_no AND r.lot_no = a.lot_no;

/* ---------------------------------------------------------------
   Output 1. Patients to contact
   --------------------------------------------------------------- */
DROP TABLE IF EXISTS temp.contact_list;
CREATE TEMP TABLE contact_list AS
WITH in_place AS (
  SELECT * FROM t_status WHERE lot_status = 'AFFECTED' AND form_line = 'G'
),
who AS (
  SELECT person, MIN(priority) AS priority, COUNT(*) AS units_in_place, MAX(doubt_dt) AS doubt_dt
  FROM   in_place GROUP BY person
)
SELECT   w.priority,
         CASE WHEN w.doubt_dt IS NOT NULL OR t.other_mrn IS NOT NULL OR h.person IS NOT NULL
              THEN 'CHECK FIRST' ELSE 'CALL' END AS call_status,
         p.mrn, p.last_name,
         nm.first_name,
         p.dob, p.phone, p.addr1, p.city, p.state, p.zip,
         w.units_in_place,
        (SELECT GROUP_CONCAT(txt, '; ') FROM
           (SELECT CASE u.side WHEN 'R' THEN 'Right ' WHEN 'L' THEN 'Left ' ELSE 'Side not recorded, ' END ||
                   u.joint || CASE u.joint WHEN 'knee' THEN ' insert' ELSE ' liner' END AS txt
            FROM   in_place u WHERE u.person = w.person ORDER BY u.surg_dt, u.case_id, u.line_no)) AS recalled_part,
        (SELECT GROUP_CONCAT(surg_dt, '; ') FROM
           (SELECT surg_dt FROM in_place u WHERE u.person = w.person ORDER BY u.surg_dt, u.case_id, u.line_no)) AS implanted,
        (SELECT GROUP_CONCAT(txt, '; ') FROM
           (SELECT u.cat_no || ' lot ' || u.lot_no AS txt
            FROM   in_place u WHERE u.person = w.person ORDER BY u.surg_dt, u.case_id, u.line_no)) AS catalog_and_lot,
        (SELECT GROUP_CONCAT(ster_dt, '; ') FROM
           (SELECT ster_dt FROM in_place u WHERE u.person = w.person ORDER BY u.surg_dt, u.case_id, u.line_no)) AS sterilized,
        (SELECT GROUP_CONCAT(prov, '; ') FROM
           (SELECT COALESCE(
                    (SELECT MIN(c.rend_prov)
                     FROM   t_person tp
                     JOIN   prof_charge c ON c.mrn = tp.mrn AND c.dos = u.surg_dt AND c.chg_status <> 'V'
                     JOIN   p_code k ON k.code_sys = 'CPT' AND k.code = c.cpt AND k.joint = u.joint AND k.or_log = 1
                     WHERE  tp.person = u.person
                       AND  NOT EXISTS (SELECT 1 FROM p_modifier m WHERE m.use = 'ASSISTANT' AND m.code IN (c.mod1,c.mod2,c.mod3))),
                    'no group charge') AS prov
            FROM   in_place u WHERE u.person = w.person ORDER BY u.surg_dt, u.case_id, u.line_no)) AS surgeon_no,
         NULLIF(TRIM(
           CASE WHEN w.doubt_dt IS NOT NULL THEN 'CHECK: may already be out, see check list. ' ELSE '' END ||
           CASE WHEN t.other_mrn IS NOT NULL THEN 'CHECK: same name and birth date under MRN ' || t.other_mrn || ', see check list. ' ELSE '' END ||
           CASE WHEN h.person IS NOT NULL THEN 'CHECK: discharged to hospice ' || h.dsch_dt || '. Speak to the surgeon before calling. ' ELSE '' END ||
           COALESCE((SELECT 'Another recalled ' || s.joint || ' part already removed ' || MIN(s.out_dt) || '. ' FROM t_status s
                     WHERE s.person = w.person AND s.lot_status = 'AFFECTED' AND s.form_line = 'E'), '') ||
           COALESCE((SELECT 'Surgery on this joint since; recalled part still in: ' || GROUP_CONCAT(txt, '; ') || '. ' FROM
             (SELECT DISTINCT e.dt || ' ' || e.meaning ||
                     CASE WHEN e.not_done IS NULL THEN '' ELSE ', ' || e.not_done END AS txt
              FROM   in_place u
              JOIN   t_event e ON e.person = u.person AND e.joint = u.joint AND e.side = u.side AND e.dt > u.surg_dt
              WHERE  u.person = w.person AND u.doubt_dt IS NULL
                AND (e.src = 'charge'
                     OR (e.src = 'hospital code'
                         AND NOT EXISTS (SELECT 1 FROM t_event x WHERE x.person = e.person AND x.dt = e.dt AND x.src = 'charge')))
                AND ((e.effect IN ('MAYBE','STAYS') AND e.not_done IS NULL) OR e.not_done LIKE 'surgery abandoned%')
              ORDER BY txt)), '') ||
           COALESCE((SELECT 'The other ' || GROUP_CONCAT(txt, '; the other ') || '. That is not the recalled part. ' FROM
             (SELECT DISTINCT e.joint || ' was revised or removed ' || MIN(e.dt) AS txt
              FROM   in_place u
              JOIN   t_event e ON e.person = u.person AND e.joint = u.joint AND e.side <> u.side AND e.dt > u.surg_dt
              WHERE  u.person = w.person AND e.effect = 'OUT' AND e.not_done IS NULL AND e.src <> 'OR log'
                AND  NOT EXISTS (SELECT 1 FROM t_status s WHERE s.person = w.person AND s.joint = u.joint
                                   AND s.lot_status = 'AFFECTED' AND s.side = e.side)
              GROUP BY e.joint)), '') ||
           COALESCE((SELECT 'Earlier MRN ' || GROUP_CONCAT(mrn, ', ') || '. ' FROM
             (SELECT tp.mrn FROM t_person tp WHERE tp.person = w.person AND tp.mrn <> w.person ORDER BY tp.mrn)), '') ||
           COALESCE((SELECT 'Earlier surname on file: ' || GROUP_CONCAT(last_name, ', ') || '. ' FROM
             (SELECT DISTINCT q.last_name FROM patient q JOIN t_person tq ON tq.mrn = q.mrn
              WHERE  tq.person = w.person AND q.last_name <> p.last_name ORDER BY q.last_name)), '')), '') AS notes
FROM     who w
JOIN     patient p ON p.mrn = w.person
JOIN     t_name nm ON nm.person = w.person
LEFT JOIN t_twin t ON t.person = w.person
LEFT JOIN t_hospice h ON h.person = w.person;

SELECT * FROM contact_list ORDER BY priority, last_name, first_name, mrn;

/* ---------------------------------------------------------------
   Output 2. Affected units in the extract
   --------------------------------------------------------------- */
DROP TABLE IF EXISTS temp.unit_list;
CREATE TEMP TABLE unit_list AS
SELECT   s.form_line,
         CASE s.form_line WHEN 'D' THEN 'Opened, not implanted'
                          WHEN 'E' THEN 'Implanted, since removed'
                          WHEN 'F' THEN 'Implanted, patient deceased'
                          ELSE 'Implanted, in place' END AS what_became_of_it,
         s.cat_no, s.lot_no, s.ster_dt AS sterilized, s.surg_dt, s.case_id, s.line_no, s.log_id,
         s.person AS mrn, s.mrn AS mrn_on_case, nm.last_name, nm.first_name,
         s.joint, s.side, CASE WHEN s.disp_cd = 'I' THEN s.priority END AS priority,
         CASE WHEN s.form_line = 'E' THEN s.out_dt END AS removed_by,
         s.death_dt AS died,
         CASE s.form_line
           WHEN 'D' THEN 'OR log disposition W'
           WHEN 'E' THEN s.out_dt || ' ' || s.out_basis
           ELSE CASE WHEN s.form_line = 'F' THEN 'Death ' || s.death_dt || ', ' || s.death_src || '. ' ELSE '' END ||
                CASE WHEN s.doubt_dt IS NOT NULL THEN 'Removal cannot be confirmed: ' || s.later_events
                     WHEN s.later_events IS NOT NULL THEN 'Not removed. Later: ' || s.later_events
                     ELSE 'No later removal in OR log, charges, hospital codes or diagnoses' END
         END ||
         CASE WHEN s.side_derived = 1 THEN '. Side blank in OR log, taken from the day''s charge or coding' ELSE '' END ||
         CASE WHEN s.form_line = 'G' AND t.other_mrn IS NOT NULL
              THEN '. Possible duplicate MRN ' || t.other_mrn || ', not counted' ELSE '' END AS based_on,
         s.how_read AS lot_read, REPLACE(s.as_logged, CHAR(29), ' | ') AS as_logged
FROM     t_status s
JOIN     t_name nm ON nm.person = s.person
LEFT JOIN t_twin t ON t.person = s.person
WHERE    s.lot_status = 'AFFECTED';

SELECT * FROM unit_list ORDER BY surg_dt, case_id, line_no;

/* ---------------------------------------------------------------
   Output 3. Reply form. Counts only. H is what is left of A.
   --------------------------------------------------------------- */
DROP TABLE IF EXISTS temp.reply_counts;
CREATE TEMP TABLE reply_counts AS
WITH acct AS (
  SELECT SUM(a.shipped) AS a, SUM(a.returned) AS b, SUM(a.on_shelf) AS c
  FROM   p_account_lot a JOIN p_recall_lot r ON r.cat_no = a.cat_no AND r.lot_no = a.lot_no
),
seen AS (
  SELECT COUNT(CASE WHEN form_line='D' THEN 1 END) AS d, COUNT(CASE WHEN form_line='E' THEN 1 END) AS e,
         COUNT(CASE WHEN form_line='F' THEN 1 END) AS f, COUNT(CASE WHEN form_line='G' THEN 1 END) AS g
  FROM   unit_list
)
SELECT 'A' AS line, 'Received' AS count_of_affected_units, a AS units FROM acct
UNION ALL SELECT 'B', 'Returned to Corvane', b FROM acct
UNION ALL SELECT 'C', 'On hand', c FROM acct
UNION ALL SELECT 'D', 'Opened, not implanted', d FROM seen
UNION ALL SELECT 'E', 'Implanted, since removed', e FROM seen
UNION ALL SELECT 'F', 'Implanted, patient deceased', f FROM seen
UNION ALL SELECT 'G', 'Implanted, in place', g FROM seen
UNION ALL SELECT 'H', 'Not located', a - b - c - d - e - f - g FROM acct, seen;

SELECT * FROM reply_counts ORDER BY line;

/* ---------------------------------------------------------------
   Output 4. Records to look up
     1  lot not confirmed      recalled catalog number, lot unreadable, blank
                               or never shipped to the hospital
     2  no OR log              replacement or revision billed or coded, but no
                               implants logged, so nobody knows what went in
     3  removal not confirmed  unit may be out: side or OR log missing
     4  possible duplicate     unit in place, and a second live MRN with the
                               same name and date of birth
     5  hospice                unit in place, last sent home to hospice
     6  seen after death date  unit counted as deceased, yet a later visit
     7  death on retired MRN   unit counted as deceased, but the MRN in use
                               today carries no death
   --------------------------------------------------------------- */
DROP TABLE IF EXISTS temp.t_check;
CREATE TEMP TABLE t_check AS
SELECT   1 AS reason_no, 'Lot not confirmed' AS reason, s.person AS mrn, s.surg_dt AS date, s.case_id,
         CASE s.side WHEN 'R' THEN 'Right ' WHEN 'L' THEN 'Left ' ELSE '' END || s.joint AS joint,
         s.cat_no || ', lot logged as ' || COALESCE('"' || s.as_logged || '"', 'blank') AS found,
         CASE WHEN s.near_lot IS NOT NULL OR (s.n_recalled > 0 AND s.n_other = 0) THEN 'Probably recalled. '
              WHEN s.n_recalled > 0 THEN 'Could be either. '
              WHEN s.n_other > 0 THEN 'Probably not recalled. '
              ELSE 'No lead. ' END ||
         COALESCE('Two digits swapped from recalled lot ' || s.near_lot || '. ', '') ||
         COALESCE('Units of this catalog number not traced: ' ||
                  (SELECT GROUP_CONCAT(txt, ', ') FROM
                    (SELECT n.lot_no || ' (' || n.recalled || ', ' || n.units || ')' AS txt FROM t_untraced n
                     WHERE  n.cat_no = s.cat_no AND n.units > 0 ORDER BY n.lot_no)) || '.', '') AS pointer,
         'Read the lot off the implant sticker sheet' AS to_do
FROM    (SELECT u.*,
                (SELECT MIN(r.lot_no) FROM p_recall_lot r
                 WHERE  r.cat_no = u.cat_no AND LENGTH(u.lot_no) = LENGTH(r.lot_no) AND r.lot_no <> u.lot_no
                   AND  r.lot_no IN (
                          SUBSTR(u.lot_no,1,1)||SUBSTR(u.lot_no,3,1)||SUBSTR(u.lot_no,2,1)||SUBSTR(u.lot_no,4),
                          SUBSTR(u.lot_no,1,2)||SUBSTR(u.lot_no,4,1)||SUBSTR(u.lot_no,3,1)||SUBSTR(u.lot_no,5),
                          SUBSTR(u.lot_no,1,3)||SUBSTR(u.lot_no,5,1)||SUBSTR(u.lot_no,4,1)||SUBSTR(u.lot_no,6),
                          SUBSTR(u.lot_no,1,4)||SUBSTR(u.lot_no,6,1)||SUBSTR(u.lot_no,5,1)||SUBSTR(u.lot_no,7),
                          SUBSTR(u.lot_no,1,5)||SUBSTR(u.lot_no,7,1)||SUBSTR(u.lot_no,6,1)||SUBSTR(u.lot_no,8))) AS near_lot,
                (SELECT COUNT(*) FROM t_untraced n WHERE n.cat_no = u.cat_no AND n.units > 0 AND n.recalled = 'RECALLED') AS n_recalled,
                (SELECT COUNT(*) FROM t_untraced n WHERE n.cat_no = u.cat_no AND n.units > 0 AND n.recalled <> 'RECALLED') AS n_other
         FROM   t_status u
         WHERE  u.lot_status = 'UNCONFIRMED') s
UNION ALL
SELECT   2, 'No OR log', e.person, e.dt, NULL,
         MIN(CASE e.side WHEN 'R' THEN 'Right ' WHEN 'L' THEN 'Left ' ELSE '' END || e.joint),
        (SELECT GROUP_CONCAT(txt, '; ') FROM (SELECT DISTINCT x.src || ' ' || x.code || ' (' || x.meaning || ')' AS txt FROM t_event x
          WHERE x.person = e.person AND x.dt = e.dt AND x.or_log = 1 AND x.not_done IS NULL ORDER BY txt)),
         'No implants logged for this surgery', 'Find the paper implant sheet; key it or tell us the lot'
FROM     t_event e
WHERE    e.or_log = 1 AND e.not_done IS NULL AND e.has_log = 0
GROUP BY e.person, e.dt
UNION ALL
SELECT   3, 'Removal not confirmed', s.person, s.doubt_dt, s.case_id,
         CASE s.side WHEN 'R' THEN 'Right ' WHEN 'L' THEN 'Left ' ELSE '' END || s.joint,
         s.cat_no || ' lot ' || s.lot_no || ', implanted ' || s.surg_dt, s.later_events,
         'Read the operative note: is the recalled part out?'
FROM     t_status s
WHERE    s.lot_status = 'AFFECTED' AND s.form_line = 'G' AND s.doubt_dt IS NOT NULL
UNION ALL
SELECT   4, 'Possible duplicate MRN', s.person, s.surg_dt, s.case_id,
         CASE s.side WHEN 'R' THEN 'Right ' WHEN 'L' THEN 'Left ' ELSE '' END || s.joint,
         s.cat_no || ' lot ' || s.lot_no || ', implanted ' || s.surg_dt,
         'MRN ' || t.other_mrn || ' has the same name and birth date. ' ||
         COALESCE((SELECT 'Under it: ' || GROUP_CONCAT(txt, '; ') FROM
                    (SELECT DISTINCT e.dt || ' ' || CASE e.side WHEN 'R' THEN 'right ' WHEN 'L' THEN 'left ' ELSE '' END || e.meaning AS txt
                     FROM t_event e WHERE e.person = t.other_mrn AND e.joint = s.joint AND e.dt > s.surg_dt
                       AND e.effect = 'OUT' AND e.src = 'charge' ORDER BY txt)), 'No later removal under it'),
         'MPI desk: one person or two?'
FROM     t_status s JOIN t_twin t ON t.person = s.person
WHERE    s.lot_status = 'AFFECTED' AND s.form_line = 'G'
UNION ALL
SELECT   5, 'Hospice', s.person, h.dsch_dt, s.case_id,
         CASE s.side WHEN 'R' THEN 'Right ' WHEN 'L' THEN 'Left ' ELSE '' END || s.joint,
         s.cat_no || ' lot ' || s.lot_no || ', implanted ' || s.surg_dt,
         'Discharged to hospice ' || h.dsch_dt, 'Surgeon to decide whether and how to call'
FROM     t_status s JOIN t_hospice h ON h.person = s.person
WHERE    s.lot_status = 'AFFECTED' AND s.form_line = 'G'
UNION ALL
SELECT   6, 'Seen after death date', s.person, MAX(v.adm_dt), s.case_id,
         CASE s.side WHEN 'R' THEN 'Right ' WHEN 'L' THEN 'Left ' ELSE '' END || s.joint,
         s.cat_no || ' lot ' || s.lot_no || ', implanted ' || s.surg_dt,
         'Death recorded ' || s.death_dt || ', later visit ' || MAX(v.adm_dt), 'Registration: is the death date right?'
FROM     t_status s
JOIN     t_person tp ON tp.person = s.person
JOIN     encounter v ON v.mrn = tp.mrn AND v.adm_dt > s.death_dt
WHERE    s.lot_status = 'AFFECTED' AND s.form_line = 'F'
GROUP BY s.log_id
UNION ALL
SELECT   7, 'Death on retired MRN only', s.person, s.death_dt, s.case_id,
         CASE s.side WHEN 'R' THEN 'Right ' WHEN 'L' THEN 'Left ' ELSE '' END || s.joint,
         s.cat_no || ' lot ' || s.lot_no || ', implanted ' || s.surg_dt,
         'Death ' || s.death_dt || ' is on a retired MRN; the MRN in use shows none', 'Registration: confirm the death and correct the live record'
FROM     t_status s
JOIN     patient p ON p.mrn = s.person
WHERE    s.lot_status = 'AFFECTED' AND s.form_line = 'F'
  AND    p.death_dt IS NULL AND s.death_src LIKE 'registration, on retired%';

DROP TABLE IF EXISTS temp.check_list;
CREATE TEMP TABLE check_list AS
SELECT   c.reason_no, c.reason, c.mrn, nm.last_name, nm.first_name, p.dob, p.phone,
         CASE WHEN d.person IS NOT NULL THEN 'Died ' || d.death_dt ELSE 'Living' END AS patient_status,
         c.date, c.case_id, c.joint, c.found, c.pointer, c.to_do
FROM     t_check c
JOIN     patient p ON p.mrn = c.mrn
JOIN     t_name nm ON nm.person = c.mrn
LEFT JOIN t_death d ON d.person = c.mrn;

SELECT * FROM check_list ORDER BY reason_no, date, mrn, case_id, joint;
