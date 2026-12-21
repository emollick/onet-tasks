# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-147.docx

[Open the file](inputs/CR-147.docx) · Word document, 38 KB

#### CR-147 Ticket shares, dated discount schedules, ticket audit

| **Release**      | YardTicket 4.7.0 (from 4.6.0)                                        |
|------------------|----------------------------------------------------------------------|
| **Asked for by** | Rachel Kelly, office manager, Pumpkin Creek Grain & Bean, Broadwater |
| **Written by**   | Lars Petrov, 2025-11-14; revised 2025-12-09                          |
| **Approved**     | Debra Dean, 2025-12-10                                               |
| **First site**   | Pumpkin Creek. The other ten YardTicket sites follow.                |

##### Why

A ticket holds three owners at most. Pumpkin Creek now takes in grain from an estate with five heirs, and Rachel has been writing two tickets for one load. Discounts are a second problem: there is one schedule, so when it changes, every old ticket reprints with the new discount. Pumpkin Creek changes its corn and millet schedules on Monday, February 2, 2026. Third, the warehouse examiner asked in October who had changed a moisture after a ticket closed, and nobody could say.

##### What 4.7.0 has to do

| **No.** | **Requirement**                                                                                                                                                                                                                                                                                                                                                                                                |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | Shares move to their own table, ticket_split, one row per owner. Up to six shares on a ticket. Percent holds three decimals, is more than 0 and not more than 100. A line number is used once on a ticket. The customer has to exist. (The application checks that the shares add up before it saves; the database does not.)                                                                                  |
| 2       | Every existing ticket, void and open ones included, keeps its owners and percents. The six share columns then come off ticket. No other ticket data changes.                                                                                                                                                                                                                                                   |
| 3       | v_settlement keeps its name and columns, and returns the same lines with the same figures for every existing ticket as it did in 4.6.0. Each share is rounded to the pound. Line 1 takes what is left, so the shares always add to the ticket net.                                                                                                                                                             |
| 4       | Discount schedules carry an effective date. A schedule is in force from its effective date, that day included, until a later one for the same commodity and factor starts. The date that counts is the date out. Rows already in the table get 1900-01-01. A factor with no new rows stays on its old schedule.                                                                                                |
| 5       | Once a ticket is closed (it has a date out), any change to gross, tare, moisture, test weight, FM or void writes one row per changed field to ticket_audit, with the old value, the new value and the time. That includes a grade filled in after closing, which is normal for beans because the sample goes out, and a grade blanked out. Open tickets are not audited. Saving with no change writes nothing. |
| 6       | One month of v_settlement comes back in under one second on the Pumpkin Creek data.                                                                                                                                                                                                                                                                                                                            |
| 7       | Running the upgrade on a database that already has 4.7.0 stops and changes nothing.                                                                                                                                                                                                                                                                                                                            |
| 8       | The rollback puts a 4.7.0 database back to 4.6.0, with v_settlement the same as before the upgrade. Later-dated schedules and the audit rows are dropped. If any ticket has more than three shares, it stops and changes nothing.                                                                                                                                                                              |
| 9       | Everything not listed here works as it did in 4.6.0. The index on cust_id_1 goes away with its column; idx_split_cust takes its place.                                                                                                                                                                                                                                                                         |

##### Not in this release

Auditing changes to the shares themselves. Recording which user made a change. Screens for entering schedules: until 4.8, we load them for the customer from a CSV file. Pumpkin Creek's February schedule is in pcg_schedule_2026-02-02.csv and is not part of the upgrade script.

##### Install

Jacob Black installs at Pumpkin Creek after the scale closes on Thursday, January 15, 2026. He copies the database file first. The February schedule gets loaded the same evening.

## data\_dictionary\_4.6.0.xlsx

[Open the file](inputs/data_dictionary_4.6.0.xlsx) · Excel workbook, 9 KB

**Sheet: Tables**

| Table | What it holds | Notes |
|---|---|---|
| schema\_version | One row per YardTicket version installed at the site | Newest row = version now running |
| customer | Growers, landlords, buyers | Never deleted. active = 0 hides them from the pick list. Old tickets still point at them. |
| commodity | Commodities and the weight of one unit | Corn, wheat, peas, oats settle in bushels. Millet, beans, sunflowers settle in cwt. |
| truck | Trucks by tag | stored\_tare used only when a truck weighs once. Many trucks have none. |
| disc\_sched | Discount schedule: cents off per unit for moisture, test weight, FM | A grade falls in a row when from\_val &lt;= grade &lt; to\_val. One row per factor applies; the factors add together. Blank grade = no discount. |
| ticket | One row per scale ticket | Scale reads in 20 lb steps. A void ticket keeps its number and its row. State warehouse examiners want the number run unbroken. |

**Sheet: Columns**

