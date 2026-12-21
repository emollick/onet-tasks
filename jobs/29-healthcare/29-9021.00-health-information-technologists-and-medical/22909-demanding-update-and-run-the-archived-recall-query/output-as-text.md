# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ARQ-0217\_v2.0.sql

[Open the file](output/ARQ-0217_v2.0.sql) · SQL code, 58 KB

```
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

… (the rest is in the original file)
```

## ARQ-0217\_v2.0\_archive\_record.docx

[Open the file](output/ARQ-0217_v2.0_archive_record.docx) · Word document, 42 KB

| **Query**        | ARQ-0217, Recalled implant: patients to contact                                                       |
|------------------|-------------------------------------------------------------------------------------------------------|
| **Version**      | 2.0                                                                                                   |
| **Replaces**     | 1.3 (March 4, 2019)                                                                                   |
| **Client**       | Harborcreek Orthopaedic Hospital                                                                      |
| **Requested by** | Marilyn Perkins, Director of Quality and Patient Safety                                               |
| **Source**       | HOH JRX extract, SQLite, one file per Friday                                                          |
| **Author**       | Arthur Warren (1.0 to 1.2), Kavita Padilla (1.3), query desk (2.0; name to be entered by the library) |
| **Archived**     | May 12, 2026                                                                                          |

#### Purpose

Lists living patients with a Corvane tibial insert or acetabular liner from an affected lot in recall RA-2026-07 that is not shown to have been taken out, with contact priority. The hospital phones and writes to patients from the list. Behind it the query gives every affected unit in the extract with what became of it, and the counts for Corvane's reply form.

The script gives four results in this order: contact_list, unit_list, reply_counts, check_list. Only reply_counts may go to Corvane. The other three identify patients.

**To run.** Open the week's extract read-only and run the whole script. Nothing needs editing. To save each result as its own file in the SQLite command line tool:

> sqlite3 -readonly EXTRACT.db
>
> .headers on
>
> .mode csv
>
> .output all_results.csv
>
> .read ARQ-0217_v2.0.sql
>
> .output contact_list.csv
>
> SELECT \* FROM contact_list ORDER BY priority, last_name, first_name, mrn;
>
> .output

The four results stay in temporary tables of those names until the connection closes, so a tool that shows only the last result of a script can still select from each.

#### Parameters

All are temporary tables in section 1 of the script.

| **Table**               | **What it holds**                                                                                                                                                                      | **When to change it**                                                              |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| p_setting               | Priority 1 threshold: implanted more than 5 years after sterilization                                                                                                                  | If Corvane changes the rule                                                        |
| p_catalog               | 20 recalled catalog numbers with GTIN, joint and item master description. Notice of March 24, 2026, Appendix A                                                                         | If Corvane adds a product                                                          |
| p_recall_lot            | 184 affected lots with catalog number and sterilization date. Appendix B (176), plus 12 added, less 4 withdrawn, one date corrected (H093909) by Update 1 of April 28, 2026            | One line per lot added or withdrawn                                                |
| p_account_lot           | All 129 lots of those catalog numbers shipped to account 40718, recalled or not: shipped, returned, on the shelf. Corvane shipment history run May 4, 2026; shelf count of May 5, 2026 | When new lots are shipped, or the shelf is recounted                               |
| p_poly_item             | Item descriptions that mean a tibial insert or acetabular liner, all manufacturers                                                                                                     | If a new manufacturer or description appears in implant_log                        |
| p_code                  | CPT, ICD-9-CM, ICD-10-PCS and ICD-10-CM codes, each with joint, side, meaning and effect: OUT, MAYBE, STAYS or PRIMARY                                                                 | If a code is missing. Do not remove the ICD-9 codes: the extract goes back to 2012 |
| p_modifier, p_discharge | CPT modifiers for side, assistant and abandoned surgery. UB-04 status for death (20, 40, 41, 42) and hospice (50, 51)                                                                  | Rarely                                                                             |

#### Logic

**People.** Each MRN is followed through mrn_event to the MRN in use today. An unmerge cancels the merge before it. Address and phone come from the live MRN.

