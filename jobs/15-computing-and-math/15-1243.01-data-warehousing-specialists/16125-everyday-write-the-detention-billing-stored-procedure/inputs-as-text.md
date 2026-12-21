# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Detention\_Billing\_Rules\_2026-07.docx

[Open the file](inputs/Detention_Billing_Rules_2026-07.docx) · Word document, 38 KB

Pontotoc Ridge Transport, Inc. \| Tariff 100-H, item 310 \| Stops dated July 1, 2026 and after  
Prepared by Tammy Yoshida, Billing. Approved by Rosa Ramos, Controller, June 24, 2026

#### Which stops count

- Live loads and live unloads only. No detention on drop and hook or preloaded trailers.

- Our trucks and owner-operators only. Brokered-out freight is settled by the brokerage.

- Nothing on voided loads.

#### Whose terms apply

Go by the bill-to on the load and the stop date. If the bill-to has its own contract row in force that day, use it. If not, use its parent’s row if the parent has one in force. If neither does, use the standard tariff. Use one contract row only: anything blank on that row falls back to the standard tariff, not to the parent.

Standard tariff from July 1: 120 minutes free at pickup or delivery, \$65 an hour dry (\$80 reefer), 15-minute increments, 8 hours maximum per stop, 30 minutes late grace, no notice needed. The reefer rate goes with reefer equipment; everything else is dry.

#### The clock

- In and out times come from the driver’s macro. If a macro is missing, use the geofence time for that one.

- The clock starts when the truck arrives or when the appointment opens, whichever is later. First come, first served stops have no appointment, so it starts at arrival.

- It stops when the truck departs.

- Take off the free time, then count only completed increments. 44 minutes over on 15-minute increments bills 30.

- Apply the maximum hours last. Minutes times the hourly rate gives the charge.

#### What gets a line

Every stop that runs at least one full increment past free time gets a line, even if we end up not billing it. So does every stop with bad times. Stops that never got that far get no line. Work down this table and stop at the first one that fits:

| **If**                                                                                                                  | **Status** | **Reason** | **Billed**                                                                           |
|-------------------------------------------------------------------------------------------------------------------------|------------|------------|--------------------------------------------------------------------------------------|
| An in or out time is still missing after checking the geofence, or the out time is earlier than the in time             | HOLD       | BAD_TIMES  | 0\. We can’t work out a charge, so minutes stay blank and the calculated amount is 0 |
| A layover was keyed on the stop. The layover charge replaces detention                                                  | WAIVE      | LAYOVER    | 0, but show the calculated amount                                                    |
| The truck arrived later than the appointment close plus the grace minutes. Doesn’t apply to first come, first served    | WAIVE      | LATE       | 0, but show the calculated amount                                                    |
| The terms require notice, and dispatch sent none or sent it after free time ran out. Notice at the exact minute is fine | HOLD       | NO_NOTICE  | 0, but show the calculated amount                                                    |
| None of the above                                                                                                       | BILL       | OK         | The calculated amount                                                                |

My group works the HOLD lines by hand. Once a line has an invoice number on it, it must not change or come back a second time, even if the month is run again.

#### Examples

| **Stop**                                                                               | **Clock**                                                                       | **Result**                                   |
|----------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|----------------------------------------------|
| Standard, van, delivery. Appointment 8:00. In 7:40, out 11:20                          | 8:00 to 11:20 = 200 min. 80 over, counts as 75                                  | 1.25 hr x \$65 = \$81.25. BILL / OK          |
| Standard, reefer, pickup, first come first served. In 6:10, out 13:00                  | 6:10 to 13:00 = 410 min. 290 over, counts as 285                                | 4.75 hr x \$80 = \$380.00. BILL / OK         |
| Hearth & Main, van, delivery. Window 10:00 to 12:00. In 10:25, notice 11:50, out 14:40 | 10:25 to 14:40 = 255 min. 135 over, counts as 120 on their 60-minute increments | 2 hr x \$65 = \$130.00. BILL / OK            |
| Standard, van, pickup. Appointment 9:00. In 9:45, out 13:00                            | 9:45 to 13:00 = 195 min. 75 over, counts as 75                                  | Calculated \$81.25, billed \$0. WAIVE / LATE |
| Standard, flatbed, pickup. Appointment 8:00. In 7:55, out 19:30, no layover            | 8:00 to 19:30 = 690 min. 570 over, held to 480                                  | 8 hr x \$65 = \$520.00. BILL / OK            |

## dim\_customer.csv

[Open the file](inputs/dim_customer.csv) · CSV table, 5 KB