| Table | Column | Type | Meaning | Notes |
|---|---|---|---|---|
| schema\_version | version | TEXT | Version number |   |
| schema\_version | installed\_on | TEXT | Date installed |   |
| schema\_version | installed\_by | TEXT | Who installed it |   |
| customer | cust\_id | INTEGER | Key |   |
| customer | acct\_no | TEXT | Account number on statements |   |
| customer | name | TEXT | Name on statements |   |
| customer | town | TEXT | Mailing town |   |
| customer | kind | TEXT | GROWER, LANDLORD or BUYER |   |
| customer | active | INTEGER | 1 = active |   |
| commodity | commodity\_id | INTEGER | Key |   |
| commodity | code | TEXT | Short code |   |
| commodity | descr | TEXT | Description |   |
| commodity | unit | TEXT | BU or CWT |   |
| commodity | lb\_per\_unit | REAL | Pounds in one bu or cwt |   |
| truck | truck\_id | INTEGER | Key |   |
| truck | tag | TEXT | Plate, county prefix first |   |
| truck | descr | TEXT | Description |   |
| truck | stored\_tare | INTEGER | Tare on file, lb | Blank if never stored |
| truck | tare\_date | TEXT | Date that tare was taken |   |
| disc\_sched | sched\_id | INTEGER | Key |   |
| disc\_sched | commodity\_id | INTEGER | Commodity |   |
| disc\_sched | factor | TEXT | MOIST, TW or FM |   |
| disc\_sched | from\_val | REAL | Low end of the range | Included |
| disc\_sched | to\_val | REAL | High end of the range | Not included |
| disc\_sched | cents | REAL | Cents off per bu or cwt |   |
| ticket | ticket\_id | INTEGER | Key |   |
| ticket | ticket\_no | INTEGER | Printed ticket number | Unique, runs in order |
| ticket | direction | TEXT | I = inbound, O = outbound |   |
| ticket | date\_in | TEXT | Date of first weighing | YYYY-MM-DD, no time |
| ticket | time\_in | TEXT | Time of first weighing | HH:MM |
| ticket | date\_out | TEXT | Date of second weighing | YYYY-MM-DD, no time. Blank = truck still in the yard, ticket open. |
| ticket | time\_out | TEXT | Time of second weighing | HH:MM |
| ticket | truck\_id | INTEGER | Truck |   |
| ticket | commodity\_id | INTEGER | Commodity |   |
| ticket | cust\_id\_1 | INTEGER | First owner (inbound) or buyer (outbound) |   |
| ticket | pct\_1 | REAL | First owner's percent | Since 3.2 the screen always writes it, 100 for a single owner. Before 3.2 it was left blank when there was one owner: blank = 100. Never back-filled. |
| ticket | cust\_id\_2 | INTEGER | Second owner | Blank when none |
| ticket | pct\_2 | REAL | Second owner's percent | Blank when none |
| ticket | cust\_id\_3 | INTEGER | Third owner | Blank when none |
| ticket | pct\_3 | REAL | Third owner's percent | Blank when none. Some three-way splits from 2019 and 2020 were keyed 33.33 three times and add to 99.99. They settle fine because line 1 takes what is left. |
| ticket | gross\_lb | INTEGER | Loaded weight, lb | Blank on an open outbound ticket |
| ticket | tare\_lb | INTEGER | Empty weight, lb | Blank on an open inbound ticket |
| ticket | moist | REAL | Moisture, % | Blank if not graded |
| ticket | test\_wt | REAL | Test weight, lb/bu | Corn, wheat, oats only |
| ticket | fm | REAL | Foreign material, % | Beans: often blank at closing, filled in when the sample comes back |
| ticket | weighmaster | TEXT | Initials |   |
| ticket | field | TEXT | Field, quarter-section-township-range | Free text |
| ticket | void | INTEGER | 1 = void |   |
| ticket | remarks | TEXT | Free text |   |

**Sheet: Views, triggers, indexes**

| Name | Kind | What it does | Used by |
|---|---|---|---|
| v\_settlement | View | One line per owner per closed, non-void inbound ticket: net lb, units, discount | Settlement sheets, grower statements |
| v\_open\_tickets | View | Trucks weighed once and still in the yard | Yard screen |
| v\_daily\_log | View | Loads and net lb by date out, direction and commodity. Void tickets left out. | Daily position, warehouse exam |
| trg\_ticket\_nodelete | Trigger | Refuses any delete on ticket. Tickets are voided, not deleted. | Protects the number run |
| uq\_ticket\_no | Index, unique | No ticket number twice | Ticket entry |
| idx\_ticket\_date\_out | Index | Date range lookups | Settlement, daily log |
| idx\_ticket\_cust1 | Index | First owner lookups | Customer history screen |

## dev\_notes\_4.7.0-rc1.txt

[Open the file](inputs/dev_notes_4.7.0-rc1.txt) · text, 1 KB

```
YardTicket 4.7.0-rc1  -  notes for test
Lars Petrov, 2026-01-12
=======================================

Files
  upgrade_4.7.0.sql       4.6.0 -> 4.7.0
  rollback_4.7.0.sql      4.7.0 -> 4.6.0
  CR-147.docx is the version approved 12/10, nothing has changed since.

Running them
  sqlite3 -bail copy.db < upgrade_4.7.0.sql
  Each script is one transaction. With -bail an error leaves the file as it was.
  If you run them from Python instead, use executescript() and close the
  connection on an error, same result.
  YardTicket ships SQLite 3.45 and opens the file with foreign_keys = ON.
  Anything 3.35 or newer is fine for testing.

What I ran
  Upgrade on DEMO23.db (our demo set, tickets from 2023 on). No errors.
  Ticket count and v_settlement totals the same before and after.
  Entered a five-way split. Shares added to the net.
  Changed a moisture and a gross weight on a closed ticket. Both audited.
  Rollback on DEMO23 right after the upgrade. v_settlement the same.

What I have not run
  Anything on a customer's data.
  A second discount schedule with a later date.
  Second run of the upgrade.
  Rollback after somebody has been using 4.7.0.

Schedule CSV
  Rachel sent it 1/8. commodity is commodity.code. It has corn moisture,
  corn test weight and millet moisture only. Corn FM, millet FM and all the
  other commodities stay on the old schedule.

Application side (screens, printing) is tested separately at the bench with
Nicholas. This is only the database.
```