**Units.** Takes the last version of each implant_log line. Scanned lines: reads product and lot from udi_raw, with or without brackets, in any order. Typed lines: cleans the catalog number and lot (case, spaces, \#, hyphens, the word LOT, letter O for 0, letter I for 1). If no catalog number was typed, uses the item description. A unit is affected only if catalog number and lot are on the list together.

**Disposition.** I is implanted and W is opened and wasted. R lines are left out, because the unit is logged again when it is used. X lines are evidence of removal.

**Removal.** A unit is out if something dated after the implant shows it, for the same person, joint and side: a new insert or liner, or an X line, in the OR log; a charge, hospital procedure code or diagnosis marked OUT. Voided charges and abandoned surgery (modifier 53) do not count. A MAYBE code, such as 27486 or 27138, counts only if the OR log of that day shows a new insert or liner. A blank side is filled from the other records of the same day if they agree.

**Doubt.** If the side of a removal is recorded nowhere, or a MAYBE surgery has no OR log, the unit stays in place (line G, as Corvane's form directs) and the patient is marked CHECK FIRST.

**Deaths.** Date of death on any of the person's MRNs, or a hospital stay that ended in death.

**Form line.** D opened; E removed, even if the patient has since died; F deceased; G in place. A to C are from p_account_lot. H is the remainder.

**Priority.** 1 if implanted more than five years after sterilization, otherwise 2. A patient takes the higher priority of the units still in place.

**Check list.** Seven questions the extract cannot answer: lot not confirmed, no OR log, removal not confirmed, possible duplicate MRN, hospice, seen after death date, death on a retired MRN only.

#### Changes in this version

New recall, new products, new logic; hence the whole number. The femoral head lots of RA-2017-02 are no longer in the script. Version 1.3 stays in the archive for that recall.

New in the logic: barcodes; lot cleaning; corrected lines; merged MRNs; joint and side; hospital procedure and diagnosis codes as well as surgeon charges; opened and returned units; deaths from discharge status; more than one unit per patient; priority; unit list, reply form counts and check list.

#### Testing

Run on the extract of May 8, 2026, opened read-only, in SQLite 3.45.1 and 3.53.1. Run twice with identical output.

**Old version against new.** Version 1.3 with its lot list replaced by the 184 lots returned 101 rows. Version 2.0 returned 184 patients. The difference:

| **Reason**                                                                      | **Patients** |
|---------------------------------------------------------------------------------|--------------|
| Version 1.3, rows returned                                                      | 101          |
| Same patient listed twice, under an old and a new MRN                           | -1           |
| Listed although the recalled part is already out                                | -11          |
| Listed although the patient died in hospital (no date of death in registration) | -1           |
| Listed for a unit that was opened and discarded                                 | -4           |
| Listed for a unit that was put back on the shelf                                | -1           |
| Missed: lot is in the barcode, which version 1.3 does not read                  | +55          |
| Missed: lot typed with a space, prefix, small letter, or O or I for a digit     | +40          |
| Missed: the other hip was revised, not the one with the recalled liner          | +2           |
| Missed: only the femoral component was revised; the liner is still in           | +4           |
| **Version 2.0, patients returned**                                              | **184**      |

**Against a source outside the extract.** Corvane's shipment history shows 269 affected units received in 69 lots and 9 returned. The shelf count shows 6 on hand. The extract accounts for 248 (5 opened, 28 removed, 21 deceased, 194 in place). That leaves 6. Lot by lot, the extract never holds more units than were shipped, and the 6 missing are one each of H052186, H059735, H060197, H097147, S040636 and S087216. Four of them match lines on the check list whose lot is mistyped or missing, and a fifth may.

**Second method.** The status of all 248 units and the priority of all 184 patients were worked out again in a separate Python program that shares no code with the script. No differences.

**Later weeks.** A copy of the extract was altered to imitate later weeks: a new merge, a death in hospice, a bilateral revision, one-component revisions with and without a new insert, an abandoned revision, a procedure code not on the list, a corrected lot, a newly scanned recalled unit. Each was handled as intended.

**Effect of Update 1.** Run with the March notice alone, the script lists 167 patients. Update 1 added 22 patients, took off 5 and moved 3 from Priority 2 to Priority 1.

**Not done.** No OR sticker sheet or chart was available, so nothing has been checked against paper. In 2019 ten patients were. The hospital has been asked to do the same.

**Fault found in versions 1.2 and 1.3.** Version 1.3 drops a patient for any later hip revision, whichever side, and does not follow merged MRNs. The runs of March 6, 2017 (v1.2, same logic) and March 4, 2019 (v1.3) could both have been affected. Both were replayed on this extract cut back to the extract before each run. The 2019 replay returned 31 patients, as recorded at the time. In both replays two living patients with a recalled femoral head in place were left off because the other hip had been revised, and one patient was listed whose head had already been replaced, the revision being under a newer MRN. The 2017 replay used the 2019 lot list, because the archive does not say which four lots were added. The hospital has been told of the two patients. The other faults did not touch the 2017 recall: its units were all typed cleanly before scanning began.

#### Known limits

Counts are for the extract of May 8, 2026.

| **Limit**                                                                                                                                                             | **Records touched**                                                  |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| Lot unreadable, blank or never shipped to the hospital. Not on the contact list until somebody reads the sticker sheet                                                | 7 units, 7 patients                                                  |
| Surgery of July 11 to August 16, 2016 with no implants in the log (OR system changeover). Nobody can tell from the extract what went in                               | 11 surgeries, 11 patients. 2 of them already hold an affected insert |
| Removal cannot be confirmed because side or OR log is missing. Counted in place, marked CHECK FIRST                                                                   | 4 units, 3 patients                                                  |
| Two live MRNs for what looks like one person. Not joined by the script, only flagged. Found by identical name and birth date, so a spelling difference would hide it  | 1 patient                                                            |
| Removal at another hospital shows only if a later visit here carries a diagnosis for the absent joint                                                                 | 2 units found that way; others cannot be counted                     |
| Independent surgeons send no charges, and outpatient surgery has no hospital procedure codes. An independent surgeon's outpatient revision is seen only in the OR log | 22 patients on the list have no surgeon charge for the implant       |
| Deaths not reported to registration are not seen                                                                                                                      | Cannot be counted                                                    |
| Death held only on a retired MRN. Treated as deceased, and flagged                                                                                                    | 1 patient                                                            |
| Side blank in the OR log, taken from the day's charge or coding                                                                                                       | 5 affected units                                                     |
| Letter O or I in a typed lot read as 0 or 1                                                                                                                           | 9 affected units                                                     |
| A wrong lot number that happens to be another lot the hospital received cannot be seen                                                                                | None apparent: no lot is over-used                                   |
| Rows dated between a merge and its unmerge could belong to either person                                                                                              | 4 unmerges, 0 rows                                                   |
| Each log line is counted as one unit, whatever qty says                                                                                                               | 0 lines with qty other than 1                                        |
| Lines A, B and C of the reply form are fixed in p_account_lot and do not move with the weekly extract. Line H is right only while they match the extract              | 1 result                                                             |
| A lot of these catalog numbers shipped after May 4, 2026 will appear on the check list until it is added to p_account_lot                                             | 0 so far                                                             |
| The list does not know who has already been called. Anyone still in scope appears every week                                                                          | All patients                                                         |

#### Runs

v1.2: March 6, 2017, letters mailed March 10, 2017. v1.3: March 4, 2019, letters mailed March 8, 2019. v2.0: May 12, 2026, on the extract of May 8, 2026, 184 patients; calls to start May 18, 2026. To be rerun by the hospital every Friday to the end of 2026.

## Cover\_note\_RA-2026-07.docx

[Open the file](output/Cover_note_RA-2026-07.docx) · Word document, 38 KB

To: Marilyn Perkins, Director of Quality and Patient Safety, Harborcreek Orthopaedic Hospital

From: Query desk, Peninsula Registry Services

May 12, 2026

**Corvane recall RA-2026-07: results of ARQ-0217 v2.0 on the May 8 extract**

**Please do not forward the patient workbook to Corvane.** It names patients, and the notice says to send counts only. Send Tammy Rose the separate file marked FOR_CORVANE. It holds the eight counts and nothing else. Add your name, title and date, and return it by May 22.

**What we found**

**184 living patients still have a recalled part in: 61 Priority 1 and 123 Priority 2.** Nurses can call 178 of them on Monday. The other six are shaded CHECK FIRST and should wait (item 2). Corvane's update of April 28 is applied. The counts by unit:

| A Received | B Returned | C On hand | D Opened | E Removed | F Deceased | G In place | H Not located |
|------------|------------|-----------|----------|-----------|------------|------------|---------------|
| **269**    | **9**      | **6**     | **5**    | **28**    | **21**     | **194**    | **6**         |

I left off everyone who has died and everyone whose recalled part is out. **I kept 23 patients who have had later hip or knee surgery, because a recalled part is still in them.** In most, the other side was done or only the femoral or kneecap part was changed. The notes column tells the nurse what was done.

**What you need to decide or chase**

1.  **Today: six recalled units were still in the implant room on May 5.** Marvin Cooper needs to pull and hold them. Lots and bins are on the counts tab.

2.  **Before Monday: the six held patients.** Three need an operative note read to see whether the part came out. One, Philip Vogel, seems to have two MRNs and a revision under the second; Carl Luna can settle it. Two were last discharged to hospice, so the surgeon should decide how to approach them.

3.  **By May 22: seven implants with no usable lot number.** Four are probably recalled, one could be, two probably are not. Someone must read the sticker sheets. These patients are not on the contact list yet. Any that prove recalled are Priority 2.

4.  **By May 22: eleven surgeries from July and August 2016 with no implants logged.** This was the OR system changeover. Find the paper sheets. Going by Corvane's shipments, probably no more than two involve a recalled unit. Items 3 and 4 should explain the six units on line H.

5.  **Decide: two patients were missed in the 2017 femoral head recall.** The old query dropped anyone with a later revision of either hip. These two had the other hip revised, and the recalled head is still in. Our 2017 and 2019 lists would both have left them off. Both are on the new list for their liners, so decide what they are told about the head before they are called. They are at the foot of the "Check first" tab.

6.  **Ask registration to confirm one death.** Ralph Kitchen's death is recorded only on his retired MRN. I left him off.

**What the records cannot show**

Revisions done elsewhere, and deaths nobody reported, may be missing. Nurses should ask early in the call whether the joint has been operated on since. Nothing has been checked against paper: please have ten patients compared with their sticker sheets before Monday, as was done in 2019. Surgeons are given by provider number, which is all the extract holds. 22 patients have none, probably because an independent surgeon operated.

The query runs unchanged on each Friday's file. It does not know who has been called, so keep the call log separately. Lines A to C stay as they are today unless the shipment and shelf figures in the script are updated.

## HOH\_RA-2026-07\_patients\_and\_units\_INTERNAL.xlsx

[Open the file](output/HOH_RA-2026-07_patients_and_units_INTERNAL.xlsx) · Excel workbook, 67 KB

**Sheet: Contact list**

| Patients to contact, recall RA-2026-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 184 living patients with a recalled knee insert or hip liner still in place: 61 Priority 1 (implanted more than five years after sterilization; call first) and 123 Priority 2. 6 are shaded CHECK FIRST: do not call until the question on the "Check first" tab is answered. Patients who have died, and … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Priority | Call status | Last name | First name | MRN | Date of birth | Phone | Street address | City | State | ZIP | Recalled part in place | Date implanted | Catalog no. and lot | Sterilized | Surgeon (provider no.) |
| 1 | CALL | AGRESTI | LOUIS | 0177607 | 1950-04-06 | 716-555-2339 | 9544 Shannon Rd | Ripley | NY | 14775 | Left hip liner | 2019-09-20 | SL720-36-52 lot S040864 | 2011-03-12 | 1117 |
| 1 | CALL | AGRESTI | REGINA | 0114987 | 1957-07-13 | 716-555-9576 | 6124 Cherry St | Ripley | NY | 14775 | Left hip liner | 2018-05-17 | SL720-28-50 lot S045692 | 2012-01-19 | no group charge |
| 1 | CALL | ASHBY | LARRY | 0184686 | 1941-11-15 | 814-555-7710 | 8882 Pine Ave | Erie | PA | 16504 | Right hip liner | 2021-05-07 | SL720-32-50 lot S043156 | 2012-10-22 | 1104 |
| 1 | CALL | ASHBY | RUSSELL | 0151904 | 1965-04-13 | 814-555-0715 | 1144 Sterrettania Rd | Fairview | PA | 16415 | Right hip liner | 2019-10-02 | SL720-36-58 lot S049195 | 2014-04-02 | 1117 |
| 1 | CALL | BOROWICZ | ELAINE | 0134906 | 1953-05-12 | 814-555-9354 | 9131 Norcross Rd | Erie | PA | 16505 | Left knee insert | 2020-12-02 | HK320-5-11 lot H091204 | 2011-10-28 | no group charge |
| 1 | CALL | BURDICK | ANITA | 0104363 | 1943-03-29 | 814-555-9631 | 2896 Depot Rd | Meadville | PA | 16335 | Left hip liner | 2021-03-04 | SL720-32-50 lot S078285 | 2013-02-21 | 1142 |
| 1 | CALL | CARLSON | JAMES | 0180180 | 1945-08-24 | 716-555-1479 | 5025 Wattsburg Rd | Westfield | NY | 14787 | Left knee insert | 2020-05-25 | HK310-2-11 lot H062519 | 2015-02-21 | 1117 |
| 1 | CALL | CARLSON | PATRICIA | 0119355 | 1958-12-31 | 814-555-7102 | 5414 Myrtle St | Erie | PA | 16504 | Right hip liner | 2021-02-10 | SL720-32-52 lot S051380 | 2013-01-17 | 1142 |
| 1 | CALL | CONLEY | BEVERLY | 0139554 | 1952-01-11 | 440-555-9921 | 4852 Buffalo Rd | Ashtabula | OH | 44004 | Right knee insert | 2023-08-09 | HK310-3-11 lot H038416 | 2017-11-24 | 1142 |
| 1 | CALL | CRANDALL | VIRGINIA | 0181045 | 1960-02-22 | 814-555-4537 | 849 Myrtle St | Erie | PA | 16506 | Left knee insert | 2024-04-01 | HK320-2-09 lot H039325 | 2019-01-02 | 1120 |
| 1 | CALL | DINICOLA | JUDITH | 0135603 | 1946-05-29 | 440-555-0997 | 8882 Sterrettania Rd | Conneaut | OH | 44030 | Right knee insert | 2022-03-09 | HK320-5-11 lot H083707 | 2013-12-23 | 1117 |
| 1 | CALL | DITRICH | FRANCIS | 0180445 | 1947-03-25 | 716-555-0446 | 3312 Shannon Rd | Ripley | NY | 14775 | Left hip liner | 2022-05-10 | SL720-32-52 lot S051380 | 2013-01-17 | 1142 |
| 1 | CALL | DITRICH | RITA | 0165255 | 1944-07-05 | 814-555-2191 | 7979 Shannon Rd | Erie | PA | 16502 | Right knee insert | 2018-11-29 | HK310-5-13 lot H093909 | 2011-10-18 | 1120 |
| 1 | CALL | DOMBROWSKI | PAULA | 0148529 | 1963-02-13 | 814-555-1793 | 3905 Station Rd | Erie | PA | 16505 | Left knee insert | 2019-07-09 | HK320-4-13 lot H027667 | 2013-09-29 | 1142 |
| 1 | CALL | DUNN | PATRICIA | 0175895 | 1959-09-08 | 814-555-7873 | 2599 E 38th St | North East | PA | 16428 | Left knee insert | 2018-10-09 | HK310-4-11 lot H046982 | 2011-11-24 | 1117 |
| 1 | CALL | ESPOSITO | THOMAS | 0107555 | 1950-03-30 | 814-555-5308 | 1812 Pine Ave | Meadville | PA | 16335 | Left knee insert | 2021-03-18 | HK320-4-11 lot H095029 | 2014-07-13 | 1117 |
| 1 | CALL | FARRELL | RONALD | 0127310 | 1955-05-14 | 440-555-5506 | 7363 Hershey Rd | Ashtabula | OH | 44004 | Left knee insert | 2016-06-03 | HK310-5-13 lot H081172 | 2010-02-03 | 1120 |
| 1 | CALL | FILIPKOWSKI | LOUIS | 0167223 | 1960-07-11 | 440-555-7905 | 5642 Pine Ave | Ashtabula | OH | 44004 | Left knee insert | 2016-02-26 | HK310-5-13 lot H081172 | 2010-02-03 | 1142 |
| 1 | CALL | HESS | THEODORE | 0166928 | 1965-07-22 | 814-555-3325 | 9728 Old French Rd | Meadville | PA | 16335 | Left knee insert | 2016-11-16 | HK310-3-09 lot H028124 | 2011-10-23 | 1142 |
| 1 | CALL | HURLEY | RUTH | 0152344 | 1965-02-18 | 716-555-4526 | 5502 Poplar St | Westfield | NY | 14787 | Right knee insert<br>Left knee insert | 08/16/2018<br>01/23/2019 | HK310-2-11 lot H062519<br>HK310-3-09 lot H048722 | 02/21/2015<br>05/13/2010 | 1142<br>1117 |
| 1 | CALL | JANKOWSKI | GLORIA | 0132633 | 1953-03-08 | 814-555-2880 | 9687 E 38th St | Edinboro | PA | 16412 | Right knee insert | 2016-05-27 | HK310-5-13 lot H081172 | 2010-02-03 | 1117 |
| 1 | CALL | JOBES | JANET | 0137599 | 1958-06-17 | 814-555-3937 | 7052 Peach St | Erie | PA | 16510 | Right knee insert | 2019-11-04 | HK320-3-11 lot H045242 | 2010-09-19 | 1117 |
| 1 | CALL | KRAUSE | LEONARD | 0156212 | 1962-10-11 | 440-555-2265 | 4174 Wattsburg Rd | Ashtabula | OH | 44004 | Left knee insert | 2015-09-30 | HK310-1-09 lot H076064 | 2010-03-01 | 1120 |
| 1 | CALL | LEONE | RAYMOND | 0178448 | 1944-08-23 | 814-555-5450 | 978 E Lake Rd | Erie | PA | 16511 | Left knee insert | 2018-07-31 | HK310-5-13 lot H081172 | 2010-02-03 | 1136 |
| 1 | CALL | LUTZ | ANITA | 0122007 | 1938-05-26 | 440-555-2086 | 1242 W Lake Rd | Ashtabula | OH | 44004 | Right knee insert | 2017-02-22 | HK310-3-09 lot H048722 | 2010-05-13 | 1117 |
| 1 | CALL | LUTZ | YVONNE | 0104469 | 1967-07-03 | 814-555-7295 | 4574 Liberty St | Harborcreek | PA | 16421 | Right hip liner | 2024-08-09 | SL720-36-52 lot S030525 | 2016-05-20 | 1117 |
| 1 | CALL | MAJEWSKI | CYNTHIA | 0164867 | 1945-12-30 | 814-555-6822 | 8718 Cascade St | Erie | PA | 16506 | Left hip liner | 2019-08-22 | SL720-36-54 lot S055087 | 2011-04-18 | 1120 |
| 1 | CALL | MALONE | WALTER | 0123351 | 1942-04-12 | 814-555-2429 | 5415 Greengarden Blvd | Edinboro | PA | 16412 | Right knee insert | 2020-12-29 | HK320-3-09 lot H096288 | 2013-10-08 | 1117 |
| 1 | CALL | MANCINI | GERALD | 0145752 | 1941-05-12 | 814-555-6326 | 9767 Wattsburg Rd | Erie | PA | 16511 | Right knee insert | 2017-04-11 | HK310-5-13 lot H093909 | 2011-10-18 | 1117 |
| 1 | CALL | MARSH | BARBARA | 0120240 | 1947-03-23 | 814-555-3456 | 2673 Cascade St | Erie | PA | 16510 | Left hip liner | 2020-06-10 | SL720-36-54 lot S055087 | 2011-04-18 | 1136 |
| 1 | CALL | MARSH | KENNETH | 0156188 | 1970-08-11 | 814-555-9213 | 4139 Greengarden Blvd | Harborcreek | PA | 16421 | Left hip liner | 2022-01-14 | SL720-32-50 lot S043156 | 2012-10-22 | 1117 |
| 1 | CALL | MINADEO | JOYCE | 0103699 | 1952-05-12 | 814-555-3361 | 9797 Cherry St | Erie | PA | 16508 | Right knee insert | 2024-10-17 | HK320-3-11 lot H047897 | 2015-10-23 | no group charge |
| 1 | CALL | MINADEO | PAULA | 0122824 | 1942-07-18 | 814-555-5935 | 5823 Colonial Ave | Erie | PA | 16508 | Left hip liner | 2022-06-01 | SL720-36-58 lot S087930 | 2012-12-17 | 1142 |
| 1 | CALL | MINADEO | ROBERT | 0185342 | 1969-08-22 | 814-555-4658 | 4235 Raspberry St | Harborcreek | PA | 16421 | Right hip liner | 2022-08-08 | SL720-36-52 lot S033274 | 2016-07-11 | 1120 |
| 1 | CALL | NOWAK | CYNTHIA | 0118761 | 1941-07-19 | 814-555-0499 | 8621 E Lake Rd | Erie | PA | 16509 | Right hip liner | 2020-01-02 | SL720-36-58 lot S049195 | 2014-04-02 | 1120 |
| 1 | CALL | NYBERG | BERNARD | 0125586 | 1966-02-20 | 814-555-0446 | 7270 E Lake Rd | Erie | PA | 16510 | Left hip liner | 2023-11-10 | SL720-36-54 lot S022349 | 2014-04-21 | no group charge |
| 1 | CALL | ODELL | JOYCE | 0117658 | 1960-08-28 | 814-555-6599 | 8974 Sassafras St | Erie | PA | 16511 | Left knee insert | 2024-07-17 | HK320-4-13 lot H055367 | 2017-10-03 | 1142 |
| 1 | CALL | PAWLAK | DENNIS | 0162720 | 1962-06-06 | 814-555-7306 | 3271 Peach St | North East | PA | 16428 | Left knee insert | 2023-01-31 | HK320-4-11 lot H095029 | 2014-07-13 | 1142 |
| 1 | CALL | PEEBLES | ROBERT | 0125265 | 1966-12-22 | 440-555-2235 | 3465 W 26th St | Ashtabula | OH | 44004 | Right knee insert | 2024-01-18 | HK310-2-11 lot H062519 | 2015-02-21 | 1142 |
| 1 | CALL | QUIGGLE | RUSSELL | 0179910 | 1961-01-30 | 814-555-7935 | 6367 Washington Ave | Erie | PA | 16511 | Right hip liner | 2022-01-11 | SL720-32-50 lot S043156 | 2012-10-22 | 1136 |
| 1 | CALL | RHODES | PHILIP | 0146408 | 1950-07-15 | 814-555-4396 | 4648 Depot Rd | Erie | PA | 16510 | Left knee insert | 2022-01-24 | HK320-3-09 lot H096288 | 2013-10-08 | 1120 |
| 1 | CALL | RICCI | CYNTHIA | 0140399 | 1951-09-30 | 814-555-8939 | 7293 Washington Ave | Harborcreek | PA | 16421 | Left knee insert | 2024-09-20 | HK310-3-11 lot H038416 | 2017-11-24 | 1117 |
| 1 | CALL | ROHDE | PAULA | 0126997 | 1956-10-22 | 814-555-2497 | 5690 Norcross Rd | Erie | PA | 16502 | Left hip liner | 2023-10-27 | SL720-36-52 lot S030525 | 2016-05-20 | 1117 |
| 1 | CALL | RUTKOWSKI | JUDITH | 0118455 | 1938-11-18 | 814-555-9966 | 3943 Liberty St | Girard | PA | 16417 | Left knee insert | 2017-09-13 | HK310-4-11 lot H071991 | 2012-09-12 | 1136 |
| 1 | CALL | SABATINO | KATHLEEN | 0133713 | 1962-09-01 | 814-555-5825 | 683 Zuck Rd | Waterford | PA | 16441 | Left hip liner | 2018-04-06 | SL720-32-52 lot S051380 | 2013-01-17 | 1120 |
| 1 | CALL | SANTORO | ALLEN | 0136639 | 1955-07-23 | 814-555-0900 | 1814 Hershey Rd | Waterford | PA | 16441 | Right knee insert | 2024-08-23 | HK310-2-11 lot H036635 | 2016-02-09 | 1120 |
| 1 | CALL | SHREVE | SHARON | 0129498 | 1951-11-01 | 814-555-0816 | 2383 Depot Rd | Erie | PA | 16508 | Left knee insert | 2017-07-03 | HK310-5-13 lot H093909 | 2011-10-18 | 1120 |
| 1 | CALL | SNYDER | JAMES | 0164253 | 1969-09-13 | 814-555-3774 | 5942 Zimmerly Rd | Erie | PA | 16510 | Left knee insert | 2021-09-28 | HK310-5-13 lot H040873 | 2013-07-01 | 1120 |
| 1 | CALL | SZYMANSKI | DEBRA | 0145595 | 1944-01-04 | 814-555-8121 | 5773 Old French Rd | Erie | PA | 16505 | Right knee insert | 2015-11-23 | HK320-3-11 lot H045242 | 2010-09-19 | 1117 |
| 1 | CALL | TANNER | COLLEEN | 0134535 | 1946-11-26 | 814-555-5062 | 2368 Liberty St | Harborcreek | PA | 16421 | Left hip liner | 2020-04-23 | SL720-28-50 lot S045692 | 2012-01-19 | 1117 |
| 1 | CALL | TATE | REGINA | 0125903 | 1945-10-15 | 716-555-5439 | 1866 Parade St | Ripley | NY | 14775 | Left knee insert | 2024-04-16 | HK310-4-11 lot H077020 | 2016-08-06 | 1104 |
| 1 | CALL | TOMCZAK | DARLENE | 0124241 | 1962-05-16 | 814-555-3251 | 9160 Shannon Rd | Erie | PA | 16511 | Right hip liner | 2020-04-29 | SL720-28-50 lot S091476 | 2011-02-10 | 1120 |
| 1 | CALL | TOMCZAK | MARLENE | 0102764 | 1948-05-29 | 814-555-5746 | 6361 Depot Rd | Erie | PA | 16502 | Right knee insert | 2023-03-03 | HK320-5-11 lot H083707 | 2013-12-23 | 1142 |
| 1 | CALL | TROVATO | CYNTHIA | 0140815 | 1962-05-06 | 814-555-2797 | 3776 Pine Ave | Erie | PA | 16509 | Right hip liner | 2023-10-26 | SL720-36-54 lot S080142 | 2015-10-27 | 1104 |
| 1 | CALL | TROVATO | JOSEPH | 0175109 | 1959-08-09 | 814-555-0693 | 4435 Old French Rd | Meadville | PA | 16335 | Left hip liner | 2024-02-02 | SL720-36-52 lot S030525 | 2016-05-20 | 1117 |
| 1 | CALL | VITALE | DOLORES | 0141043 | 1972-07-28 | 716-555-3358 | 3765 Greengarden Blvd | Ripley | NY | 14775 | Left hip liner | 2023-11-07 | SL720-36-52 lot S033274 | 2016-07-11 | 1136 |
| 1 | CALL | WURST | PEGGY | 0114626 | 1949-12-25 | 814-555-1784 | 4498 W Lake Rd | Erie | PA | 16510 | Right hip liner | 2022-04-01 | SL720-36-52 lot S033274 | 2016-07-11 | no group charge |

… (127 more rows and more columns in the original file)

**Sheet: Unit list**

| Affected units in the extract, recall RA-2026-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 248 affected units logged as implanted or opened, one line each, in order of surgery date. The letter is the line of Corvane's reply form. Shaded: 5 units counted as in place because removal could not be confirmed. Three more log lines (cases C14-00093, C14-00095, C20-00041) show an affected unit … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reply form line | What became of it | Catalog no. | Lot | Sterilized | Surgery date | Case | Line | MRN today | MRN on the case | Last name | First name | Joint | Side | Priority | Removed on or before |
| G | Implanted, in place | SL720-28-50 | S091476 | 2011-02-10 | 2012-02-09 | C12-00020 | 4 | 0184685 | 0184685 | SECHRIST | FRANK | hip | L | 2 |   |
| E | Implanted, since removed | SL720-36-58 | S034872 | 2011-11-06 | 2012-02-14 | C12-00022 | 4 | 0178263 | 0178263 | LOOMIS | CHESTER | hip | L | 2 | 2012-05-02 |
| E | Implanted, since removed | HK310-5-13 | H081172 | 2010-02-03 | 2012-03-12 | C12-00035 | 4 | 0122968 | 0122968 | BRANDT | NORMAN | knee | R | 2 | 2013-10-11 |
| G | Implanted, in place | HK310-3-09 | H048722 | 2010-05-13 | 2012-04-25 | C12-00073 | 4 | 0180451 | 0180451 | DOUGHERTY | LINDA | knee | R | 2 |   |
| G | Implanted, in place | SL720-28-50 | S045692 | 2012-01-19 | 2012-05-02 | C12-00074 | 4 | 0169211 | 0169211 | SWEENEY | STANLEY | hip | L | 2 |   |
| G | Implanted, in place | HK320-3-11 | H045242 | 2010-09-19 | 2012-06-13 | C12-00088 | 4 | 0164787 | 0164787 | JOBES | BARBARA | knee | R | 2 |   |
| G | Implanted, in place | HK320-5-11 | H091204 | 2011-10-28 | 2012-06-18 | C12-00091 | 4 | 0186725 | 0186725 | LOOMIS | RALPH | knee | L | 2 |   |
| G | Implanted, in place | SL720-36-56 | S038078 | 2011-04-21 | 2012-06-28 | C12-00097 | 4 | 0114772 | 0114772 | HUTCHINS | GLORIA | hip | R | 2 |   |
| G | Implanted, in place | SL720-28-50 | S091476 | 2011-02-10 | 2012-06-28 | C12-00097 | 8 | 0114772 | 0114772 | HUTCHINS | GLORIA | hip | L | 2 |   |
| G | Implanted, in place | HK310-3-09 | H028124 | 2011-10-23 | 2012-07-18 | C12-00109 | 4 | 0121806 | 0121806 | BARR | LAWRENCE | knee | L | 2 |   |
| G | Implanted, in place | HK310-3-09 | H028124 | 2011-10-23 | 2012-07-20 | C12-00112 | 4 | 0108070 | 0108070 | BARTLETT | CAROL | knee | L | 2 |   |
| G | Implanted, in place | HK310-2-09 | H039857 | 2011-05-09 | 2012-09-27 | C12-00157 | 4 | 0164787 | 0164787 | JOBES | BARBARA | knee | L | 2 |   |
| F | Implanted, patient deceased | HK310-2-09 | H039857 | 2011-05-09 | 2012-10-09 | C12-00169 | 4 | 0182906 | 0182906 | MINADEO | GARY | knee | R | 2 |   |
| G | Implanted, in place | SL720-36-52 | S040864 | 2011-03-12 | 2012-11-01 | C12-00176 | 4 | 0153123 | 0153123 | MAHONEY | BARBARA | hip | R | 2 |   |
| E | Implanted, since removed | SL720-36-54 | S056892 | 2012-04-03 | 2012-12-06 | C12-00197 | 4 | 0135997 | 0109376 | EDDY | FRANK | hip | R | 2 | 2017-02-22 |
| G | Implanted, in place | HK310-3-09 | H048722 | 2010-05-13 | 2012-12-10 | C12-00200 | 4 | 0150645 | 0150645 | YOUNGS | BEVERLY | knee | L | 2 |   |
| G | Implanted, in place | SL720-36-58 | S034872 | 2011-11-06 | 2012-12-28 | C12-00212 | 4 | 0112495 | 0112495 | NOLAN | LEROY | hip | R | 2 |   |
| G | Implanted, in place | SL720-36-52 | S040864 | 2011-03-12 | 2012-12-28 | C12-00212 | 8 | 0112495 | 0112495 | NOLAN | LEROY | hip | L | 2 |   |
| G | Implanted, in place | SL720-36-56 | S038078 | 2011-04-21 | 2013-01-04 | C13-00005 | 4 | 0178363 | 0178363 | SNYDER | ELEANOR | hip | R | 2 |   |
| D | Opened, not implanted | SL720-36-54 | S055087 | 2011-04-18 | 2013-01-09 | C13-00007 | 5 | 0165682 | 0165682 | ZIMMER | PATRICIA | hip | L |   |   |
| G | Implanted, in place | HK310-2-09 | H039857 | 2011-05-09 | 2013-01-16 | C13-00010 | 4 | 0109273 | 0109273 | CARLSON | JOSEPH | knee | L | 2 |   |
| E | Implanted, since removed | HK310-1-09 | H076064 | 2010-03-01 | 2013-01-24 | C13-00019 | 4 | 0103788 | 0158009 | HAAS | YVONNE | knee | R | 2 | 2014-08-08 |
| G | Implanted, in place | HK320-4-11 | H086593 | 2012-07-03 | 2013-01-31 | C13-00023 | 4 | 0119346 | 0119346 | ESPOSITO | THEODORE | knee | L | 2 |   |
| G | Implanted, in place | HK310-1-09 | H076064 | 2010-03-01 | 2013-02-08 | C13-00028 | 4 | 0158741 | 0158741 | ASHBY | RICHARD | knee | R | 2 |   |
| G | Implanted, in place | HK310-3-11 | H022566 | 2012-05-03 | 2013-02-14 | C13-00031 | 4 | 0142403 | 0107973 | DONAHUE | FRANCIS | knee | R | 2 |   |
| E | Implanted, since removed | HK310-2-09 | H039857 | 2011-05-09 | 2013-02-15 | C13-00038 | 4 | 0158336 | 0158336 | PEEBLES | STANLEY | knee | L | 2 | 2014-08-11 |
| G | Implanted, in place | HK310-4-11 | H046982 | 2011-11-24 | 2013-02-18 | C13-00041 | 4 | 0155343 | 0155343 | GALLAGHER | NORMA | knee | R | 2 |   |
| G | Implanted, in place | HK310-2-09 | H039857 | 2011-05-09 | 2013-03-19 | C13-00053 | 4 | 0154668 | 0160034 | TROYER | BERNARD | knee | R | 2 |   |
| E | Implanted, since removed | HK320-4-11 | H086593 | 2012-07-03 | 2013-04-12 | C13-00070 | 4 | 0163930 | 0163930 | RUTKOWSKI | CONSTANCE | knee | R | 2 | 2013-12-09 |
| G | Implanted, in place | SL720-36-52 | S077778 | 2012-10-17 | 2013-05-21 | C13-00089 | 4 | 0104862 | 0104862 | COLANGELO | SHARON | hip | L | 2 |   |
| E | Implanted, since removed | HK310-4-11 | H046982 | 2011-11-24 | 2013-05-24 | C13-00094 | 4 | 0145805 | 0145805 | HAAS | DEBRA | knee | L | 2 | 2014-08-19 |
| G | Implanted, in place | HK310-3-09 | H028124 | 2011-10-23 | 2013-05-29 | C13-00099 | 4 | 0170947 | 0170947 | HAMMOND | LOUIS | knee | R | 2 |   |
| G | Implanted, in place | HK320-4-11 | H086593 | 2012-07-03 | 2013-06-11 | C13-00107 | 4 | 0139219 | 0139219 | KOEHLER | RITA | knee | R | 2 |   |
| E | Implanted, since removed | HK310-5-13 | H081172 | 2010-02-03 | 2013-06-17 | C13-00110 | 4 | 0150240 | 0150240 | OKONSKI | LEROY | knee | L | 2 | 2019-10-18 |
| G | Implanted, in place | HK310-1-09 | H076064 | 2010-03-01 | 2013-06-18 | C13-00111 | 4 | 0149590 | 0149590 | ROHDE | VINCENT | knee | L | 2 |   |
| G | Implanted, in place | HK310-1-09 | H076064 | 2010-03-01 | 2013-06-21 | C13-00116 | 4 | 0182307 | 0182307 | TOMCZAK | JOYCE | knee | L | 2 |   |
| G | Implanted, in place | SL720-36-56 | S050853 | 2012-11-29 | 2013-07-29 | C13-00147 | 4 | 0163711 | 0163711 | EBERLE | JOAN | hip | R | 2 |   |
| G | Implanted, in place | HK310-5-13 | H081172 | 2010-02-03 | 2013-07-30 | C13-00149 | 4 | 0162747 | 0162747 | MINADEO | JOYCE | knee | R | 2 |   |
| G | Implanted, in place | HK310-4-11 | H046982 | 2011-11-24 | 2013-08-05 | C13-00156 | 4 | 0147025 | 0147025 | BARR | DARLENE | knee | L | 2 |   |
| G | Implanted, in place | HK310-2-09 | H052186 | 2012-05-14 | 2013-08-16 | C13-00157 | 4 | 0151667 | 0151667 | SABATINO | CONSTANCE | knee | L | 2 |   |
| G | Implanted, in place | HK310-3-09 | H048722 | 2010-05-13 | 2013-08-30 | C13-00163 | 4 | 0177214 | 0177214 | PRATT | VICTOR | knee | L | 2 |   |
| E | Implanted, since removed | HK310-3-11 | H022566 | 2012-05-03 | 2013-09-12 | C13-00178 | 4 | 0112208 | 0112208 | PIZZO | SHIRLEY | knee | R | 2 | 2019-03-12 |
| G | Implanted, in place | HK310-3-11 | H022566 | 2012-05-03 | 2013-09-26 | C13-00188 | 4 | 0150240 | 0150240 | OKONSKI | LEROY | knee | R | 2 |   |
| G | Implanted, in place | SL720-36-52 | S040864 | 2011-03-12 | 2013-09-27 | C13-00189 | 4 | 0152225 | 0152225 | SECHRIST | LORETTA | hip | L | 2 |   |
| E | Implanted, since removed | HK310-3-09 | H048722 | 2010-05-13 | 2013-10-02 | C13-00190 | 4 | 0172943 | 0172943 | IACOBUCCI | RICHARD | knee | L | 2 | 2014-06-03 |
| G | Implanted, in place | HK310-5-13 | H040873 | 2013-07-01 | 2013-10-11 | C13-00198 | 4 | 0158606 | 0158606 | MCCRAY | DENNIS | knee | R | 2 |   |
| G | Implanted, in place | HK320-3-11 | H045242 | 2010-09-19 | 2013-10-18 | C13-00203 | 4 | 0153736 | 0153736 | SLOAN | LORETTA | knee | L | 2 |   |
| E | Implanted, since removed | SL720-36-56 | S038078 | 2011-04-21 | 2013-11-01 | C13-00209 | 4 | 0114285 | 0114285 | YOST | CONSTANCE | hip | R | 2 | 2014-10-06 |
| E | Implanted, since removed | HK310-1-09 | H076064 | 2010-03-01 | 2013-12-16 | C13-00244 | 4 | 0139606 | 0139606 | FARRELL | CHRISTINE | knee | R | 2 | 2017-03-15 |
| G | Implanted, in place | HK320-5-11 | H091204 | 2011-10-28 | 2013-12-18 | C13-00246 | 4 | 0121111 | 0121111 | PRATT | EDWARD | knee | L | 2 |   |
| G | Implanted, in place | HK320-5-11 | H091204 | 2011-10-28 | 2013-12-19 | C13-00249 | 4 | 0168715 | 0168715 | RILEY | JOAN | knee | R | 2 |   |
| G | Implanted, in place | HK320-5-11 | H091204 | 2011-10-28 | 2014-01-02 | C14-00001 | 4 | 0130863 | 0130863 | VOGEL | ELAINE | knee | R | 2 |   |
| E | Implanted, since removed | HK320-3-09 | H096288 | 2013-10-08 | 2014-02-05 | C14-00023 | 4 | 0105211 | 0105211 | KRAUSE | GARY | knee | L | 2 | 2016-09-29 |
| G | Implanted, in place | HK320-5-11 | H091204 | 2011-10-28 | 2014-02-28 | C14-00044 | 4 | 0141008 | 0119410 | ODELL | BERNARD | knee | L | 2 |   |
| E | Implanted, since removed | SL720-36-58 | S034872 | 2011-11-06 | 2014-03-13 | C14-00054 | 4 | 0117802 | 0117802 | WOLFE | DIANE | hip | L | 2 | 2015-09-18 |
| F | Implanted, patient deceased | HK320-3-11 | H045242 | 2010-09-19 | 2014-03-19 | C14-00063 | 4 | 0149174 | 0149174 | TATE | MAXINE | knee | L | 2 |   |
| G | Implanted, in place | HK310-3-09 | H048722 | 2010-05-13 | 2014-03-21 | C14-00065 | 4 | 0174798 | 0121808 | CONLEY | DOLORES | knee | R | 2 |   |

… (191 more rows and more columns in the original file)

**Sheet: Reply form counts**

| Counts for Corvane's reply form, recall RA-2026-07, account 40718 |   |   |   |
|---|---|---|---|
| Units, not patients. This tab holds no patient details, but the rest of this workbook does. Send Corvane the separate counts-only file. |   |   |   |
| Line | Count of affected units | Units | Where the number comes from |
| A | Received | 269 | Corvane shipment history, 09/01/2011 to 05/01/2026: affected lots shipped |
| B | Returned to Corvane | 9 | Same history: affected lots returned, the last on 01/06/2025 |
| C | On hand | 6 | OR Materials shelf count of 05/05/2026 |
| D | Opened, not implanted | 5 | Unit list |
| E | Implanted, since removed | 28 | Unit list. Two of these patients have since died |
| F | Implanted, patient deceased | 21 | Unit list |
| G | Implanted, in place | 194 | Unit list. Includes 5 units whose removal could not be confirmed |
| H | Not located | 6 | What is left of line A. The six lots are below |
|   | Lines B to H | 269 | Agrees with line A |
| Line H: the six units not located |   |   |   |
| Catalog no. | Lot | Units | Where it probably went. Each needs the implant sheet to confirm |
| HK310-2-09 | H052186 | 1 | Case C14-00246: lot typed H025186, two digits swapped. No such lot was ever shipped here |
| HK310-3-11 | H060197 | 1 | Case C15-00075: lot logged as "SEE STICKER". The only unit of this catalog number not traced |
| HK320-3-11 | H059735 | 1 | Case C13-00236: lot typed H057935, two digits swapped. No such lot was ever shipped here |
| HK320-4-11 | H097147 | 1 | Case C18-00103: lot blank. Probably this lot or H085866, which is not recalled |
| SL720-32-50 | S087216 | 1 | Case C17-00280: lot typed S078216, two digits swapped. No such lot was ever shipped here |
| SL720-32-52 | S040636 | 1 | No log line points to it. Perhaps one of the three hip replacements of July 2016 with no implants logged |
| Line C: affected units in the OR implant room on 05/05/2026 |   |   |   |
| Catalog no. | Lot | Units | Bin on the count sheet |
| HK310-1-09 | H044071 | 1 | K01 |
| HK320-2-09 | H088236 | 1 | K09 |
| HK320-2-09 | H039325 | 1 | K01 |
| HK320-3-11 | H031075 | 1 | K03 (note: box corner crushed) |
| HK320-5-11 | H063925 | 1 | K07 |
| SL720-28-50 | S084660 | 1 | H01 |

**Sheet: Check first**

| Records somebody has to look up |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shaded: patients on the contact list whose call is on hold. "Lot not confirmed" and "No OR log" patients are not on the contact list. If a sheet shows a recalled lot, have the log corrected and the patient will appear on the next run, or add them by hand. A patient can have more than one line. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question | On contact list? | Last name | First name | MRN | Date of birth | Phone | Date | Case | Joint | What the record shows | What we know | What to do | Who can answer |
| Removal not confirmed | Yes, held | JOBES | BARBARA | 0164787 | 1938-04-04 | 814-555-9659 | 2014-05-19 | C12-00088 | Right knee | HK320-3-11 lot H045242, implanted 06/13/2012 | 05/19/2014 hospital code 8006 (removal of knee prosthesis): side not recorded | Read the operative note: is the recalled part out? | OR records or the surgeon |
| Removal not confirmed | Yes, held | JOBES | BARBARA | 0164787 | 1938-04-04 | 814-555-9659 | 2014-05-19 | C12-00157 | Left knee | HK310-2-09 lot H039857, implanted 09/27/2012 | 05/19/2014 hospital code 8006 (removal of knee prosthesis): side not recorded | Read the operative note: is the recalled part out? | OR records or the surgeon |
| Removal not confirmed | Yes, held | ASHBY | RICHARD | 0158741 | 1949-07-22 | 814-555-9583 | 2016-07-28 | C13-00028 | Right knee | HK310-1-09 lot H076064, implanted 02/08/2013 | 07/28/2016 charge 27486 (knee revision, one component): no OR log for that day | Read the operative note: is the recalled part out? | OR records or the surgeon |
| Removal not confirmed | Yes, held | KOEHLER | RITA | 0139219 | 1961-03-26 | 814-555-0880 | 2016-08-16 | C13-00107 | Right knee | HK320-4-11 lot H086593, implanted 06/11/2013 | 08/16/2016 charge 27486 (knee revision, one component): no OR log for that day | Read the operative note: is the recalled part out? | OR records or the surgeon |
| Possible duplicate MRN | Yes, held | VOGEL | PHILIP | 0115778 | 1955-11-29 | 814-555-6696 | 2015-07-23 | C15-00159 | Right knee | HK320-3-11 lot H045242, implanted 07/23/2015 | MRN 0142972 has the same name and birth date. Under it: 08/07/2017 right knee revision, femoral and entire tibial component | MPI desk: one person or two? | MPI desk (Carl Luna) |
| Hospice | Yes, held | LOOMIS | RALPH | 0186725 | 1947-06-06 | 814-555-2228 | 2025-11-12 | C12-00091 | Left knee | HK320-5-11 lot H091204, implanted 06/18/2012 | Discharged to hospice 11/12/2025 | Surgeon to decide whether and how to call | The surgeon |
| Hospice | Yes, held | MAHONEY | BARBARA | 0153123 | 1943-04-19 | 814-555-5299 | 2026-02-25 | C12-00176 | Right hip | SL720-36-52 lot S040864, implanted 11/01/2012 | Discharged to hospice 02/25/2026 | Surgeon to decide whether and how to call | The surgeon |
| Lot not confirmed | No | CONLEY | GARY | 0139531 | 1948-10-15 | 440-555-3261 | 2013-12-06 | C13-00236 | Left knee | HK320-3-11, lot logged as "H057935" | Probably recalled. Two digits swapped from recalled lot H059735. Units of this catalog number not traced: H059735 (RECALLED, 1). | Read the lot off the implant sticker sheet | OR records |
| Lot not confirmed | No | HESS | PAULA | 0158053 | 1940-03-03 | 814-555-0460 | 2014-05-07 | C14-00095 | Right knee | HK310-2-11, lot logged as "UNREADABLE" | Probably not recalled. Units of this catalog number not traced: H083454 (not recalled, 1). | Read the lot off the implant sticker sheet | OR records |
| Lot not confirmed | No | LINDQVIST | CYNTHIA | 0182626 | 1947-11-08 | 814-555-5215 | 2014-10-16 | C14-00246 | Left knee | HK310-2-09, lot logged as "H025186" | Probably recalled. Two digits swapped from recalled lot H052186. Units of this catalog number not traced: H052186 (RECALLED, 1). | Read the lot off the implant sticker sheet | OR records |
| Lot not confirmed | No | ODELL | THERESA | 0152099 | 1947-12-17 | 814-555-4388 | 2015-04-06 | C15-00075 | Left knee | HK310-3-11, lot logged as "SEE STICKER" | Probably recalled. Units of this catalog number not traced: H060197 (RECALLED, 1). | Read the lot off the implant sticker sheet | OR records |
| Lot not confirmed | No | DOUGHERTY | THOMAS | 0184434 | 1956-09-10 | 814-555-9152 | 2017-05-02 | C17-00114 | Right hip | SL720-36-54, lot logged as "N/A" | Probably not recalled. Units of this catalog number not traced: S092572 (not recalled, 1). | Read the lot off the implant sticker sheet | OR records |
| Lot not confirmed | No | VANDERHOOF | GARY | 0143970 | 1947-08-28 | 814-555-7218 | 2017-10-06 | C17-00280 | Right hip | SL720-32-50, lot logged as "S078216" | Probably recalled. Two digits swapped from recalled lot S087216. Units of this catalog number not traced: S087216 (RECALLED, 1). | Read the lot off the implant sticker sheet | OR records |
| Lot not confirmed | No | STEINER | LOIS | 0116147 | 1954-08-11 | 814-555-1054 | 2018-05-21 | C18-00103 | Left knee | HK320-4-11, lot logged as blank | Could be either. Units of this catalog number not traced: H085866 (not recalled, 1), H097147 (RECALLED, 1). | Read the lot off the implant sticker sheet | OR records |
| No OR log | No | JOBES | ALAN | 0141064 | 1964-01-23 | 814-555-8357 | 2016-07-11 |   | Left knee | charge 27447 (total knee replacement); hospital code 0SRD0J9 (replacement of left knee joint) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | No | CONLEY | JOAN | 0116651 | 1958-07-14 | 814-555-3199 | 2016-07-12 |   | Right knee | charge 27447 (total knee replacement); hospital code 0SRC0J9 (replacement of right knee joint) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | No | PEEBLES | SHARON | 0148211 | 1939-01-24 | 814-555-9851 | 2016-07-14 |   | Left knee | charge 27447 (total knee replacement); hospital code 0SRD0J9 (replacement of left knee joint) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | No | VOGEL | RICHARD | 0169903 | 1952-12-11 | 814-555-2786 | 2016-07-15 |   | Right knee | charge 27447 (total knee replacement); hospital code 0SRC0J9 (replacement of right knee joint) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | No | ASHBY | CLIFFORD | 0177945 | 1958-03-05 | 440-555-1593 | 2016-07-21 |   | Right hip | hospital code 0SR904A (replacement of right hip joint) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | No | ROHDE | CLIFFORD | 0130480 | 1942-11-18 | 814-555-0982 | 2016-07-26 |   | Right hip | charge 27130 (total hip replacement); hospital code 0SR904A (replacement of right hip joint) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | No | LEONE | DARLENE | 0171381 | 1964-12-01 | 814-555-4659 | 2016-07-27 |   | Left hip | charge 27130 (total hip replacement); hospital code 0SRB04A (replacement of left hip joint) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | Yes, held | ASHBY | RICHARD | 0158741 | 1949-07-22 | 814-555-9583 | 2016-07-28 |   | Right knee | charge 27486 (knee revision, one component) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | No | HUTCHINS | RUTH | 0163615 | 1948-07-03 | 814-555-3768 | 2016-08-01 |   | Right knee | charge 27447 (total knee replacement); hospital code 0SRC0J9 (replacement of right knee joint) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | No | FULLER | LOUIS | 0115439 | 1955-05-31 | 814-555-1490 | 2016-08-12 |   | Left knee | charge 27447 (total knee replacement); hospital code 0SRD0J9 (replacement of left knee joint) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| No OR log | Yes, held | KOEHLER | RITA | 0139219 | 1961-03-26 | 814-555-0880 | 2016-08-16 |   | Right knee | charge 27486 (knee revision, one component) | No implants logged for this surgery | Find the paper implant sheet; key it or tell us the lot | OR records or OR Materials |
| Death on retired MRN only | No | KITCHEN | RALPH | 0168383 | 1942-12-01 | 814-555-0299 | 2025-11-26 | C15-00051 | Right hip | SL720-36-54 lot S022349, implanted 03/23/2015 | Death 11/26/2025 is on a retired MRN; the MRN in use shows none | Registration: confirm the death and correct the live record | Registration |
| 2017 recall RA-2017-02, left off in error (not a query result) | Yes, call | PAWLAK | NANCY | 0167109 | 1935-01-31 | 716-555-1305 | 2014-08-12 | C14-00165 | Left hip | Strand femoral head lot C357915, also in place | Version 1.3 dropped this patient because the right hip was revised on 09/07/2015 | Decide what the patient is told about the femoral head | Director of Quality |
| 2017 recall RA-2017-02, left off in error (not a query result) | Yes, call | CONLEY | GLORIA | 0182917 | 1953-06-08 | 814-555-7832 | 2014-05-26 | C14-00117 | Left hip | Strand femoral head lot C811308, also in place | Version 1.3 dropped this patient because the right hip was revised on 01/09/2015 | Decide what the patient is told about the femoral head | Director of Quality |

## RA-2026-07\_reply\_form\_acct40718\_FOR\_CORVANE.xlsx

[Open the file](output/RA-2026-07_reply_form_acct40718_FOR_CORVANE.xlsx) · Excel workbook, 7 KB

**Sheet: Reply form**

| Reply form, recall RA-2026-07 |   |   |
|---|---|---|
| Account number: 40718   Harborcreek Orthopaedic Hospital |   |   |
| Line | Count of affected units | Units |
| A | Received | 269 |
| B | Returned to Corvane | 9 |
| C | On hand | 6 |
| D | Opened, not implanted | 5 |
| E | Implanted, since removed | 28 |
| F | Implanted, patient deceased | 21 |
| G | Implanted, in place | 194 |
| H | Not located | 6 |
|   | Lines B to H (must equal line A) | 269 |
| Counted from hospital records to 05/08/2026, shelf count of 05/05/2026 and Corvane shipment history to 05/01/2026. Includes Recall Update 1. |   |   |
| Completed by: |   |   |
| Title: |   |   |
| Date: |   |   |