| customer\_key | customer\_id | customer\_name | parent\_customer\_id | city | state | segment\_cd | sales\_rep | credit\_status | row\_eff\_date | row\_exp\_date | current\_flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -1 | UNKNOWN | Unknown |   |   |   |   |   |   | 1900-01-01 |   | Y |
| 1001 | TANFUR | Tanglefoot Upholstery Mfg |   | New Albany | MS | FURN | E. Hudson | OPEN | 2019-01-01 | 2026-04-30 | N |
| 1002 | BRKHOM | Brookhollow Home Brands Inc |   | High Point | NC | FURN | E. Hudson | OPEN | 2019-01-01 |   | Y |
| 1003 | BRKCAS | Brookhollow Casegoods | BRKHOM | Pontotoc | MS | FURN | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1004 | BRKMOT | Brookhollow Motion Seating | BRKHOM | Ecru | MS | FURN | M. Coleman | OPEN | 2019-01-01 |   | Y |
| 1005 | SKYREC | Skyway Recliner Co |   | Saltillo | MS | FURN | E. Hudson | OPEN | 2019-01-01 | 2025-09-14 | N |
| 1006 | DAVSLE | Davis Lake Sleeper Sofas |   | Houlka | MS | FURN | House | OPEN | 2019-01-01 |   | Y |
| 1007 | CHIBED | Chickasaw Bedding LLC |   | Tupelo | MS | FURN | House | OPEN | 2019-01-01 |   | Y |
| 1008 | MAGLEA | Magnolia Leather &amp; Motion |   | Okolona | MS | FURN | House | OPEN | 2019-01-01 |   | Y |
| 1009 | TOWCRK | Town Creek Furniture |   | Verona | MS | FURN | House | OPEN | 2019-01-01 |   | Y |
| 1010 | HOLSPR | Holly Ridge Dinettes |   | Ripley | MS | FURN | House | OPEN | 2019-01-01 |   | Y |
| 1011 | CANCRK | Canaan Creek Chair |   | Ashland | MS | FURN | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1012 | FLXFOM | Flexrest Foam - Verona | FLXCOR | Verona | MS | COMP | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1013 | FLXPON | Flexrest Foam - Pontotoc | FLXCOR | Pontotoc | MS | COMP | E. Hudson | OPEN | 2019-01-01 |   | Y |
| 1014 | FLXCOR | Flexrest Corporation |   | Memphis | TN | COMP | M. Coleman | OPEN | 2019-01-01 |   | Y |
| 1015 | DIXSPR | Mid-South Spring &amp; Wire |   | Tupelo | MS | COMP | House | OPEN | 2019-01-01 |   | Y |
| 1016 | NETFRM | Northeast Frame &amp; Plywood |   | Baldwyn | MS | COMP | House | OPEN | 2019-01-01 |   | Y |
| 1017 | FULMEC | Fulton Mechanism Works |   | Fulton | MS | COMP | M. Coleman | OPEN | 2019-01-01 |   | Y |
| 1018 | TOMTEX | Tombigbee Textile Finishing |   | Amory | MS | COMP | E. Hudson | OPEN | 2019-01-01 |   | Y |
| 1019 | POLFIB | Polarfill Fiber Products |   | Belmont | MS | COMP | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1020 | STLTOM | Tenn-Tom Steel Processing | KESMTL | Columbus | MS | METL | House | OPEN | 2019-01-01 |   | Y |
| 1021 | KESMTL | Kessler Metals Group |   | Birmingham | AL | METL | E. Hudson | OPEN | 2019-01-01 |   | Y |
| 1022 | KESDEC | Kessler Coil - Decatur | KESMTL | Decatur | AL | METL | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1023 | AMOTUB | Amory Tube &amp; Pipe |   | Amory | MS | METL | E. Hudson | OPEN | 2019-01-01 |   | Y |
| 1024 | IUKBOA | Iuka Boat Trailers |   | Iuka | MS | METL | E. Hudson | OPEN | 2019-01-01 |   | Y |
| 1025 | CORMOT | Corinth Motor &amp; Gear |   | Corinth | MS | METL | House | OPEN | 2019-01-01 | 2026-03-08 | N |
| 1026 | HVACBO | Booneville Air Handling |   | Booneville | MS | METL | M. Coleman | OPEN | 2019-01-01 |   | Y |
| 1027 | LGTTUP | Lumenway Lighting |   | Tupelo | MS | METL | E. Hudson | OPEN | 2019-01-01 |   | Y |
| 1028 | GOLPOU | Golden Prairie Poultry |   | Forest | MS | FOOD | House | OPEN | 2019-01-01 | 2025-12-31 | N |
| 1029 | GPPFUR | Golden Prairie Further Processing | GOLPOU | Pontotoc | MS | FOOD | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1030 | VARSWP | Vardaman Sweet Potato Growers |   | Vardaman | MS | FOOD | M. Coleman | OPEN | 2019-01-01 |   | Y |
| 1031 | NMSDAI | North Trace Creamery |   | Tupelo | MS | FOOD | House | OPEN | 2019-01-01 | 2025-10-31 | N |
| 1032 | CATFSH | Delta Pond Catfish |   | Belzoni | MS | FOOD | House | OPEN | 2019-01-01 |   | Y |
| 1033 | SAUMSA | Sardis Smokehouse Meats |   | Sardis | MS | FOOD | House | OPEN | 2019-01-01 |   | Y |
| 1034 | FRZPIE | Aunt Verdie Frozen Pies |   | Olive Branch | MS | FOOD | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1035 | PKGCOR | Lee County Box &amp; Carton |   | Tupelo | MS | PAPR | House | OPEN | 2019-01-01 | 2024-03-31 | N |
| 1036 | RVBPKG | Riverbend Packaging Co |   | Memphis | TN | PAPR | House | OPEN | 2019-01-01 |   | Y |
| 1037 | RVBJAC | Riverbend Corrugated - Jackson | RVBPKG | Jackson | TN | PAPR | E. Hudson | OPEN | 2019-01-01 |   | Y |
| 1038 | TISTUW | Counce Paperboard |   | Counce | TN | PAPR | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1039 | WEBLUM | Webster Lumber &amp; Post |   | Eupora | MS | BLDG | House | OPEN | 2019-01-01 |   | Y |
| 1040 | CALTRU | Calhoun Truss &amp; Panel |   | Calhoun City | MS | BLDG | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1041 | GUMBRK | Gum Pond Brick |   | Columbus | MS | BLDG | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1042 | ITARVP | Itawamba Vinyl Profiles |   | Mantachie | MS | BLDG | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1043 | SEFDIS | Southfork Feed &amp; Seed Dist |   | Houston | MS | RETL | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1044 | HMSTOR | Hearth &amp; Main Stores |   | Nashville | TN | RETL | M. Coleman | OPEN | 2019-01-01 |   | Y |
| 1045 | HMSECO | Hearth &amp; Main E-Commerce | HMSTOR | Byhalia | MS | RETL | House | OPEN | 2019-01-01 | 2025-01-31 | N |
| 1046 | DLRVAL | Dollar Crossing Inc |   | Olive Branch | MS | RETL | K. Soto | OPEN | 2019-01-01 |   | Y |
| 1047 | FARRNC | Farm &amp; Ranch Outfitters |   | Corinth | MS | RETL | House | OPEN | 2019-01-01 |   | Y |
| 1048 | 3PLGLF | Gulfway Logistics LLC |   | Mobile | AL | 3PL | E. Hudson | OPEN | 2019-01-01 |   | Y |
| 1049 | 3PLPIE | Piedmont Load Partners |   | Charlotte | NC | 3PL | House | OPEN | 2019-01-01 |   | Y |
| 1050 | 3PLBLF | Bluff City Freight Brokers |   | Memphis | TN | 3PL | E. Hudson | HOLD | 2019-01-01 | 2026-05-31 | N |
| 1051 | PKGCOR | Riverbend Corrugated - Tupelo | RVBPKG | Tupelo | MS | PAPR | House | OPEN | 2024-04-01 |   | Y |
| 1052 | HMSECO | Hearth &amp; Main E-Commerce | HMSTOR | Byhalia | MS | RETL | M. Coleman | OPEN | 2025-02-01 |   | Y |
| 1053 | SKYREC | Skyway Recliner Co |   | Saltillo | MS | FURN | K. Soto | OPEN | 2025-09-15 |   | Y |
| 1054 | NMSDAI | North Trace Dairy Foods |   | Tupelo | MS | FOOD | House | OPEN | 2025-11-01 |   | Y |
| 1055 | GOLPOU | Golden Prairie Poultry |   | Forest | MS | FOOD | K. Soto | OPEN | 2026-01-01 |   | Y |
| 1056 | CORMOT | Corinth Motor &amp; Gear |   | Corinth | MS | METL | M. Coleman | OPEN | 2026-03-09 |   | Y |
| 1057 | TANFUR | Tanglefoot Upholstery Mfg | BRKHOM | New Albany | MS | FURN | E. Hudson | OPEN | 2026-05-01 |   | Y |
| 1058 | 3PLBLF | Bluff City Freight Brokers |   | Memphis | TN | 3PL | E. Hudson | OPEN | 2026-06-01 |   | Y |

## edw\_detention\_objects.sql

[Open the file](inputs/edw_detention_objects.sql) · SQL code, 7 KB