## pcg\_schedule\_2026-02-02.csv

[Open the file](inputs/pcg_schedule_2026-02-02.csv) · CSV table, 1 KB

| commodity | factor | eff\_date | from\_val | to\_val | cents |
|---|---|---|---|---|---|
| YC | MOIST | 2026-02-02 | 0.0 | 15.1 | 0.0 |
| YC | MOIST | 2026-02-02 | 15.1 | 15.6 | 2.0 |
| YC | MOIST | 2026-02-02 | 15.6 | 16.1 | 4.0 |
| YC | MOIST | 2026-02-02 | 16.1 | 16.6 | 8.0 |
| YC | MOIST | 2026-02-02 | 16.6 | 17.1 | 12.0 |
| YC | MOIST | 2026-02-02 | 17.1 | 17.6 | 16.0 |
| YC | MOIST | 2026-02-02 | 17.6 | 18.1 | 20.0 |
| YC | MOIST | 2026-02-02 | 18.1 | 19.1 | 26.0 |
| YC | MOIST | 2026-02-02 | 19.1 | 99.0 | 34.0 |
| YC | TW | 2026-02-02 | 0.0 | 50.0 | 14.0 |
| YC | TW | 2026-02-02 | 50.0 | 52.0 | 9.0 |
| YC | TW | 2026-02-02 | 52.0 | 54.0 | 4.0 |
| YC | TW | 2026-02-02 | 54.0 | 99.0 | 0.0 |
| WPM | MOIST | 2026-02-02 | 0.0 | 13.1 | 0.0 |
| WPM | MOIST | 2026-02-02 | 13.1 | 13.6 | 12.0 |
| WPM | MOIST | 2026-02-02 | 13.6 | 14.1 | 24.0 |
| WPM | MOIST | 2026-02-02 | 14.1 | 14.6 | 36.0 |
| WPM | MOIST | 2026-02-02 | 14.6 | 99.0 | 50.0 |

## pcg\_tickets\_20260109.db

[Open the file](inputs/pcg_tickets_20260109.db) · SQLite database, 1.2 MB

**Table: schema\_version** (5 rows)

| version | installed\_on | installed\_by |
|---|---|---|
| 3.0 | 2019-07-29 | J. Black |
| 3.2 | 2021-06-14 | J. Black |
| 4.0 | 2022-12-05 | J. Black |
| 4.5.0 | 2024-11-19 | L. Petrov |
| 4.6.0 | 2025-09-04 | J. Black |

**Table: customer** (65 rows)

| cust\_id | acct\_no | name | town | kind | active |
|---|---|---|---|---|---|
| 1 | 1010 | Dugout Creek Farms LLC | Dalton | GROWER | 1 |
| 2 | 1020 | Redington Gap Land &amp; Cattle | Bridgeport | GROWER | 1 |
| 3 | 1030 | Lisco Bench Farms | Lisco | GROWER | 1 |
| 4 | 1040 | Cedar Canyon Dryland Inc | Dalton | GROWER | 1 |
| 5 | 1055 | Rush Creek Ag LLC | Broadwater | GROWER | 1 |
| 6 | 1060 | Holmes Brothers | Broadwater | GROWER | 1 |
| 7 | 1070 | Petrov Farms Inc | Gurley | GROWER | 1 |
| 8 | 1080 | Table Rim Farming Co | Dalton | GROWER | 1 |
| 9 | 1090 | Greenwood Bench LLC | Bridgeport | GROWER | 1 |
| 10 | 1100 | R &amp; J Adams Farms | Broadwater | GROWER | 1 |
| 11 | 1110 | Bishop Irrigated | Bridgeport | GROWER | 1 |
| 12 | 1120 | Cottonwood Pivot Co | Broadwater | GROWER | 1 |
| 13 | 1130 | Tri-Corner Farms | Gurley | GROWER | 1 |
| 14 | 1145 | Northport Ditch Farms | Northport | GROWER | 0 |
| 15 | 1150 | Angora Hill Farm | Angora | GROWER | 1 |

… (50 more rows in the original file)

**Table: commodity** (8 rows)

| commodity\_id | code | descr | unit | lb\_per\_unit |
|---|---|---|---|---|
| 1 | YC | Yellow corn | BU | 56 |
| 2 | HRW | Hard red winter wheat | BU | 60 |
| 3 | WPM | White proso millet | CWT | 100 |
| 4 | PTO | Pinto beans | CWT | 100 |
| 5 | GNB | Great Northern beans | CWT | 100 |
| 6 | SUN | Sunflowers, oil | CWT | 100 |
| 7 | YP | Yellow field peas | BU | 60 |
| 8 | OAT | Oats | BU | 32 |

**Table: truck** (63 rows)

| truck\_id | tag | descr | stored\_tare | tare\_date |
|---|---|---|---|---|
| 1 | 21-7300 | single axle |   |   |
| 2 | 21-7637 | semi, hopper btm |   |   |
| 3 | 64-6978 | twin screw |   |   |
| 4 | 39-3984 | semi, hopper btm | 26720 | 2025-08-31 |
| 5 | 64-5024 | semi, hopper btm |   |   |
| 6 | 64-4779 | semi, hopper btm |   |   |
| 7 | WY-3602 | tandem + pup |   |   |
| 8 | 39-1525 | semi, hopper btm | 27120 | 2025-06-13 |
| 9 | 64-9478 | single axle | 13880 | 2025-10-29 |
| 10 | 64-3708 | semi, hopper btm |   |   |
| 11 | 68-7376 | semi, hopper btm |   |   |
| 12 | 64-8950 | tandem + pup |   |   |
| 13 | WY-424 | twin screw | 21380 | 2025-12-01 |
| 14 | 64-5958 | single axle |   |   |
| 15 | 21-8646 | semi, hopper btm | 26060 | 2025-11-04 |