```
/* ---------------------------------------------------------------------------
   EDW  -  SQL Server 2019, database PRT_EDW
   Objects used by detention.  Scripted from prod 2026-08-10 (J. Diaz)
   All of these already exist.  csv extracts carry the same column names;
   an empty field in a csv is NULL.
--------------------------------------------------------------------------- */

CREATE TABLE dw.dim_customer (
    customer_key        int           NOT NULL PRIMARY KEY,  -- surrogate, type 2
    customer_id         varchar(10)   NOT NULL,              -- TMS customer code
    customer_name       varchar(60)   NOT NULL,
    parent_customer_id  varchar(10)   NULL,                  -- TMS code of the parent, one level only
    city                varchar(30)   NULL,
    state               char(2)       NULL,
    segment_cd          varchar(4)    NULL,
    sales_rep           varchar(30)   NULL,
    credit_status       varchar(10)   NULL,
    row_eff_date        date          NOT NULL,
    row_exp_date        date          NULL,                  -- last day in force, NULL = current
    current_flag        char(1)       NOT NULL
);

CREATE TABLE dw.fact_load (
    load_key              int           NOT NULL PRIMARY KEY,
    load_no               int           NOT NULL,            -- TMS order number, what billing uses
    bill_to_customer_key  int           NOT NULL REFERENCES dw.dim_customer (customer_key),
    ship_date             date          NOT NULL,
    load_status           varchar(4)    NOT NULL,            -- DLV delivered, INV invoiced, VOID
    move_type             varchar(5)    NOT NULL,            -- ASSET our trucks and owner-ops, BROK brokered out
    equip_type            varchar(2)    NOT NULL,            -- V van, F flat, SD step deck, R reefer
    tractor_no            int           NULL,
    billed_miles          int           NOT NULL,
    linehaul_rev          decimal(10,2) NOT NULL
);

CREATE TABLE dw.fact_stop (
    stop_key         int          NOT NULL PRIMARY KEY NONCLUSTERED,
    load_key         int          NOT NULL REFERENCES dw.fact_load (load_key),
    stop_seq         tinyint      NOT NULL,
    stop_type        char(2)      NOT NULL,   -- PU pickup, DL delivery
    facility_id      varchar(8)   NOT NULL,
    facility_name    varchar(60)  NOT NULL,
    city             varchar(30)  NOT NULL,
    state            char(2)      NOT NULL,
    stop_date        date         NOT NULL,   -- dispatch date of the stop
    handling_cd      varchar(5)   NOT NULL,   -- LIVE, DROP (drop/hook), PRELD (preloaded)
    appt_type        varchar(4)   NOT NULL,   -- APPT or FCFS
    appt_open_ts     datetime2(0) NULL,       -- NULL when FCFS
    appt_close_ts    datetime2(0) NULL,       -- same as open for a firm appointment
    arrive_macro_ts  datetime2(0) NULL,       -- driver macro.  All times are local to the stop,
    depart_macro_ts  datetime2(0) NULL,       --   to the minute
    arrive_geo_ts    datetime2(0) NULL,       -- ELD geofence
    depart_geo_ts    datetime2(0) NULL,
    det_notice_ts    datetime2(0) NULL,       -- when dispatch sent the detention notice
    layover_flag     char(1)      NOT NULL    -- Y = layover keyed on this stop
);
CREATE CLUSTERED INDEX cix_fact_stop_date ON dw.fact_stop (stop_date, stop_key);

-- Tariff 100 detention terms.  One row in force on any date.
CREATE TABLE ref.detention_standard (
    standard_id      int          NOT NULL PRIMARY KEY,
    eff_date         date         NOT NULL,
    exp_date         date         NULL,       -- last day in force, NULL = open
    free_min_pu      smallint     NOT NULL,
    free_min_dl      smallint     NOT NULL,
    rate_hr_dry      decimal(7,2) NOT NULL,
    rate_hr_reefer   decimal(7,2) NOT NULL,
    increment_min    smallint     NOT NULL,
    max_hours        decimal(4,2) NOT NULL,   -- most hours billed per stop
    late_grace_min   smallint     NOT NULL,
    notice_req       char(1)      NOT NULL,
    remarks          varchar(100) NULL
);

-- Contract terms by customer.  Never more than one row in force per customer.
CREATE TABLE ref.detention_customer_terms (
    terms_id         int          NOT NULL PRIMARY KEY,
    customer_id      varchar(10)  NOT NULL,
    contract_ref     varchar(20)  NOT NULL,
    eff_date         date         NOT NULL,
    exp_date         date         NULL,       -- last day in force, NULL = open
    free_min_pu      smallint     NULL,
    free_min_dl      smallint     NULL,
    rate_hr_dry      decimal(7,2) NULL,
    rate_hr_reefer   decimal(7,2) NULL,
    increment_min    smallint     NULL,
    max_hours        decimal(4,2) NULL,
    late_grace_min   smallint     NULL,
    notice_req       char(1)      NULL,
    remarks          varchar(100) NULL
);

-- Target.  Built 2026-08-06, empty.
CREATE TABLE dw.fact_detention_charge (
    detention_key    int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    stop_key         int           NOT NULL REFERENCES dw.fact_stop (stop_key),
    load_key         int           NOT NULL REFERENCES dw.fact_load (load_key),
    load_no          int           NOT NULL,
    stop_seq         tinyint       NOT NULL,
    stop_type        char(2)       NOT NULL,
    customer_key     int           NOT NULL REFERENCES dw.dim_customer (customer_key),
    stop_date        date          NOT NULL,
    terms_source     varchar(8)    NOT NULL,  -- BILLTO, PARENT, STANDARD
    terms_id         int           NULL,      -- contract row used, NULL when STANDARD
    clock_start_ts   datetime2(0)  NULL,
    clock_stop_ts    datetime2(0)  NULL,
    clock_min        int           NULL,      -- start to stop, before free time
    free_min         smallint      NOT NULL,
    billable_min     int           NULL,      -- after free time, increment and cap
    rate_hr          decimal(7,2)  NOT NULL,
    calc_amt         decimal(9,2)  NOT NULL,  -- what the clock comes to
    bill_amt         decimal(9,2)  NOT NULL,  -- calc_amt when BILL, otherwise 0
    status_cd        varchar(5)    NOT NULL,  -- BILL, HOLD, WAIVE
    reason_cd        varchar(10)   NOT NULL,  -- OK, BAD_TIMES, LAYOVER, LATE, NO_NOTICE
    invoice_no       varchar(12)   NULL,      -- written back by the billing export
    etl_run_id       int           NOT NULL,
    load_dts         datetime2(0)  NOT NULL DEFAULT SYSDATETIME(),
    CONSTRAINT uq_fact_detention_stop UNIQUE (stop_key),
    CONSTRAINT ck_fact_detention_status CHECK (status_cd IN ('BILL','HOLD','WAIVE'))
);

CREATE TABLE etl.run_log (
    etl_run_id     int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    proc_name      sysname        NOT NULL,
    from_date      date           NULL,
    to_date        date           NULL,
    start_dts      datetime2(0)   NOT NULL,
    end_dts        datetime2(0)   NULL,
    rows_deleted   int            NULL,
    rows_inserted  int            NULL,
    run_status     varchar(8)     NOT NULL,   -- RUNNING, OK, FAILED
    error_msg      nvarchar(2048) NULL
);
```

## fact\_load\_2026-07.csv

[Open the file](inputs/fact_load_2026-07.csv) · CSV table, 121 KB

| load\_key | load\_no | bill\_to\_customer\_key | ship\_date | load\_status | move\_type | equip\_type | tractor\_no | billed\_miles | linehaul\_rev |
|---|---|---|---|---|---|---|---|---|---|
| 881296 | 2614233 | 1004 | 2026-06-27 | VOID | ASSET | V |   | 526 | 0.00 |
| 881302 | 2614244 | 1055 | 2026-06-28 | INV | ASSET | R | 395 | 539 | 1119.60 |
| 881309 | 2614254 | 1002 | 2026-06-29 | INV | BROK | V |   | 578 | 1551.01 |
| 881310 | 2614255 | 1004 | 2026-06-29 | INV | ASSET | V | 339 | 420 | 953.80 |
| 881316 | 2614264 | 1007 | 2026-06-29 | INV | ASSET | V | 381 | 633 | 1848.26 |
| 881323 | 2614276 | 1054 | 2026-06-29 | INV | ASSET | R | 374 | 546 | 1214.16 |
| 881326 | 2614282 | 1057 | 2026-06-29 | INV | ASSET | V | 377 | 313 | 752.39 |
| 881329 | 2614286 | 1057 | 2026-06-29 | INV | BROK | V |   | 600 | 1440.14 |
| 881330 | 2614288 | 1007 | 2026-06-29 | INV | BROK | V |   | 659 | 1386.04 |
| 881332 | 2614291 | 1044 | 2026-06-29 | INV | ASSET | V | 361 | 625 | 1734.20 |
| 881333 | 2614293 | 1007 | 2026-06-29 | INV | ASSET | V | 398 | 314 | 808.23 |
| 881336 | 2614299 | 1033 | 2026-06-29 | INV | BROK | R |   | 222 | 534.86 |
| 881338 | 2614303 | 1052 | 2026-06-29 | INV | ASSET | V | 331 | 571 | 1631.47 |
| 881340 | 2614306 | 1004 | 2026-06-29 | INV | ASSET | V | 431 | 416 | 1173.55 |
| 881341 | 2614307 | 1032 | 2026-06-29 | INV | ASSET | R | 452 | 273 | 600.65 |
| 881345 | 2614312 | 1053 | 2026-06-29 | INV | ASSET | V | 331 | 563 | 1629.87 |
| 881347 | 2614316 | 1057 | 2026-06-29 | INV | ASSET | V | 386 | 360 | 889.65 |
| 881348 | 2614318 | 1054 | 2026-06-29 | INV | ASSET | R | 391 | 230 | 520.92 |
| 881354 | 2614326 | 1004 | 2026-06-29 | INV | ASSET | V | 449 | 647 | 1720.03 |
| 881357 | 2614331 | 1003 | 2026-06-29 | INV | ASSET | V | 333 | 262 | 624.10 |
| 881358 | 2614332 | 1052 | 2026-06-29 | INV | BROK | V |   | 502 | 1383.40 |
| 881359 | 2614333 | 1057 | 2026-06-29 | INV | ASSET | V | 303 | 714 | 1805.99 |
| 881362 | 2614337 | 1054 | 2026-06-29 | INV | ASSET | R | 349 | 368 | 858.56 |
| 881364 | 2614340 | 1047 | 2026-06-29 | INV | ASSET | V | 334 | 535 | 1565.29 |
| 881365 | 2614342 | 1049 | 2026-06-29 | INV | ASSET | V | 453 | 615 | 1308.18 |
| 881366 | 2614344 | 1037 | 2026-06-29 | VOID | ASSET | V |   | 499 | 0.00 |
| 881372 | 2614354 | 1007 | 2026-06-29 | INV | ASSET | V | 325 | 642 | 1432.11 |
| 881373 | 2614356 | 1002 | 2026-06-29 | INV | ASSET | V | 363 | 635 | 1562.75 |
| 881374 | 2614358 | 1004 | 2026-06-29 | INV | ASSET | V | 333 | 637 | 1666.42 |
| 881375 | 2614360 | 1008 | 2026-06-29 | INV | ASSET | V | 387 | 496 | 1357.66 |
| 881376 | 2614361 | 1053 | 2026-06-29 | INV | ASSET | V | 304 | 617 | 1358.48 |
| 881377 | 2614363 | 1007 | 2026-06-29 | INV | BROK | V |   | 655 | 1445.37 |
| 881380 | 2614367 | 1057 | 2026-06-29 | INV | ASSET | V | 410 | 632 | 1706.17 |
| 881382 | 2614371 | 1010 | 2026-06-30 | INV | ASSET | V | 351 | 333 | 765.69 |
| 881383 | 2614373 | 1037 | 2026-06-30 | INV | ASSET | V | 305 | 403 | 1008.39 |
| 881384 | 2614374 | 1053 | 2026-06-30 | INV | ASSET | V | 415 | 270 | 651.28 |
| 881385 | 2614375 | 1044 | 2026-06-30 | INV | ASSET | V | 362 | 303 | 808.22 |
| 881386 | 2614376 | 1022 | 2026-06-30 | INV | ASSET | F | 400 | 462 | 1043.95 |
| 881388 | 2614378 | 1004 | 2026-06-30 | INV | ASSET | V | 451 | 529 | 1175.86 |
| 881389 | 2614379 | 1021 | 2026-06-30 | INV | ASSET | V | 318 | 164 | 439.92 |
| 881390 | 2614381 | 1042 | 2026-06-30 | INV | ASSET | F | 432 | 437 | 905.05 |
| 881391 | 2614382 | 1003 | 2026-06-30 | INV | ASSET | V | 315 | 667 | 1648.48 |
| 881392 | 2614384 | 1012 | 2026-06-30 | INV | ASSET | V | 424 | 327 | 850.95 |
| 881393 | 2614386 | 1011 | 2026-06-30 | INV | ASSET | V | 374 | 670 | 1779.95 |
| 881394 | 2614387 | 1041 | 2026-06-30 | VOID | ASSET | F |   | 126 | 0.00 |
| 881395 | 2614388 | 1057 | 2026-06-30 | INV | ASSET | V | 302 | 582 | 1474.75 |
| 881397 | 2614390 | 1055 | 2026-06-30 | INV | ASSET | R | 399 | 533 | 1471.64 |
| 881399 | 2614392 | 1058 | 2026-06-30 | INV | ASSET | R | 341 | 602 | 1356.97 |
| 881400 | 2614393 | 1013 | 2026-06-30 | INV | ASSET | V | 406 | 421 | 881.06 |
| 881401 | 2614394 | 1004 | 2026-06-30 | INV | ASSET | V | 410 | 421 | 879.84 |
| 881402 | 2614395 | 1009 | 2026-06-30 | INV | ASSET | V | 305 | 93 | 325.00 |
| 881403 | 2614396 | 1013 | 2026-06-30 | INV | ASSET | V | 340 | 580 | 1218.62 |
| 881404 | 2614397 | 1012 | 2026-06-30 | INV | ASSET | V | 452 | 517 | 1477.07 |
| 881405 | 2614398 | 1052 | 2026-06-30 | INV | ASSET | V | 418 | 90 | 325.00 |
| 881406 | 2614399 | 1043 | 2026-06-30 | INV | ASSET | V | 406 | 275 | 574.51 |
| 881407 | 2614400 | 1057 | 2026-06-30 | INV | ASSET | V | 352 | 385 | 1038.89 |
| 881409 | 2614404 | 1009 | 2026-06-30 | INV | ASSET | V | 459 | 684 | 1436.31 |
| 881410 | 2614406 | 1011 | 2026-06-30 | INV | ASSET | V | 386 | 268 | 659.59 |
| 881411 | 2614407 | 1012 | 2026-06-30 | INV | BROK | V |   | 297 | 738.24 |