… (48 more rows in the original file)

**Table: disc\_sched** (60 rows)

| sched\_id | commodity\_id | factor | from\_val | to\_val | cents |
|---|---|---|---|---|---|
| 1 | 1 | MOIST | 0 | 15.6 | 0 |
| 2 | 1 | MOIST | 15.6 | 16.1 | 3 |
| 3 | 1 | MOIST | 16.1 | 16.6 | 6 |
| 4 | 1 | MOIST | 16.6 | 17.1 | 9 |
| 5 | 1 | MOIST | 17.1 | 17.6 | 12 |
| 6 | 1 | MOIST | 17.6 | 18.1 | 15 |
| 7 | 1 | MOIST | 18.1 | 18.6 | 18 |
| 8 | 1 | MOIST | 18.6 | 19.1 | 21 |
| 9 | 1 | MOIST | 19.1 | 99 | 24 |
| 10 | 1 | TW | 0 | 50 | 12 |
| 11 | 1 | TW | 50 | 52 | 7 |
| 12 | 1 | TW | 52 | 54 | 3 |
| 13 | 1 | TW | 54 | 99 | 0 |
| 14 | 1 | FM | 0 | 3.1 | 0 |
| 15 | 1 | FM | 3.1 | 4.1 | 2 |

… (45 more rows in the original file)

**Table: ticket** (7,848 rows)

| ticket\_id | ticket\_no | direction | date\_in | time\_in | date\_out | time\_out | truck\_id | commodity\_id | cust\_id\_1 | pct\_1 | cust\_id\_2 | pct\_2 | cust\_id\_3 | pct\_3 | gross\_lb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 40118 | I | 2019-07-29 | 07:42 | 2019-07-29 | 07:48 | 17 | 2 | 4 |   |   |   |   |   | 72040 |
| 2 | 40119 | I | 2019-07-29 | 09:10 | 2019-07-29 | 09:20 | 56 | 2 | 16 | 75 | 51 | 25 |   |   | 70020 |
| 3 | 40120 | I | 2019-07-29 | 10:27 | 2019-07-29 | 10:34 | 32 | 2 | 21 |   |   |   |   |   | 30460 |
| 4 | 40121 | I | 2019-07-29 | 11:37 | 2019-07-29 | 11:46 | 11 | 7 | 21 |   |   |   |   |   | 78680 |
| 5 | 40122 | I | 2019-07-29 | 11:44 | 2019-07-29 | 11:54 | 2 | 2 | 6 | 60 | 41 | 40 |   |   | 75060 |
| 6 | 40123 | I | 2019-07-29 | 15:55 | 2019-07-29 | 16:04 | 46 | 7 | 24 |   |   |   |   |   | 50280 |
| 7 | 40124 | I | 2019-07-29 | 15:58 | 2019-07-29 | 16:05 | 12 | 2 | 2 |   |   |   |   |   | 78440 |
| 8 | 40125 | I | 2019-07-29 | 16:28 | 2019-07-29 | 16:42 | 59 | 7 | 37 |   |   |   |   |   | 78000 |
| 9 | 40126 | I | 2019-07-29 | 16:45 | 2019-07-29 | 16:52 | 56 | 2 | 23 |   |   |   |   |   | 70360 |
| 10 | 40127 | I | 2019-07-30 | 08:43 | 2019-07-30 | 08:53 | 15 | 7 | 21 | 75 | 58 | 25 |   |   | 80460 |
| 11 | 40128 | I | 2019-07-30 | 09:57 | 2019-07-30 | 10:07 | 11 | 2 | 37 | 75 | 48 | 25 |   |   | 74280 |
| 12 | 40129 | I | 2019-07-30 | 14:26 | 2019-07-30 | 14:40 | 41 | 2 | 21 |   |   |   |   |   | 75460 |
| 13 | 40130 | I | 2019-07-30 | 14:30 | 2019-07-30 | 14:38 | 11 | 2 | 21 |   |   |   |   |   | 69700 |
| 14 | 40131 | I | 2019-07-31 | 08:04 | 2019-07-31 | 08:16 | 54 | 7 | 16 | 75 | 51 | 25 |   |   | 72840 |
| 15 | 40132 | I | 2019-07-31 | 11:51 | 2019-07-31 | 12:06 | 31 | 7 | 19 |   |   |   |   |   | 26620 |

… (7,833 more rows and more columns in the original file)

## rollback\_4.7.0.sql

[Open the file](inputs/rollback_4.7.0.sql) · SQL code, 6 KB