… (2,055 more rows in the original file)

## fact\_stop\_2026-07.csv

[Open the file](inputs/fact_stop_2026-07.csv) · CSV table, 716 KB

| stop\_key | load\_key | stop\_seq | stop\_type | facility\_id | facility\_name | city | state | stop\_date | handling\_cd | appt\_type | appt\_open\_ts | appt\_close\_ts | arrive\_macro\_ts | depart\_macro\_ts | arrive\_geo\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2304836 | 881296 | 4 | DL | F2555 | Midway Home Furnishings | Indianapolis | IN | 2026-07-01 | LIVE | FCFS |   |   |   |   |   |
| 2304859 | 881302 | 3 | DL | F2604 | Piney Woods Institutional Foods | Tyler | TX | 2026-07-01 | LIVE | APPT | 2026-07-01 06:00 | 2026-07-01 07:00 | 2026-07-01 06:30 | 2026-07-01 07:19 | 2026-07-01 06:28 |
| 2304887 | 881309 | 2 | DL | F2541 | Queen City Consolidators | Charlotte | NC | 2026-07-01 | DROP | FCFS |   |   |   |   |   |
| 2304892 | 881310 | 3 | DL | F2520 | Ozark Home Center | Springfield | MO | 2026-07-01 | LIVE | APPT | 2026-07-01 07:00 | 2026-07-01 07:00 | 2026-07-01 06:00 | 2026-07-01 08:01 | 2026-07-01 05:54 |
| 2304915 | 881316 | 2 | DL | F2499 | Sofa Depot Whse | Houston | TX | 2026-07-01 | LIVE | APPT | 2026-07-01 09:00 | 2026-07-01 09:00 | 2026-07-01 08:20 | 2026-07-01 13:28 | 2026-07-01 08:14 |
| 2304940 | 881323 | 2 | DL | F2604 | Piney Woods Institutional Foods | Tyler | TX | 2026-07-01 | LIVE | APPT | 2026-07-01 08:30 | 2026-07-01 10:30 | 2026-07-01 09:36 | 2026-07-01 10:52 | 2026-07-01 09:30 |
| 2304956 | 881326 | 3 | DL | F2527 | Peachtree Cross Dock | Forest Park | GA | 2026-07-01 | DROP | FCFS |   |   | 2026-07-01 04:59 | 2026-07-01 05:37 | 2026-07-01 04:58 |
| 2304968 | 881329 | 2 | DL | F2555 | Midway Home Furnishings | Indianapolis | IN | 2026-07-01 | DROP | FCFS |   |   |   |   |   |
| 2304974 | 881330 | 2 | DL | F2492 | Roomful Furniture RDC East | Greensboro | NC | 2026-07-01 | LIVE | APPT | 2026-07-01 20:30 | 2026-07-01 20:30 |   |   |   |
| 2304981 | 881332 | 2 | DL | F2541 | Queen City Consolidators | Charlotte | NC | 2026-07-01 | DROP | FCFS |   |   | 2026-07-01 20:05 | 2026-07-01 20:21 | 2026-07-01 20:03 |
| 2304987 | 881333 | 3 | DL | F2527 | Peachtree Cross Dock | Forest Park | GA | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 07:35 | 2026-07-01 08:30 | 2026-07-01 07:32 |
| 2305003 | 881336 | 3 | DL | F2590 | Southmark Foodservice | Nashville | TN | 2026-07-01 | LIVE | FCFS |   |   |   |   |   |
| 2305009 | 881338 | 2 | DL | F2548 | Sunbelt Import Dock | Savannah | GA | 2026-07-01 | LIVE | APPT | 2026-07-01 06:00 | 2026-07-01 08:00 | 2026-07-01 07:39 | 2026-07-01 08:25 | 2026-07-01 07:37 |
| 2305018 | 881340 | 3 | DL | F2534 | Volunteer Furniture Whse | Knoxville | TN | 2026-07-01 | LIVE | APPT | 2026-07-01 08:00 | 2026-07-01 09:00 | 2026-07-01 08:52 | 2026-07-01 11:11 | 2026-07-01 08:45 |
| 2305026 | 881341 | 3 | DL | F2597 | Southmark Foodservice | Little Rock | AR | 2026-07-01 | LIVE | APPT | 2026-07-01 08:00 | 2026-07-01 08:00 | 2026-07-01 07:54 | 2026-07-01 09:41 | 2026-07-01 07:53 |
| 2305047 | 881345 | 2 | DL | F2485 | Roomful Furniture RDC | Dallas | TX | 2026-07-01 | LIVE | APPT | 2026-07-01 08:00 | 2026-07-01 09:00 | 2026-07-01 07:32 | 2026-07-01 10:47 | 2026-07-01 07:26 |
| 2305058 | 881347 | 3 | DL | F2506 | Bayou Home Gallery | Baton Rouge | LA | 2026-07-01 | DROP | FCFS |   |   |   | 2026-07-01 14:03 | 2026-07-01 13:00 |
| 2305065 | 881348 | 3 | DL | F2590 | Southmark Foodservice | Nashville | TN | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 11:23 | 2026-07-01 13:10 | 2026-07-01 11:22 |
| 2305093 | 881354 | 2 | DL | F2492 | Roomful Furniture RDC East | Greensboro | NC | 2026-07-01 | LIVE | APPT | 2026-07-01 14:00 | 2026-07-01 15:00 | 2026-07-01 14:44 | 2026-07-01 18:27 | 2026-07-01 14:37 |
| 2305110 | 881357 | 3 | DL | F2450 | Hearth &amp; Main DC 02 | Lebanon | TN | 2026-07-01 | DROP | FCFS |   |   | 2026-07-01 10:48 | 2026-07-01 11:45 | 2026-07-01 10:43 |
| 2305113 | 881358 | 2 | DL | F2548 | Sunbelt Import Dock | Savannah | GA | 2026-07-01 | LIVE | APPT | 2026-07-01 08:30 | 2026-07-01 08:30 |   |   |   |
| 2305129 | 881362 | 3 | DL | F2590 | Southmark Foodservice | Nashville | TN | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 20:06 | 2026-07-01 20:50 | 2026-07-01 20:04 |
| 2305140 | 881364 | 2 | DL | F2548 | Sunbelt Import Dock | Savannah | GA | 2026-07-01 | LIVE | APPT | 2026-07-01 08:00 | 2026-07-01 10:00 | 2026-07-01 07:59 | 2026-07-01 09:01 | 2026-07-01 07:57 |
| 2305145 | 881365 | 2 | DL | F2541 | Queen City Consolidators | Charlotte | NC | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 04:41 | 2026-07-01 05:35 | 2026-07-01 04:37 |
| 2305151 | 881366 | 2 | DL | F2604 | Piney Woods Institutional Foods | Tyler | TX | 2026-07-01 | LIVE | APPT | 2026-07-01 05:00 | 2026-07-01 07:00 |   |   |   |
| 2305173 | 881372 | 2 | DL | F2492 | Roomful Furniture RDC East | Greensboro | NC | 2026-07-01 | LIVE | APPT | 2026-07-01 13:00 | 2026-07-01 13:00 | 2026-07-01 12:03 | 2026-07-01 13:42 | 2026-07-01 11:58 |
| 2305177 | 881373 | 2 | DL | F2555 | Midway Home Furnishings | Indianapolis | IN | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 14:52 | 2026-07-01 18:04 | 2026-07-01 14:49 |
| 2305183 | 881374 | 2 | DL | F2499 | Sofa Depot Whse | Houston | TX | 2026-07-01 | LIVE | APPT | 2026-07-01 20:00 | 2026-07-01 20:00 | 2026-07-01 19:53 | 2026-07-01 20:58 | 2026-07-01 19:47 |
| 2305188 | 881375 | 2 | DL | F2555 | Midway Home Furnishings | Indianapolis | IN | 2026-07-01 | DROP | FCFS |   |   | 2026-07-01 07:36 | 2026-07-01 09:02 | 2026-07-01 07:34 |
| 2305192 | 881376 | 2 | DL | F2485 | Roomful Furniture RDC | Dallas | TX | 2026-07-01 | DROP | FCFS |   |   | 2026-07-01 07:18 | 2026-07-01 07:44 | 2026-07-01 07:11 |
| 2305197 | 881377 | 2 | DL | F2499 | Sofa Depot Whse | Houston | TX | 2026-07-01 | LIVE | APPT | 2026-07-01 20:30 | 2026-07-01 21:30 |   |   |   |
| 2305211 | 881380 | 2 | DL | F2499 | Sofa Depot Whse | Houston | TX | 2026-07-01 | DROP | APPT | 2026-07-01 08:00 | 2026-07-01 08:00 | 2026-07-01 07:10 | 2026-07-01 08:52 | 2026-07-01 07:07 |
| 2305218 | 881382 | 2 | DL | F2527 | Peachtree Cross Dock | Forest Park | GA | 2026-07-01 | DROP | FCFS |   |   | 2026-07-01 14:58 | 2026-07-01 15:30 | 2026-07-01 14:53 |
| 2305220 | 881383 | 2 | DL | F2639 | Red River Equipment | Shreveport | LA | 2026-07-01 | LIVE | APPT | 2026-07-01 09:00 | 2026-07-01 09:00 | 2026-07-01 08:47 | 2026-07-01 11:47 | 2026-07-01 08:43 |
| 2305226 | 881384 | 2 | DL | F2457 | Hearth &amp; Main DC 05 | Byhalia | MS | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 07:22 | 2026-07-01 10:23 | 2026-07-01 07:18 |
| 2305232 | 881385 | 2 | DL | F2527 | Peachtree Cross Dock | Forest Park | GA | 2026-07-01 | DROP | FCFS |   |   |   | 2026-07-01 14:26 | 2026-07-01 13:53 |
| 2305234 | 881386 | 2 | DL | F2639 | Red River Equipment | Shreveport | LA | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 19:42 |   | 2026-07-01 19:41 |
| 2305247 | 881389 | 2 | DL | F2674 | Trace Contract Packaging | Huntsville | AL | 2026-07-01 | DROP | APPT | 2026-07-01 14:00 | 2026-07-01 16:00 | 2026-07-01 14:31 | 2026-07-01 14:53 | 2026-07-01 14:30 |
| 2305251 | 881390 | 2 | DL | F2639 | Red River Equipment | Shreveport | LA | 2026-07-01 | LIVE | APPT | 2026-07-01 07:30 | 2026-07-01 07:30 | 2026-07-01 07:25 | 2026-07-01 08:33 | 2026-07-01 07:22 |
| 2305258 | 881392 | 2 | DL | F2478 | Comfort Barn Warehouse | Atlanta | GA | 2026-07-01 | LIVE | APPT | 2026-07-01 11:00 | 2026-07-01 11:00 | 2026-07-01 10:10 | 2026-07-01 12:19 | 2026-07-01 10:04 |
| 2305263 | 881393 | 2 | DL | F2534 | Volunteer Furniture Whse | Knoxville | TN | 2026-07-01 | DROP | APPT | 2026-07-01 07:00 | 2026-07-01 09:00 | 2026-07-01 08:10 | 2026-07-01 09:09 | 2026-07-01 08:05 |
| 2305269 | 881394 | 2 | DL | F2667 | Delta Builders Mart | Greenwood | MS | 2026-07-01 | LIVE | FCFS |   |   |   |   |   |
| 2305282 | 881397 | 2 | DL | F2569 | Bluff City Cold Storage | Memphis | TN | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 08:25 | 2026-07-01 08:41 | 2026-07-01 08:20 |
| 2305297 | 881400 | 2 | DL | F2695 | Plainsman Furniture Mfg | Fort Smith | AR | 2026-07-01 | LIVE | APPT | 2026-07-01 20:00 | 2026-07-01 20:00 | 2026-07-01 20:00 | 2026-07-01 21:10 |   |
| 2305302 | 881401 | 2 | DL | F2520 | Ozark Home Center | Springfield | MO | 2026-07-01 | LIVE | APPT | 2026-07-01 05:00 | 2026-07-01 05:00 | 2026-07-01 04:22 | 2026-07-01 09:15 | 2026-07-01 04:17 |
| 2305306 | 881402 | 2 | DL | F2457 | Hearth &amp; Main DC 05 | Byhalia | MS | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 20:37 | 2026-07-02 00:02 | 2026-07-01 20:34 |
| 2305319 | 881405 | 2 | DL | F2457 | Hearth &amp; Main DC 05 | Byhalia | MS | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 11:45 | 2026-07-01 13:29 | 2026-07-01 11:40 |
| 2305322 | 881406 | 2 | DL | F2471 | Dollar Crossing DC South | Montgomery | AL | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 08:56 | 2026-07-01 10:02 |   |
| 2305326 | 881407 | 2 | DL | F2506 | Bayou Home Gallery | Baton Rouge | LA | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 08:09 | 2026-07-01 10:36 | 2026-07-01 08:02 |
| 2305339 | 881410 | 2 | DL | F2513 | Gulf Breeze Interiors | Mobile | AL | 2026-07-01 | LIVE | APPT | 2026-07-01 07:00 | 2026-07-01 07:00 | 2026-07-01 06:48 | 2026-07-01 08:47 | 2026-07-01 06:41 |
| 2305345 | 881411 | 2 | DL | F2478 | Comfort Barn Warehouse | Atlanta | GA | 2026-07-01 | LIVE | FCFS |   |   |   |   |   |
| 2305349 | 881412 | 2 | DL | F2653 | Foothills Building Supply | Greenville | SC | 2026-07-01 | DROP | APPT | 2026-07-01 08:30 | 2026-07-01 12:30 | 2026-07-01 08:34 | 2026-07-01 08:56 | 2026-07-01 08:27 |
| 2305353 | 881413 | 2 | DL | F2667 | Delta Builders Mart | Greenwood | MS | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 06:32 | 2026-07-01 08:30 | 2026-07-01 06:28 |
| 2305360 | 881415 | 2 | DL | F2471 | Dollar Crossing DC South | Montgomery | AL | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 05:56 | 2026-07-01 08:54 |   |
| 2305365 | 881416 | 2 | DL | F2450 | Hearth &amp; Main DC 02 | Lebanon | TN | 2026-07-01 | DROP | FCFS |   |   | 2026-07-01 19:51 | 2026-07-01 21:28 | 2026-07-01 19:48 |
| 2305371 | 881417 | 2 | DL | F2674 | Trace Contract Packaging | Huntsville | AL | 2026-07-01 | DROP | APPT | 2026-07-01 07:30 | 2026-07-01 07:30 | 2026-07-01 06:52 | 2026-07-01 07:47 | 2026-07-01 06:49 |
| 2305377 | 881419 | 2 | DL | F2583 | Family Pantry Grocers Perishable | Birmingham | AL | 2026-07-01 | LIVE | APPT | 2026-07-01 14:00 | 2026-07-01 16:00 | 2026-07-01 14:40 | 2026-07-01 16:36 | 2026-07-01 14:37 |
| 2305383 | 881420 | 2 | DL | F2457 | Hearth &amp; Main DC 05 | Byhalia | MS | 2026-07-01 | LIVE | FCFS |   |   | 2026-07-01 21:21 | 2026-07-01 22:03 | 2026-07-01 21:14 |
| 2305388 | 881421 | 2 | DL | F2478 | Comfort Barn Warehouse | Atlanta | GA | 2026-07-01 | LIVE | APPT | 2026-07-01 10:00 | 2026-07-01 10:00 | 2026-07-01 10:06 | 2026-07-01 10:44 | 2026-07-01 10:03 |