```
-- ---------------------------------------------------------------
-- YardTicket 4.7.0 -> 4.6.0  ROLLBACK   build 4.7.0-rc1   L. Petrov  2026-01-12
-- CR-147
--
-- Run:  sqlite3 -bail <site>.db < rollback_4.7.0.sql
-- Stops without touching anything if a ticket has more than three
-- shares, because 4.6.0 has nowhere to put them.
-- ---------------------------------------------------------------
PRAGMA foreign_keys = OFF;
BEGIN IMMEDIATE;

CREATE TEMP TABLE _guard (ok INTEGER CHECK (ok = 1));
INSERT INTO _guard
SELECT (SELECT COUNT(*) FROM schema_version WHERE version = '4.7.0') = 1
   AND (SELECT COUNT(*) FROM ticket_split WHERE line_no > 3) = 0;
DROP TABLE _guard;

DROP VIEW v_settlement;
DROP VIEW v_open_tickets;
DROP VIEW v_daily_log;

-- ticket, with the share columns back ------------------------------
CREATE TABLE ticket_old (
  ticket_id     INTEGER PRIMARY KEY,
  ticket_no     INTEGER NOT NULL,
  direction     TEXT NOT NULL CHECK (direction IN ('I','O')),
  date_in       TEXT NOT NULL,
  time_in       TEXT NOT NULL,
  date_out      TEXT,
  time_out      TEXT,
  truck_id      INTEGER REFERENCES truck(truck_id),
  commodity_id  INTEGER NOT NULL REFERENCES commodity(commodity_id),
  cust_id_1     INTEGER REFERENCES customer(cust_id),
  pct_1         REAL,
  cust_id_2     INTEGER REFERENCES customer(cust_id),
  pct_2         REAL,
  cust_id_3     INTEGER REFERENCES customer(cust_id),
  pct_3         REAL,
  gross_lb      INTEGER,
  tare_lb       INTEGER,
  moist         REAL,
  test_wt       REAL,
  fm            REAL,
  weighmaster   TEXT,
  field         TEXT,
  void          INTEGER NOT NULL DEFAULT 0 CHECK (void IN (0,1)),
  remarks       TEXT,
  CHECK (gross_lb >= tare_lb)
);
INSERT INTO ticket_old
SELECT k.ticket_id, k.ticket_no, k.direction, k.date_in, k.time_in, k.date_out, k.time_out,
       k.truck_id, k.commodity_id,
       a.cust_id, a.pct, b.cust_id, b.pct, c.cust_id, c.pct,
       k.gross_lb, k.tare_lb, k.moist, k.test_wt, k.fm,
       k.weighmaster, k.field, k.void, k.remarks
  FROM ticket k
  LEFT JOIN ticket_split a ON a.ticket_id = k.ticket_id AND a.line_no = 1
  LEFT JOIN ticket_split b ON b.ticket_id = k.ticket_id AND b.line_no = 2
  LEFT JOIN ticket_split c ON c.ticket_id = k.ticket_id AND c.line_no = 3;
DROP TABLE ticket_audit;
DROP TABLE ticket_split;
DROP TABLE ticket;
ALTER TABLE ticket_old RENAME TO ticket;

CREATE UNIQUE INDEX uq_ticket_no ON ticket(ticket_no);
CREATE INDEX idx_ticket_date_out ON ticket(date_out);
CREATE INDEX idx_ticket_cust1 ON ticket(cust_id_1);
CREATE TRIGGER trg_ticket_nodelete BEFORE DELETE ON ticket
BEGIN
  SELECT RAISE(ABORT, 'Tickets cannot be deleted. Void the ticket instead.');
END;

-- discount schedules: only the original rows go back ----------------
CREATE TABLE disc_sched_old (
  sched_id     INTEGER PRIMARY KEY,
  commodity_id INTEGER NOT NULL REFERENCES commodity(commodity_id),
  factor       TEXT NOT NULL CHECK (factor IN ('MOIST','TW','FM')),
  from_val     REAL NOT NULL,
  to_val       REAL NOT NULL,
  cents        REAL NOT NULL,
  UNIQUE (commodity_id, factor, from_val)
);
INSERT INTO disc_sched_old
SELECT sched_id, commodity_id, factor, from_val, to_val, cents
  FROM disc_sched WHERE eff_date = '1900-01-01';
DROP TABLE disc_sched;
ALTER TABLE disc_sched_old RENAME TO disc_sched;

-- 4.6.0 views --------------------------------------------------------
CREATE VIEW v_settlement AS
WITH t AS (
  SELECT k.*, k.gross_lb - k.tare_lb AS net,
         COALESCE((SELECT SUM(d.cents) FROM disc_sched d
                    WHERE d.commodity_id = k.commodity_id
                      AND (   (d.factor = 'MOIST' AND k.moist   >= d.from_val AND k.moist   < d.to_val)
                           OR (d.factor = 'TW'    AND k.test_wt >= d.from_val AND k.test_wt < d.to_val)
                           OR (d.factor = 'FM'    AND k.fm      >= d.from_val AND k.fm      < d.to_val))), 0) AS cents
    FROM ticket k
   WHERE k.direction = 'I' AND k.void = 0 AND k.date_out IS NOT NULL
), s AS (
  SELECT ticket_id, 1 AS line_no, cust_id_1 AS cust_id, COALESCE(pct_1, 100.0) AS pct,
         net - COALESCE(ROUND(net * pct_2 / 100), 0) - COALESCE(ROUND(net * pct_3 / 100), 0) AS lb
    FROM t
  UNION ALL
  SELECT ticket_id, 2, cust_id_2, pct_2, ROUND(net * pct_2 / 100) FROM t WHERE cust_id_2 IS NOT NULL
  UNION ALL
  SELECT ticket_id, 3, cust_id_3, pct_3, ROUND(net * pct_3 / 100) FROM t WHERE cust_id_3 IS NOT NULL
)
SELECT t.ticket_id, t.ticket_no, t.date_out, m.code AS commodity, s.line_no,
       c.acct_no, c.name AS cust_name, s.pct,
       CAST(s.lb AS INTEGER) AS net_lb,
       ROUND(s.lb / m.lb_per_unit, 2) AS units,
       t.cents AS disc_cents,
       ROUND(ROUND(s.lb / m.lb_per_unit, 2) * t.cents / 100, 2) AS disc_amt
  FROM t
  JOIN s ON s.ticket_id = t.ticket_id
  JOIN customer c ON c.cust_id = s.cust_id
  JOIN commodity m ON m.commodity_id = t.commodity_id;
CREATE VIEW v_open_tickets AS
SELECT k.ticket_no, k.direction, k.date_in, k.time_in, r.tag, m.code AS commodity,
       c.name AS cust_name, COALESCE(k.gross_lb, k.tare_lb) AS first_weight
  FROM ticket k
  JOIN commodity m ON m.commodity_id = k.commodity_id
  LEFT JOIN truck r ON r.truck_id = k.truck_id
  LEFT JOIN customer c ON c.cust_id = k.cust_id_1
 WHERE k.date_out IS NULL AND k.void = 0;
CREATE VIEW v_daily_log AS
SELECT k.date_out, k.direction, m.code AS commodity, COUNT(*) AS loads,
       SUM(k.gross_lb - k.tare_lb) AS net_lb
  FROM ticket k
  JOIN commodity m ON m.commodity_id = k.commodity_id
 WHERE k.date_out IS NOT NULL AND k.void = 0
 GROUP BY k.date_out, k.direction, m.code;

DELETE FROM schema_version WHERE version = '4.7.0';

COMMIT;
PRAGMA foreign_keys = ON;
```