… (4,297 more rows and more columns in the original file)

## ref\_detention\_customer\_terms.csv

[Open the file](inputs/ref_detention_customer_terms.csv) · CSV table, 2 KB

| terms\_id | customer\_id | contract\_ref | eff\_date | exp\_date | free\_min\_pu | free\_min\_dl | rate\_hr\_dry | rate\_hr\_reefer | increment\_min | max\_hours | late\_grace\_min | notice\_req | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | CATFSH | DPC-2022 | 2022-01-01 | 2025-12-31 | 120 | 120 | 50.00 | 60.00 | 60 |   |   |   | Expired |
| 102 | MAGLEA | MGL-2023 | 2023-06-01 | 2026-06-30 | 120 | 120 | 45.00 |   | 60 |   |   |   | Expired, did not renew |
| 103 | RVBPKG | RVB-2024 | 2024-04-01 |   | 120 | 120 | 60.00 |   | 30 | 6.00 |   |   |   |
| 104 | TANFUR | BHB-TAN-2024 | 2024-05-01 | 2026-04-30 | 180 | 180 | 50.00 |   | 60 |   |   |   | Pre-acquisition contract. Rolled under Brookhollow master 5/1/26 |
| 105 | 3PLPIE | PLP-CBA-2024 | 2024-08-01 |   | 120 | 120 | 50.00 | 50.00 |   |   |   | Y | Broker-carrier agmt |
| 106 | DIXSPR | MSW-2024 | 2024-09-01 |   |   |   | 60.00 |   | 30 |   |   |   |   |
| 107 | SKYREC | SKY-2024-11 | 2024-11-01 | 2026-07-14 | 180 | 120 | 50.00 |   | 30 |   |   |   | Replaced by 2026 renewal |
| 108 | CHIBED | CHB-2025 | 2025-01-01 |   |   | 180 |   |   |   |   |   |   |   |
| 109 | 3PLGLF | GWL-CBA-2025 | 2025-01-15 |   | 120 | 120 | 50.00 | 60.00 | 60 | 5.00 |   | Y | Broker-carrier agmt |
| 110 | AMOTUB | ATP-2025 | 2025-02-15 |   | 120 | 120 | 60.00 |   |   |   |   |   |   |
| 111 | BRKHOM | BHB-MTA-2025 | 2025-03-01 |   | 120 | 180 | 60.00 |   |   | 6.00 |   | Y | Master agreement, all Brookhollow plants |
| 112 | DLRVAL | DCI-RG-2025 | 2025-05-01 | 2026-07-31 | 120 | 180 | 50.00 | 50.00 | 60 | 5.00 |   | Y | Routing guide 2025 |
| 113 | TISTUW | CPB-2025 | 2025-06-01 |   | 120 | 120 |   |   |   |   | 60 |   |   |
| 114 | FLXCOR | FLX-NTL-2025 | 2025-07-01 |   | 60 | 120 | 70.00 |   |   | 4.00 |   |   | Bulk foam. 1 hr free at load |
| 115 | HVACBO | BAH-2025 | 2025-08-01 |   |   | 180 |   |   |   | 5.00 |   |   |   |
| 116 | VARSWP | VSP-2025 | 2025-09-01 | 2026-08-31 | 240 | 120 |   | 75.00 | 30 |   |   |   | Crop year contract |
| 117 | KESMTL | KMG-2025-R2 | 2025-10-01 |   | 120 | 120 | 75.00 |   |   | 5.00 | 15 |   | Flatbed/coil |
| 118 | DAVSLE | DVL-2026 | 2026-01-01 |   | 120 | 120 | 55.00 |   |   |   |   |   |   |
| 119 | GOLPOU | GPP-2026 | 2026-01-01 |   | 180 | 120 |   | 75.00 |   |   |   | Y | Live haul plants run behind, 3 hr at load |
| 120 | BRKMOT | BHB-MOT-2026 | 2026-02-01 |   | 90 | 180 | 60.00 |   |   | 6.00 |   | Y | Ecru only: 90 min at the dock per plant mgr |
| 121 | HMSTOR | HMS-RG-2026 | 2026-02-01 |   | 120 | 120 | 65.00 | 80.00 | 60 | 4.00 | 0 | Y | Retailer routing guide sec 9 |
| 122 | NMSDAI | NTD-2026 | 2026-03-01 |   |   |   |   | 85.00 |   |   |   |   | Added reefer rate only |
| 123 | STLTOM | KMG-TTS-2026 | 2026-04-01 |   | 90 | 120 | 75.00 |   |   | 5.00 | 15 | Y | Columbus mill, amendment 2 |
| 124 | GUMBRK | GPB-2026 | 2026-05-01 |   | 90 | 90 |   |   |   |   |   |   |   |
| 125 | SKYREC | SKY-2026-07 | 2026-07-15 |   | 120 | 120 | 65.00 |   | 30 |   |   |   | Renewal eff 7/15 |
| 126 | DLRVAL | DCI-RG-2026 | 2026-08-01 |   | 120 | 180 | 60.00 | 60.00 | 60 | 5.00 |   | Y | Routing guide 2026 |

## ref\_detention\_standard.csv

[Open the file](inputs/ref_detention_standard.csv) · CSV table, 1 KB

| standard\_id | eff\_date | exp\_date | free\_min\_pu | free\_min\_dl | rate\_hr\_dry | rate\_hr\_reefer | increment\_min | max\_hours | late\_grace\_min | notice\_req | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2019-01-01 | 2022-12-31 | 120 | 120 | 40.00 | 40.00 | 60 | 8.00 | 0 | N | Tariff 100-F |
| 2 | 2023-01-01 | 2026-06-30 | 120 | 120 | 50.00 | 50.00 | 60 | 8.00 | 0 | N | Tariff 100-G |
| 3 | 2026-07-01 |   | 120 | 120 | 65.00 | 80.00 | 15 | 8.00 | 30 | N | Tariff 100-H |

## usp\_load\_fact\_fuel\_surcharge.sql

[Open the file](inputs/usp_load_fact_fuel_surcharge.sql) · SQL code, 4 KB

```
USE PRT_EDW;
GO
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO
/* ===========================================================================
   Proc:     etl.usp_load_fact_fuel_surcharge
   Purpose:  Rates fuel surcharge per load into dw.fact_fuel_surcharge
             (Tariff 100, item 200).  Contract FSC table if the bill-to has
             one in force on ship date, otherwise the standard table.
   Window:   ship_date, @from_date through @to_date inclusive.
             Both NULL = prior calendar month.
   Rerun:    Safe.  Replaces the window, leaves invoiced lines alone.
   Called:   SQL Agent, EDW_Monthly_Accessorials, step 2

   2023-01-09  J. Diaz    New
   2024-03-18  J. Diaz    Contract tables
   2025-10-02  C. Reyes   Invoiced lines are no longer deleted on a rerun
=========================================================================== */
CREATE OR ALTER PROCEDURE etl.usp_load_fact_fuel_surcharge
    @from_date  date = NULL,
    @to_date    date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @run_id int,
            @deleted int = 0,
            @inserted int = 0;

    IF @from_date IS NULL AND @to_date IS NULL
    BEGIN
        SET @to_date   = EOMONTH(GETDATE(), -1);
        SET @from_date = DATEADD(DAY, 1, EOMONTH(@to_date, -1));
    END;

    IF @from_date IS NULL OR @to_date IS NULL OR @from_date > @to_date
        THROW 50001, 'usp_load_fact_fuel_surcharge: bad date window.', 1;

    INSERT INTO etl.run_log (proc_name, from_date, to_date, start_dts, run_status)
    VALUES (N'etl.usp_load_fact_fuel_surcharge', @from_date, @to_date, SYSDATETIME(), 'RUNNING');
    SET @run_id = SCOPE_IDENTITY();

    BEGIN TRY
        /* 1. loads in the window and which FSC table each one rates on */
        SELECT  l.load_key,
                l.load_no,
                l.bill_to_customer_key,
                l.ship_date,
                l.billed_miles,
                COALESCE(t.fsc_table_cd, 'STD') AS fsc_table_cd
        INTO    #load
        FROM    dw.fact_load l
        JOIN    dw.dim_customer c
                ON c.customer_key = l.bill_to_customer_key
        LEFT JOIN ref.fsc_customer_terms t
                ON  t.customer_id = c.customer_id
                AND l.ship_date >= t.eff_date
                AND (l.ship_date <= t.exp_date OR t.exp_date IS NULL)
        WHERE   l.ship_date BETWEEN @from_date AND @to_date
        AND     l.load_status <> 'VOID'
        AND     l.move_type = 'ASSET';

        /* 2. rate per mile for the DOE week the load shipped in */
        SELECT  l.load_key,
                l.load_no,
                l.bill_to_customer_key,
                l.ship_date,
                l.billed_miles,
                l.fsc_table_cd,
                r.fsc_per_mile,
                CAST(ROUND(l.billed_miles * r.fsc_per_mile, 2) AS decimal(9,2)) AS fsc_amt
        INTO    #rated
        FROM    #load l
        JOIN    ref.fsc_rate r
                ON  r.fsc_table_cd = l.fsc_table_cd
                AND l.ship_date BETWEEN r.week_start_date AND r.week_end_date;

        /* 3. swap the window */
        BEGIN TRANSACTION;

            DELETE  f
            FROM    dw.fact_fuel_surcharge f
            WHERE   f.ship_date BETWEEN @from_date AND @to_date
            AND     f.invoice_no IS NULL;
            SET @deleted = @@ROWCOUNT;

            INSERT INTO dw.fact_fuel_surcharge
                   (load_key, load_no, customer_key, ship_date, billed_miles,
                    fsc_table_cd, fsc_per_mile, fsc_amt, etl_run_id)
            SELECT  r.load_key, r.load_no, r.bill_to_customer_key, r.ship_date, r.billed_miles,
                    r.fsc_table_cd, r.fsc_per_mile, r.fsc_amt, @run_id
            FROM    #rated r
            WHERE   NOT EXISTS (SELECT 1
                                FROM   dw.fact_fuel_surcharge f
                                WHERE  f.load_key = r.load_key);
            SET @inserted = @@ROWCOUNT;

        COMMIT TRANSACTION;

        UPDATE  etl.run_log
        SET     end_dts = SYSDATETIME(),
                rows_deleted = @deleted,
                rows_inserted = @inserted,
                run_status = 'OK'
        WHERE   etl_run_id = @run_id;
    END TRY
    BEGIN CATCH
        IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;

        UPDATE  etl.run_log
        SET     end_dts = SYSDATETIME(),
                run_status = 'FAILED',
                error_msg = ERROR_MESSAGE()
        WHERE   etl_run_id = @run_id;

        THROW;
    END CATCH;
END;
GO
GRANT EXECUTE ON etl.usp_load_fact_fuel_surcharge TO etl_agent;
GO
```