## test\_log\_4.6.0.xlsx

[Open the file](inputs/test_log_4.6.0.xlsx) · Excel workbook, 9 KB

**Sheet: Release**

| YardTicket release test log |   |
|---|---|
| Release | 4.6.0 |
| Change request | CR-139 |
| Builds tested | 4.6.0-rc1, 4.6.0-rc2 |
| Database copy used | pcg\_tickets\_20250829.db (4.5.0, 7,035 tickets, last no. 47152) |
| SQLite version | 3.45.1 |
| Tested by | Kavita Adams |
| Dates | 2025-09-02 to 2025-09-03 |
| Tests run | 17 |
| Passed / failed / not run | 17 / 0 / 0 after retest on rc2 (15 / 2 / 0 on rc1) |
| Open defects | Severity 1: 0   Severity 2: 0   Severity 3: 0 |
| Decision | GO on 4.6.0-rc2 |
| Reason | Both rc1 defects fixed and retested. All tests run again on rc2. |
| Conditions for install | Jacob copies the .db file first. Close YardTicket on both PCs before running the script. |
| Severity | Meaning |
| 1 | Loses or damages data, or pays somebody the wrong amount. No release. |
| 2 | A requirement is not met, or something that worked before does not. No release unless Debra signs off on a workaround. |
| 3 | Cosmetic or a nuisance. Can go out; fix in the next build. |

**Sheet: Tests**

| Test | CR item | What is checked | How | Expected | Actual | Result | Defect | Build | Run on | Retest |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 | - | Upgrade runs clean | sqlite3 -bail on a fresh copy | Exit 0, no messages | Exit 0, no messages | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T02 | - | File is sound after upgrade | PRAGMA integrity\_check; PRAGMA foreign\_key\_check | ok; no rows | ok; no rows | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T03 | - | No tickets lost | SELECT COUNT(\*) FROM ticket before and after | 7,035 | 7,035 | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T04 | - | Void tickets kept | SELECT COUNT(\*) FROM ticket WHERE void = 1 | 47 | 47 | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T05 | - | No customers lost | SELECT COUNT(\*) FROM customer | 65 | 65 | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T06 | 1 | fm changed from TEXT to REAL, values kept | Compare fm old and new, ticket by ticket | 4,023 values, all equal | 38 tickets keyed with a % sign ("1.4%") came over as blank | Fail | 4.6.0-D1 | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T07 | 1 | Blank fm stays blank | fm IS NULL before and after, by ticket\_id | Same tickets | Same tickets | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T08 | 2 | Truck tare date column is there and blank | PRAGMA table\_info(truck); SELECT COUNT(\*) FROM truck WHERE tare\_date IS NOT NULL | TEXT; 0 | TEXT; 0 | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T09 | 2 | Tare date takes a date | UPDATE one truck, read it back | 2025-09-02 | 2025-09-02 | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T10 | 3 | v\_daily\_log loads and pounds, October 2024 inbound | SUM(loads), SUM(net\_lb) against a hand query on ticket, voids out | 238 loads, 9,729,120 lb | 241 loads: void tickets were counted | Fail | 4.6.0-D2 | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T11 | 3 | v\_daily\_log leaves out open tickets | Add one open ticket, query today | No row | No row | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T12 | - | v\_settlement unchanged | EXCEPT both ways, old copy attached | 8,286 lines, no differences | 8,286 lines, no differences | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T13 | - | v\_open\_tickets unchanged | EXCEPT both ways | No differences | No differences | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T14 | - | Ticket delete still refused | DELETE one closed ticket | Error: Tickets cannot be deleted | Error: Tickets cannot be deleted | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T15 | - | Duplicate ticket number refused | INSERT an existing ticket\_no | UNIQUE error | UNIQUE error | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T16 | - | Tare above gross refused | UPDATE tare\_lb to gross + 20 | CHECK error | CHECK error | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |
| T17 | 4 | Rollback returns to 4.5.0 | Run rollback, compare ticket and v\_settlement with the original | No differences; version 4.5.0 | No differences; version 4.5.0 | Pass |   | rc1 | 2025-09-02 | Pass rc2, 2025-09-03 |

**Sheet: Defects**

| Defect | Found in | Test | Severity | What happens | How to see it | How many | Status | Fixed in | Retested |
|---|---|---|---|---|---|---|---|---|---|
| 4.6.0-D1 | rc1 | T06 | 1 | FM values keyed with a % sign are blank after the upgrade, so those loads lose their FM discount. | Upgrade a copy. Compare ticket.fm with the 4.5.0 copy where the old value ends in %. | 38 tickets, 2019-09 to 2022-10 | Closed | rc2 | 2025-09-03 pass |
| 4.6.0-D2 | rc1 | T10 | 2 | v\_daily\_log counts void tickets. | Query October 2024 inbound against ticket with void = 0. | 3 loads in October 2024; every month with a void ticket is off | Closed | rc2 | 2025-09-03 pass |

## upgrade\_4.7.0.sql

[Open the file](inputs/upgrade_4.7.0.sql) · SQL code, 8 KB

```
-- ---------------------------------------------------------------
-- YardTicket 4.6.0 -> 4.7.0      build 4.7.0-rc1      L. Petrov  2026-01-12
-- CR-147: ticket shares, dated discount schedules, ticket audit
--
-- Run:  sqlite3 -bail <site>.db < upgrade_4.7.0.sql
-- (-bail matters: the first error has to stop the run)
-- ---------------------------------------------------------------
PRAGMA foreign_keys = OFF;
BEGIN IMMEDIATE;

-- stop here if 4.7.0 is already on, or if this is not a 4.6.0 database
CREATE TEMP TABLE _guard (ok INTEGER CHECK (ok = 1));
INSERT INTO _guard
SELECT (SELECT COUNT(*) FROM schema_version WHERE version = '4.7.0') = 0
   AND (SELECT COUNT(*) FROM schema_version WHERE version = '4.6.0') = 1;
DROP TABLE _guard;

DROP VIEW v_settlement;
DROP VIEW v_open_tickets;
DROP VIEW v_daily_log;

-- 1. shares -----------------------------------------------------
CREATE TABLE ticket_split (
  ticket_id  INTEGER NOT NULL REFERENCES ticket(ticket_id),
  line_no    INTEGER NOT NULL CHECK (line_no BETWEEN 1 AND 6),
  cust_id    INTEGER NOT NULL REFERENCES customer(cust_id),
  pct        REAL    NOT NULL CHECK (pct > 0 AND pct <= 100),
  PRIMARY KEY (ticket_id, line_no)
);

INSERT INTO ticket_split (ticket_id, line_no, cust_id, pct)
SELECT ticket_id, 1, cust_id_1, pct_1 FROM ticket WHERE pct_1 > 0;
INSERT INTO ticket_split (ticket_id, line_no, cust_id, pct)
SELECT ticket_id, 2, cust_id_2, pct_2 FROM ticket WHERE pct_2 > 0;
INSERT INTO ticket_split (ticket_id, line_no, cust_id, pct)
SELECT ticket_id, 3, cust_id_3, pct_3 FROM ticket WHERE pct_3 > 0;

CREATE INDEX idx_split_cust ON ticket_split(cust_id);

-- 2. rebuild ticket without the six share columns ----------------
CREATE TABLE ticket_new (
  ticket_id     INTEGER PRIMARY KEY,
  ticket_no     INTEGER NOT NULL,
  direction     TEXT NOT NULL CHECK (direction IN ('I','O')),
  date_in       TEXT NOT NULL,
  time_in       TEXT NOT NULL,
  date_out      TEXT,
  time_out      TEXT,
  truck_id      INTEGER REFERENCES truck(truck_id),
  commodity_id  INTEGER NOT NULL REFERENCES commodity(commodity_id),
  gross_lb      INTEGER,
  tare_lb       INTEGER,
  moist         REAL,
  test_wt       REAL,
  fm            REAL,
  weighmaster   TEXT,
  field         TEXT,
  void          INTEGER NOT NULL DEFAULT 0 CHECK (void IN (0,1)),
  remarks       TEXT,
  CHECK (gross_lb >= tare_lb)
);
INSERT INTO ticket_new
SELECT ticket_id, ticket_no, direction, date_in, time_in, date_out, time_out,
       truck_id, commodity_id, gross_lb, tare_lb, moist, test_wt, fm,
       weighmaster, field, void, remarks
  FROM ticket;
DROP TABLE ticket;
ALTER TABLE ticket_new RENAME TO ticket;

CREATE UNIQUE INDEX uq_ticket_no ON ticket(ticket_no);
CREATE INDEX idx_ticket_date_out ON ticket(date_out);

-- 3. dated discount schedules -------------------------------------
CREATE TABLE disc_sched_new (
  sched_id     INTEGER PRIMARY KEY,
  commodity_id INTEGER NOT NULL REFERENCES commodity(commodity_id),
  factor       TEXT NOT NULL CHECK (factor IN ('MOIST','TW','FM')),
  eff_date     TEXT NOT NULL DEFAULT '1900-01-01',
  from_val     REAL NOT NULL,
  to_val       REAL NOT NULL,
  cents        REAL NOT NULL,
  UNIQUE (commodity_id, factor, eff_date, from_val)
);
INSERT INTO disc_sched_new
SELECT sched_id, commodity_id, factor, '1900-01-01', from_val, to_val, cents
  FROM disc_sched;
DROP TABLE disc_sched;
ALTER TABLE disc_sched_new RENAME TO disc_sched;

-- 4. audit of closed tickets ---------------------------------------
CREATE TABLE ticket_audit (
  audit_id    INTEGER PRIMARY KEY,
  ticket_id   INTEGER NOT NULL REFERENCES ticket(ticket_id),
  changed_at  TEXT NOT NULL DEFAULT (datetime('now','localtime')),
  column_name TEXT NOT NULL,
  old_value,
  new_value
);
CREATE INDEX idx_audit_ticket ON ticket_audit(ticket_id);

CREATE TRIGGER trg_audit_gross AFTER UPDATE OF gross_lb ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.gross_lb <> NEW.gross_lb
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'gross_lb', OLD.gross_lb, NEW.gross_lb);
END;
CREATE TRIGGER trg_audit_tare AFTER UPDATE OF tare_lb ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.tare_lb <> NEW.tare_lb
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'tare_lb', OLD.tare_lb, NEW.tare_lb);
END;
CREATE TRIGGER trg_audit_moist AFTER UPDATE OF moist ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.moist <> NEW.moist
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'moist', OLD.moist, NEW.moist);
END;
CREATE TRIGGER trg_audit_test_wt AFTER UPDATE OF test_wt ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.test_wt <> NEW.test_wt
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'test_wt', OLD.test_wt, NEW.test_wt);
END;
CREATE TRIGGER trg_audit_fm AFTER UPDATE OF fm ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.fm <> NEW.fm
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'fm', OLD.fm, NEW.fm);
END;
CREATE TRIGGER trg_audit_void AFTER UPDATE OF void ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.void <> NEW.void
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'void', OLD.void, NEW.void);
END;

-- 5. views -----------------------------------------------------------
CREATE VIEW v_settlement AS
WITH t AS (
  SELECT k.*, k.gross_lb - k.tare_lb AS net,
         COALESCE((SELECT SUM(d.cents) FROM disc_sched d
                    WHERE d.commodity_id = k.commodity_id
                      AND (   (d.factor = 'MOIST' AND k.moist   >= d.from_val AND k.moist   < d.to_val)
                           OR (d.factor = 'TW'    AND k.test_wt >= d.from_val AND k.test_wt < d.to_val)
                           OR (d.factor = 'FM'    AND k.fm      >= d.from_val AND k.fm      < d.to_val))
                      AND d.eff_date = (SELECT MAX(e.eff_date) FROM disc_sched e
                                         WHERE e.commodity_id = d.commodity_id
                                           AND e.factor = d.factor
                                           AND e.eff_date < k.date_out)), 0) AS cents
    FROM ticket k
   WHERE k.direction = 'I' AND k.void = 0 AND k.date_out IS NOT NULL
), s AS (
  SELECT t.ticket_id, p.line_no, p.cust_id, p.pct,
         CASE WHEN p.line_no = 1
              THEN t.net - COALESCE((SELECT SUM(ROUND(t.net * q.pct / 100)) FROM ticket_split q
                                      WHERE q.ticket_id = t.ticket_id AND q.line_no > 1), 0)
              ELSE ROUND(t.net * p.pct / 100)
         END AS lb,
         t.ticket_no, t.date_out, t.commodity_id, t.cents
    FROM t
    JOIN ticket_split p ON p.ticket_id = t.ticket_id
)
SELECT s.ticket_id, s.ticket_no, s.date_out, m.code AS commodity, s.line_no,
       c.acct_no, c.name AS cust_name, s.pct,
       CAST(s.lb AS INTEGER) AS net_lb,
       ROUND(s.lb / m.lb_per_unit, 2) AS units,
       s.cents AS disc_cents,
       ROUND(ROUND(s.lb / m.lb_per_unit, 2) * s.cents / 100, 2) AS disc_amt
  FROM s
  JOIN customer c ON c.cust_id = s.cust_id
  JOIN commodity m ON m.commodity_id = s.commodity_id;

CREATE VIEW v_open_tickets AS
SELECT k.ticket_no, k.direction, k.date_in, k.time_in, r.tag, m.code AS commodity,
       c.name AS cust_name, COALESCE(k.gross_lb, k.tare_lb) AS first_weight
  FROM ticket k
  JOIN commodity m ON m.commodity_id = k.commodity_id
  LEFT JOIN truck r ON r.truck_id = k.truck_id
  LEFT JOIN ticket_split p ON p.ticket_id = k.ticket_id AND p.line_no = 1
  LEFT JOIN customer c ON c.cust_id = p.cust_id
 WHERE k.date_out IS NULL AND k.void = 0;

CREATE VIEW v_daily_log AS
SELECT k.date_out, k.direction, m.code AS commodity, COUNT(*) AS loads,
       SUM(k.gross_lb - k.tare_lb) AS net_lb
  FROM ticket k
  JOIN commodity m ON m.commodity_id = k.commodity_id
 WHERE k.date_out IS NOT NULL AND k.void = 0
 GROUP BY k.date_out, k.direction, m.code;

INSERT INTO schema_version (version, installed_on, installed_by)
VALUES ('4.7.0', date('now','localtime'), 'upgrade script');

COMMIT;
PRAGMA foreign_keys = ON;
```
