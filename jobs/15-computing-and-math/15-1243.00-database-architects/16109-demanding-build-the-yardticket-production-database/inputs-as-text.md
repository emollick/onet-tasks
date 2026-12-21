# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_yardticket\_odds\_and\_ends.eml

[Open the file](inputs/FW_yardticket_odds_and_ends.eml) · email, 3 KB

```
From: Rachel Martin <rmartin@sunkhazewood.com>
To: IS Work Orders <workorders@sunkhazewood.com>
Date: Mon, 14 Sep 2026 16:51:08 -0400
Subject: FW: RE: YardTicket odds and ends before we build

For the file on WO-26-0388. They each want what they want. I have not answered any of it.

Rachel

-----Original Message-----
From: Margaret Morris
Sent: Friday, September 11, 2026 3:22 PM
To: Winona Taylor; Randy Tanaka; Brandon Arnold; Ann Stephens; Tunde Jones
Cc: Rachel Martin; Marvin Weber
Subject: RE: YardTicket odds and ends before we build

Only one from me. The auditors' finding last year was statement numbers we could not account for. They
pulled a run of 400 and eleven were missing with no explanation. Whatever the new system does,
I need every number in the run to be a statement I can put my hand on.

Margaret

-----Original Message-----
From: Winona Taylor
Sent: Friday, September 11, 2026 11:05 AM
To: Randy Tanaka; Brandon Arnold; Ann Stephens; Tunde Jones
Cc: Rachel Martin; Margaret Morris; Marvin Weber
Subject: RE: YardTicket odds and ends before we build

Three things.

1. Contract volume. We paid for 61 MBF last winter that the owner had never agreed to sell, and I had
to explain it to the board. I want the system to refuse any load that takes a contract over. Not a
warning, a refusal. Marvin has this in his draft and I was glad to see it.

2. Statement numbers. Paper finished at S2026-000871 (week ending August 22). YardTicket picks up from
the next one, same format, in party number order within the week. They start again at 000001 each
January, by week-ending date.

3. If you ever find two prices starting the same day for the same thing, that is mine to sort out.
Please do not pick one.

Winona

-----Original Message-----
From: Brandon Arnold
Sent: Friday, September 11, 2026 6:48 AM
To: Randy Tanaka; Ann Stephens; Tunde Jones
Cc: Rachel Martin; Winona Taylor; Marvin Weber
Subject: RE: YardTicket odds and ends before we build

Ashland was down from Tuesday noon to Thursday morning last week and sent 40-some when it came back.
Same contract can be coming across the scale in Milford and Lincoln at the same minute. Just
want to be sure whoever builds this knows that.

Brandon

-----Original Message-----
From: Randy Tanaka
Sent: Thursday, September 10, 2026 4:37 PM
To: Tunde Jones; Ann Stephens
Cc: Rachel Martin; Winona Taylor; Brandon Arnold; Marvin Weber
Subject: YardTicket odds and ends before we build

Tunde, the lot volume page was slow in the pilot. Can we have a summary that refreshes overnight and
point the portal straight at that? Same for the ticket list if it helps. Day-old numbers are fine with
members.

Also Floyd Dubois called again. He and the family trust own that lot together and he wants to know
that his figures are his and theirs are theirs. I told him yes.

Randy
```

## app\_db\_interface.md

[Open the file](inputs/app_db_interface.md) · text, 3 KB

# YardTicket: what the application calls in the database

Tunde Jones, 9 Sept 2026. The stations, portal and office screens are already built against
these names, arguments and columns. Please keep them. Anything behind them is yours.

## Stations (login `station_app`)

`yt.post_ticket(p jsonb) returns jsonb`

```json
{
  "client_ref": "7c1e0a52-93d8-4f0b-8a6e-2b5f61d7c904",
  "attempt": 2,
  "sent_at": "2026-09-09T10:31:52-04:00",
  "app_version": "3.4.2",
  "queue_depth": 14,
  "yard": "MIL",
  "ticket_no": "03188",
  "scaled_at": "2026-09-09T10:07:00-04:00",
  "station": "MIL-2",
  "scaler": "SC-07",
  "contract_no": "C-26-014",
  "trucker_no": 1052,
  "logs": [
    {"log_no": 1, "species": "WP", "product": "SAW", "length_ft": 16, "dia_in": 14,
     "gross_bf": 135, "defect_bf": 10, "net_bf": 125}
  ]
}
```

Returns `{"status": ..., "ticket_id": ..., "message": ...}`. `status` is one of:

| status | what the station does |
|---|---|
| `accepted` | drops it from the queue |
| `held` | drops it from the queue, shows `message` to the scaler |
| `duplicate` | drops it from the queue, says nothing |
| `review` | drops it from the queue, tells the scaler the office will call. `ticket_id` may be null |

The queue is strictly first in, first out. If the call raises an error, or there is no answer in
10 seconds, the station sends the same ticket again and keeps doing so until it gets one of the
four answers. Nothing behind it moves. `attempt`, `sent_at` and `queue_depth` are filled in fresh on each send.

## Office (login `office_app`)

| call | returns |
|---|---|
| `yt.void_ticket(p_ticket_id bigint, p_reason text, p_by text)` | void |
| `yt.close_week(p_week_ending date, p_by text)` | integer, number of statements made. 0 if that week is already closed. Error if the date is not a Saturday |
| `office.waiting_tickets` | `yard, ticket_no, scaled_at, contract_no, reason`. Everything received that will not be paid until somebody does something |
| `office.statements` | `statement_no, week_ending, payee_no, amount` |
| `office.statement_lines` | `statement_no, week_ending, payee_no, pay_role, ticket_id, lot_no, species, product, net_bf, rate, amount` |

The Close button has no guard on it. People do click twice.

## Portal (login `portal_app`)

`yt.set_viewer(p_party_no integer) returns void`, then any of:

| view | columns |
|---|---|
| `portal.my_tickets` | `ticket_id, yard, season, ticket_no, scaled_at, lot_no, contract_no, trucker_no, net_bf, status` (`accepted`, `held` or `void`) |
| `portal.my_statement_lines` | same columns as `office.statement_lines` |
| `portal.my_lot_volume` | `lot_no, season, species, product, net_bf, loads`. Leaves out void tickets |

How the portal uses it: each page request takes a connection from the pool, runs
`select yt.set_viewer(:party_no)` as its first statement, runs the page's queries (usually two or
three), and gives the connection back. The data layer runs with autocommit on. There is one place
in the code where this happens, so if it has to change it is a small job, but I need to know by 25 September.

## Not built yet

Contract amendments, releasing held loads and clearing the review list are phase 2 screens.

## mweber\_draft\_schema\_v3.sql

[Open the file](inputs/mweber_draft_schema_v3.sql) · SQL code, 5 KB

```
-- yardticket production schema, DRAFT v3
-- M. Weber, 2026-08-28. Not finished: no load, no close, grants to do.
-- Monthly partitions so we can drop old months when the seven years is up.

CREATE SCHEMA yt;
CREATE SCHEMA portal;
CREATE SCHEMA office;

CREATE TABLE yt.party (
    party_no    integer PRIMARY KEY,
    name        text NOT NULL,
    kind        text NOT NULL,
    town        text,
    tin         text,
    bank_acct   text
);

CREATE TABLE yt.lot_owner (
    lot_no      text NOT NULL,
    owner_no    integer NOT NULL REFERENCES yt.party,
    pct         numeric(5,2) NOT NULL CHECK (pct > 0 AND pct <= 100),
    owned_from  date NOT NULL,
    owned_to    date,
    PRIMARY KEY (lot_no, owner_no, owned_from)
);

CREATE TABLE yt.forester_agreement (
    forester_no integer NOT NULL REFERENCES yt.party,
    lot_no      text NOT NULL,
    owner_no    integer NOT NULL REFERENCES yt.party,
    from_date   date NOT NULL,
    to_date     date
);

CREATE TABLE yt.contract (
    contract_no    text PRIMARY KEY,
    lot_no         text NOT NULL,
    contractor_no  integer NOT NULL REFERENCES yt.party,
    authorised_mbf numeric(10,3) NOT NULL,
    start_date     date,
    end_date       date
);

CREATE TABLE yt.price (
    contract_no text NOT NULL REFERENCES yt.contract,
    pay_role    text NOT NULL,
    species     text NOT NULL,
    product     text NOT NULL,
    rate        numeric(9,2) NOT NULL,
    from_date   date NOT NULL,
    through     date
);
CREATE INDEX ON yt.price (contract_no, pay_role, species, product, from_date);

CREATE TABLE yt.ticket (
    ticket_id   bigserial,
    client_ref  uuid NOT NULL,
    yard        text NOT NULL,
    ticket_no   text NOT NULL,
    scaled_at   timestamptz NOT NULL,
    received_at timestamptz NOT NULL DEFAULT now(),
    station     text,
    scaler      text,
    contract_no text NOT NULL REFERENCES yt.contract,
    trucker_no  integer NOT NULL REFERENCES yt.party,
    net_bf      integer NOT NULL,
    status      text NOT NULL DEFAULT 'accepted',
    PRIMARY KEY (ticket_id, scaled_at),
    UNIQUE (client_ref, scaled_at)
) PARTITION BY RANGE (scaled_at);

CREATE TABLE yt.ticket_line (
    ticket_id   bigint NOT NULL,
    scaled_at   timestamptz NOT NULL,
    log_no      integer NOT NULL,
    species     text NOT NULL,
    product     text NOT NULL,
    length_ft   integer,
    dia_in      integer,
    gross_bf    integer,
    defect_bf   integer,
    net_bf      integer NOT NULL,
    PRIMARY KEY (ticket_id, scaled_at, log_no),
    FOREIGN KEY (ticket_id, scaled_at) REFERENCES yt.ticket (ticket_id, scaled_at)
) PARTITION BY RANGE (scaled_at);

DO $$
DECLARE m date;
BEGIN
  FOR m IN SELECT generate_series('2026-02-01'::date, '2027-12-01'::date, '1 month')::date LOOP
    EXECUTE format('CREATE TABLE yt.ticket_%s PARTITION OF yt.ticket FOR VALUES FROM (%L) TO (%L)',
                   to_char(m,'YYYYMM'), m, m + interval '1 month');
    EXECUTE format('CREATE TABLE yt.ticket_line_%s PARTITION OF yt.ticket_line FOR VALUES FROM (%L) TO (%L)',
                   to_char(m,'YYYYMM'), m, m + interval '1 month');
  END LOOP;
END $$;

CREATE TABLE yt.statement (
    statement_id bigserial PRIMARY KEY,
    week_ending  date NOT NULL,
    payee_no     integer NOT NULL REFERENCES yt.party,
    amount       numeric(12,2) NOT NULL
);

CREATE TABLE yt.statement_line (
    statement_id  bigint NOT NULL REFERENCES yt.statement,
    ticket_id     bigint NOT NULL,
    species       text NOT NULL,
    product       text NOT NULL,
    net_bf        integer NOT NULL,
    stumpage_rate numeric(9,2),
    logging_rate  numeric(9,2),
    trucking_rate numeric(9,2),
    amount        numeric(12,2) NOT NULL
);

-- contract volume, per W. Taylor
CREATE FUNCTION yt.check_volume() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE used bigint; cap numeric;
BEGIN
  SELECT coalesce(sum(net_bf),0) INTO used FROM yt.ticket
   WHERE contract_no = NEW.contract_no AND status <> 'void';
  SELECT authorised_mbf * 1000 INTO cap FROM yt.contract WHERE contract_no = NEW.contract_no;
  IF used + NEW.net_bf > cap THEN
    RAISE EXCEPTION 'contract % is over its authorised volume', NEW.contract_no;
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER check_volume BEFORE INSERT ON yt.ticket
  FOR EACH ROW EXECUTE FUNCTION yt.check_volume();

-- portal
CREATE FUNCTION yt.set_viewer(p_party_no integer) RETURNS void LANGUAGE sql AS $$
  SELECT set_config('yt.viewer', p_party_no::text, false);
$$;

ALTER TABLE yt.ticket ENABLE ROW LEVEL SECURITY;
CREATE POLICY viewer ON yt.ticket FOR SELECT USING (
     trucker_no = current_setting('yt.viewer')::int
  OR contract_no IN (SELECT contract_no FROM yt.contract
                      WHERE contractor_no = current_setting('yt.viewer')::int)
  OR contract_no IN (SELECT c.contract_no FROM yt.contract c JOIN yt.lot_owner o USING (lot_no)
                      WHERE o.owner_no = current_setting('yt.viewer')::int)
);

CREATE VIEW portal.my_tickets AS
SELECT ticket_id, yard, ticket_no, scaled_at, contract_no, trucker_no, net_bf, status
  FROM yt.ticket;

GRANT USAGE ON SCHEMA portal TO portal_app;
GRANT SELECT ON portal.my_tickets TO portal_app;

-- TODO foresters, statement lines, lot volume, close, loads, office views
```

## office\_records\_2026-09-11.xlsx

[Open the file](inputs/office_records_2026-09-11.xlsx) · Excel workbook, 24 KB

**Sheet: About**

- Sunkhaze Wood Marketing Cooperative: office records for the YardTicket pilot
- Pulled Friday 9/11/2026 from Landowner Services (A. Stephens) and Accounting (W. Taylor)
- Parties: everybody we pay or who has a portal login. TIN is last four only here; full TINs and bank details come over separately at cutover.
- Lot owners: one line per owner per lot. Interest is as written in the deed. Percent is the old statement program's column. Dates are first and last day owned.
- Forester agreements: which consulting forester acts for which owner, on which lot. First and last day in force.
- Contracts: the sixteen pilot contracts. Authorised volume is net MBF (International 1/4-inch). All sixteen started cutting on or after 2/2/2026, so every load on them is in tickets.csv.
- Prices: \$ per net MBF. 'Through' is the last day the price applies, where somebody filled it in.

**Sheet: Parties**

| Party no. | Name | Kind | Town | TIN (last 4) | Portal login |
|---|---|---|---|---|---|
| 1001 | Passadumkeag Heritage Timberlands LLC | OWNER | Lincoln | 4185 | Y |
| 1002 | Floyd Dubois | OWNER | Milford | 8684 | Y |
| 1003 | Dubois Family Trust | OWNER | Milford | 7628 | Y |
| 1004 | Cold Stream Pond Woodlots LLC | OWNER;CONTRACTOR | Enfield | 4080 | Y |
| 1005 | Sebec Ridge Land Trust | OWNER | Dover-Foxcroft | 2569 | Y |
| 1006 | Olamon Stream Realty Trust | OWNER | Greenbush | 7685 | N |
| 1007 | Birch Point Woodlands LLC | OWNER | Howland | 6238 | Y |
| 1008 | Third Branch Holdings LLC | OWNER | Bangor | 9403 | Y |
| 1009 | Schoodic View Family LP | OWNER | Brownville | 3550 | Y |
| 1010 | Great Works Forestry Fund LP | OWNER | Portland | 2983 | N |
| 1011 | Nahma Acres Inc | OWNER | Milo | 6380 | Y |
| 1012 | Boyd Lake Trust | OWNER | Orneville | 1178 | Y |
| 1013 | Mattamiscon Land Company | OWNER | Lincoln | 7288 | Y |
| 1014 | Upper Cross Realty | OWNER | Ashland | 0029 | N |
| 1015 | Hathorn Brook Trust No. 1 | OWNER | Veazie | 0087 | Y |
| 1016 | Hathorn Brook Trust No. 2 | OWNER | Veazie | 3530 | N |
| 1017 | Hathorn Brook Trust No. 3 | OWNER | Holden | 2717 | N |
| 1018 | Machias Headwaters LLC | OWNER | Ashland | 4739 | Y |
| 1019 | Ragged Mountain Woodland Co-ownership | OWNER | Hampden | 3258 | Y |
| 1031 | Alder Stream Logging Inc | CONTRACTOR | Corinth | 3355 | Y |
| 1032 | Burnt Land Harvesting LLC | CONTRACTOR | Lee | 3225 | N |
| 1033 | Hardscrabble Timber Harvesting Inc | CONTRACTOR;TRUCKER | Medford | 6278 | Y |
| 1034 | Squa Pan Mechanical Logging | CONTRACTOR | Ashland | 5917 | Y |
| 1035 | Two Rivers Cut-to-Length LLC | CONTRACTOR | Medway | 2387 | Y |
| 1051 | Pea Cove Trucking | TRUCKER | Old Town | 5437 | Y |
| 1052 | Stud Mill Road Haulage LLC | TRUCKER | Greenfield | 9881 | Y |
| 1053 | Northern Tier Log Transport | TRUCKER | Masardis | 9764 | Y |
| 1054 | Black Cap Trucking Inc | TRUCKER | Eddington | 5536 | Y |
| 1071 | Penquis Ridge Forestry Consultants | FORESTER | Bangor | 5822 | Y |
| 1072 | Hemlock Hill Forest Management | FORESTER | Orono | 7876 | Y |
| 1073 | Aroostook Cruising &amp; Appraisal | FORESTER | Presque Isle | 3027 | Y |

**Sheet: Lot owners**

| Lot | Lot name | Town | Owner no. | Interest (deed) | Percent | Owned from | Owned to |
|---|---|---|---|---|---|---|---|
| L-104 | Stud Mill North | Greenfield | 1001 | 1/1 | 100 | 2019-06-03 |   |
| L-107 | Spring Lake Block | T3 R1 NBPP | 1001 | 1/1 | 100 | 2019-06-03 |   |
| L-112 | Cold Stream East | Lowell | 1001 | 1/1 | 100 | 2021-02-11 |   |
| L-118 | Dubois Home Lot | Milford | 1002 | 5/12 | 41.67 | 2014-09-22 |   |
| L-118 | Dubois Home Lot | Milford | 1003 | 7/12 | 58.33 | 2014-09-22 |   |
| L-121 | Enfield Horseback | Enfield | 1004 | 1/1 | 100 | 2016-04-01 |   |
| L-126 | Sebec Ridge | Dover-Foxcroft | 1005 | 1/1 | 100 | 2011-10-14 |   |
| L-133 | Olamon Back Lot | Greenbush | 1006 | 1/1 | 100 | 2018-01-09 | 2026-08-25 |
| L-133 | Olamon Back Lot | Greenbush | 1010 | 1/1 | 100 | 2026-08-26 |   |
| L-135 | Birch Point | Howland | 1007 | 1/1 | 100 | 2020-07-30 |   |
| L-141 | Third Branch | Amherst | 1008 | 1/2 | 50 | 2022-03-03 |   |
| L-141 | Third Branch | Amherst | 1009 | 1/4 | 25 | 2022-03-03 |   |
| L-141 | Third Branch | Amherst | 1019 | 1/4 | 25 | 2022-03-03 |   |
| L-146 | Schoodic View | Brownville | 1009 | 1/1 | 100 | 2013-05-06 |   |
| L-152 | Nahma Tract | Milo | 1011 | 1/1 | 100 | 2017-08-18 |   |
| L-158 | Boyd Lake | Orneville | 1012 | 1/2 | 50 | 2015-12-01 |   |
| L-158 | Boyd Lake | Orneville | 1011 | 1/3 | 33.33 | 2015-12-01 |   |
| L-158 | Boyd Lake | Orneville | 1013 | 1/6 | 16.67 | 2015-12-01 | 2026-08-15 |
| L-163 | Mattamiscon West | Chester | 1013 | 1/1 | 100 | 2012-06-29 |   |
| L-170 | Cross Lake | T14 R6 | 1014 | 1/1 | 100 | 2023-09-12 |   |
| L-174 | Hathorn Brook | Veazie | 1015 | 1/3 | 33.33 | 2009-03-20 |   |
| L-174 | Hathorn Brook | Veazie | 1016 | 1/3 | 33.33 | 2009-03-20 |   |
| L-174 | Hathorn Brook | Veazie | 1017 | 1/3 | 33.33 | 2009-03-20 |   |
| L-181 | Machias Headwaters | T11 R7 | 1018 | 1/1 | 100 | 2020-01-15 |   |

**Sheet: Forester agreements**

| Forester no. | Lot | Owner no. | In force from | In force to |
|---|---|---|---|---|
| 1071 | L-104 | 1001 | 2022-01-01 |   |
| 1071 | L-107 | 1001 | 2022-01-01 |   |
| 1071 | L-118 | 1002 | 2025-05-12 |   |
| 1071 | L-141 | 1008 | 2024-04-01 |   |
| 1071 | L-126 | 1005 | 2023-01-01 | 2026-07-31 |
| 1072 | L-126 | 1005 | 2026-08-01 |   |
| 1072 | L-174 | 1015 | 2025-10-06 |   |
| 1072 | L-174 | 1016 | 2025-10-06 |   |
| 1072 | L-135 | 1007 | 2024-06-17 | 2026-09-11 |
| 1073 | L-170 | 1014 | 2024-01-01 |   |
| 1073 | L-181 | 1018 | 2024-01-01 |   |

**Sheet: Contracts**

| Contract | Lot | Contractor no. | Authorised volume (MBF) | Start | End |
|---|---|---|---|---|---|
| C-25-088 | L-104 | 1031 | 189 | 2025-11-03 | 2026-12-31 |
| C-25-091 | L-163 | 1032 | 275 | 2025-11-17 | 2026-10-31 |
| C-25-097 | L-170 | 1034 | 300 | 2025-12-01 | 2026-11-30 |
| C-25-102 | L-126 | 1033 | 350 | 2025-12-08 | 2026-09-30 |
| C-26-003 | L-146 | 1033 | 375 | 2026-01-12 | 2026-12-31 |
| C-26-006 | L-107 | 1035 | 275 | 2026-01-19 | 2027-01-18 |
| C-26-011 | L-118 | 1031 | 200 | 2026-04-20 | 2026-12-31 |
| C-26-014 | L-174 | 1004 | 325 | 2026-04-27 | 2026-12-31 |
| C-26-015 | L-141 | 1035 | 200 | 2026-05-04 | 2027-04-30 |
| C-26-017 | L-133 | 1032 | 225 | 2026-05-04 | 2026-11-30 |
| C-26-019 | L-135 | 1032 | 139 | 2026-05-18 | 2026-11-30 |
| C-26-022 | L-158 | 1033 | 225 | 2026-05-26 | 2026-12-31 |
| C-26-024 | L-152 | 1033 | 275 | 2026-06-01 | 2026-12-31 |
| C-26-027 | L-112 | 1031 | 325 | 2026-06-15 | 2027-06-14 |
| C-26-030 | L-121 | 1035 | 225 | 2026-06-22 | 2026-12-31 |
| C-26-033 | L-181 | 1034 | 250 | 2026-07-06 | 2027-03-31 |

**Sheet: Prices**

| Contract | Paid for | Species | Product | \$ per MBF | From | Through | Note |
|---|---|---|---|---|---|---|---|
| C-25-088 | STUMPAGE | BF | SAW | 162.75 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | BF | SAW | 166.75 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | BF | STUD | 115.25 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | BF | STUD | 118.5 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | RS | SAW | 179.25 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | RS | SAW | 191 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | RS | STUD | 122.5 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | RS | STUD | 122 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | WP | PAL | 84.25 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | WP | PAL | 86.75 | 2026-05-01 |   |   |
| C-25-088 | STUMPAGE | WP | SAW | 227 | 2025-11-03 |   |   |
| C-25-088 | STUMPAGE | WP | SAW | 239.25 | 2026-05-01 |   |   |
| C-25-088 | LOGGING | BF | SAW | 168.25 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | BF | STUD | 149.75 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | RS | SAW | 166 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | RS | STUD | 165 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | WP | PAL | 178.5 | 2025-11-03 |   |   |
| C-25-088 | LOGGING | WP | SAW | 190 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | BF | SAW | 77.86 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | BF | SAW | 81.2 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | BF | STUD | 73.9 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | BF | STUD | 76.51 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | RS | SAW | 54.74 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | RS | SAW | 57.02 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | RS | STUD | 60.09 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | RS | STUD | 61.68 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | WP | PAL | 81.7 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | WP | PAL | 85.52 | 2026-07-01 |   |   |
| C-25-088 | TRUCKING | WP | SAW | 80.82 | 2025-11-03 |   |   |
| C-25-088 | TRUCKING | WP | SAW | 84.24 | 2026-07-01 |   |   |
| C-25-091 | STUMPAGE | BF | SAW | 164.25 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | BF | SAW | 164 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | BF | SAW | 175.5 | 2026-08-27 |   |   |
| C-25-091 | STUMPAGE | BF | STUD | 116.25 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | BF | STUD | 112.25 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | BF | STUD | 119.5 | 2026-08-27 |   |   |
| C-25-091 | STUMPAGE | EH | SAW | 68.25 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | EH | SAW | 71.5 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | EH | SAW | 74 | 2026-08-27 |   |   |
| C-25-091 | STUMPAGE | RS | SAW | 180.75 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | RS | SAW | 177.5 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | RS | SAW | 184.5 | 2026-08-27 |   |   |
| C-25-091 | STUMPAGE | RS | STUD | 123.5 | 2025-11-17 |   |   |
| C-25-091 | STUMPAGE | RS | STUD | 122.5 | 2026-05-01 |   |   |
| C-25-091 | STUMPAGE | RS | STUD | 127.75 | 2026-08-27 |   |   |
| C-25-091 | LOGGING | BF | SAW | 177.75 | 2025-11-17 |   |   |
| C-25-091 | LOGGING | BF | STUD | 188.5 | 2025-11-17 |   |   |
| C-25-091 | LOGGING | EH | SAW | 182.25 | 2025-11-17 |   |   |
| C-25-091 | LOGGING | RS | SAW | 189.5 | 2025-11-17 |   |   |
| C-25-091 | LOGGING | RS | STUD | 165.75 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | BF | SAW | 72.13 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | BF | SAW | 75.65 | 2026-07-01 |   |   |
| C-25-091 | TRUCKING | BF | STUD | 55.95 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | BF | STUD | 58.12 | 2026-07-01 |   |   |
| C-25-091 | TRUCKING | EH | SAW | 53.34 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | EH | SAW | 55.3 | 2026-07-01 |   |   |
| C-25-091 | TRUCKING | RS | SAW | 61.8 | 2025-11-17 |   |   |
| C-25-091 | TRUCKING | RS | SAW | 64.77 | 2026-07-01 |   |   |
| C-25-091 | TRUCKING | RS | STUD | 73.14 | 2025-11-17 |   |   |

… (325 more rows in the original file)

## server\_and\_pooler.txt

[Open the file](inputs/server_and_pooler.txt) · text, 2 KB

```
db-bgr-02   production database host for yardticket
collected 2026-09-11 08:42 by mweber

--- host ---
8 vCPU, 32 GB RAM, 600 GB SSD (mirrored), Ubuntu 22.04
other databases on the instance: none
nightly full backup and WAL archiving already in place (infrastructure team)

--- select version() ---
PostgreSQL 16.4 on x86_64-pc-linux-gnu, 64-bit

--- postgresql.conf, lines changed from default ---
listen_addresses = '10.20.4.12'
port = 5432
max_connections = 200
shared_buffers = 8GB
effective_cache_size = 22GB
work_mem = 16MB
maintenance_work_mem = 1GB
random_page_cost = 1.1
wal_level = replica
timezone = 'Etc/UTC'
log_timezone = 'Etc/UTC'
log_min_duration_statement = 500

--- available extensions, contrib package installed ---
btree_gist, citext, pg_stat_statements, pg_trgm, pgcrypto (none created in any database yet)

--- \du ---
 Role name   | Attributes
-------------+------------------------------------------------------------
 office_app  |
 portal_app  |
 postgres    | Superuser, Create role, Create DB, Replication, Bypass RLS
 report_ro   |
 station_app |
 yt_deploy   | Create role, Create DB

--- /etc/pgbouncer/pgbouncer.ini on app-bgr-01 ---
[databases]
yardticket = host=10.20.4.12 port=5432 dbname=yardticket

[pgbouncer]
listen_addr = 10.20.4.21
listen_port = 6432
auth_type = scram-sha-256
auth_file = /etc/pgbouncer/userlist.txt
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 20
reserve_pool_size = 5
server_reset_query = DISCARD ALL
;server_reset_query_always = 0
ignore_startup_parameters = extra_float_digits
server_idle_timeout = 600

; all four application logins come through here, nothing connects direct
```

## sync\_gateway\_2026-08.csv

[Open the file](inputs/sync_gateway_2026-08.csv) · CSV table, 42 KB

| arrived\_at | station | client\_ref | ticket | attempt | body\_sha | app\_version | http\_status | elapsed\_ms |
|---|---|---|---|---|---|---|---|---|
| 2026-08-03T11:08:00-04:00 | DOV-1 | 66a7f14a-92e1-400e-9075-b21621eff788 | DOV-00873 | 1 | a04f0b077d7b | 3.4.1 | 200 | 1110 |
| 2026-08-04T07:20:31-04:00 | MIL-1 | fb97fb65-cd3a-40ce-ac28-bc412410bdc2 | MIL-01233 | 1 | b30ebc4fa82b | 3.4.1 | 200 | 1642 |
| 2026-08-04T11:13:23-04:00 | MIL-1 | 7a5d0d80-55f1-4bf2-a461-2021729f8e74 | MIL-01252 | 1 | 6cd767da8985 | 3.4.1 | 200 | 2336 |
| 2026-08-04T13:40:30-04:00 | MIL-1 | 329f7fb8-8cf6-41ba-942e-a4d580fe2c71 | MIL-01271 | 1 | e538e68f26c3 | 3.4.1 | 200 | 361 |
| 2026-08-04T16:39:54-04:00 | MIL-2 | 3a778929-acb7-4d6b-ab09-88468a6db980 | MIL-01294 | 1 | 1d714ac54dff | 3.4.1 | 200 | 1510 |
| 2026-08-04T19:56:32-04:00 | DOV-1 | f5e83fa1-d3fe-4178-ad2f-9daceb4ec763 | DOV-00885 | 1 | 8c971e94d844 | 3.4.1 | 200 | 1382 |
| 2026-08-04T22:19:05-04:00 | LIN-1 | 7ca09ba4-738e-40ba-b160-cb7848a2578c | LIN-00854 | 1 | adfc207f23d0 | 3.4.1 | 200 | 1172 |
| 2026-08-05T09:23:23-04:00 | LIN-2 | a17287df-c54c-4eae-ae8f-b2a1d1c99c76 | LIN-00898 | 1 | 1690820025ac | 3.4.1 | 200 | 1876 |
| 2026-08-05T10:20:37-04:00 | LIN-1 | 1a1da085-7b9d-45c1-8a11-5f7827b232e2 | LIN-00876 | 1 | f4e06b8412b9 | 3.4.1 | 200 | 369 |
| 2026-08-05T10:56:49-04:00 | ASH-1 | b95ededd-2f46-4f75-a1dc-38d81a635961 | ASH-00774 | 1 | c2709b437146 | 3.4.1 | 200 | 1301 |
| 2026-08-05T15:29:59-04:00 | LIN-1 | b3b7db5a-c1dd-4619-b177-8392f7d037c8 | LIN-00919 | 1 | d8257a125eb3 | 3.4.1 | 200 | 1144 |
| 2026-08-05T18:19:07-04:00 | ASH-1 | 216d16f6-6d6d-4fb9-975d-b504c749aa86 | ASH-00794 | 1 | 18e1f455d19e | 3.4.1 | 200 | 1715 |
| 2026-08-05T19:31:16-04:00 | DOV-1 | 8854e504-ac2b-4831-864d-6369560309d5 | DOV-00897 | 1 | 9ff5848e355d | 3.4.1 | 200 | 809 |
| 2026-08-05T20:10:11-04:00 | MIL-1 | a9ed6c70-0abf-4c7b-a5df-a5774738c244 | MIL-01311 | 1 | 6b373ee4b1b0 | 3.4.1 | 200 | 1496 |
| 2026-08-06T10:48:45-04:00 | DOV-1 | 604020c9-f0ec-4321-8d76-e01261506eaf | DOV-00907 | 1 | 80bfe28fac48 | 3.4.1 | 200 | 2361 |
| 2026-08-06T17:30:41-04:00 | LIN-2 | 04d414a7-1de7-40b7-9398-17f588685c05 | LIN-00934 | 1 | 778b78c12cb2 | 3.4.1 | 200 | 1272 |
| 2026-08-06T20:22:12-04:00 | LIN-1 | 9cc7c112-ea13-4c83-ba0b-4491ae21d51b | LIN-00948 | 1 | ab1224def40d | 3.4.1 | - |   |
| 2026-08-06T20:22:22-04:00 | LIN-1 | 9cc7c112-ea13-4c83-ba0b-4491ae21d51b | LIN-00948 | 2 | ae14a72a8276 | 3.4.1 | 499 | 11679 |
| 2026-08-06T20:22:32-04:00 | LIN-1 | 9cc7c112-ea13-4c83-ba0b-4491ae21d51b | LIN-00948 | 3 | 861df5811290 | 3.4.1 | 200 | 392 |
| 2026-08-07T09:21:21-04:00 | LIN-1 | 3e76ef9f-a0ed-419f-8145-977aad9f1b4b | LIN-00972 | 1 | 9ce2a0b57ff6 | 3.4.1 | 200 | 300 |
| 2026-08-07T15:24:25-04:00 | DOV-1 | 804f9e85-2f1a-4ec0-a097-3ab9fc3da819 | DOV-00933 | 1 | 79ca8b880387 | 3.4.1 | 200 | 1500 |
| 2026-08-07T16:40:17-04:00 | MIL-2 | e8061df0-008c-46b6-8183-1ebf6b9ed3d8 | MIL-01321 | 1 | caa7b5a6af97 | 3.4.1 | 200 | 1679 |
| 2026-08-07T20:49:25-04:00 | LIN-2 | 787b8a80-84aa-400a-8567-0ecb449aec53 | LIN-00993 | 1 | 34607c37a241 | 3.4.1 | 499 | 11788 |
| 2026-08-07T20:49:35-04:00 | LIN-2 | 787b8a80-84aa-400a-8567-0ecb449aec53 | LIN-00993 | 2 | 6aa9dfcb5e3b | 3.4.1 | 200 | 1503 |
| 2026-08-08T15:50:34-04:00 | DOV-1 | fee15faa-1688-44b3-8706-7074ceab2bad | DOV-00972 | 1 | cfeadf3f8136 | 3.4.1 | - |   |
| 2026-08-08T15:50:44-04:00 | DOV-1 | fee15faa-1688-44b3-8706-7074ceab2bad | DOV-00972 | 2 | b3ee8f1bec29 | 3.4.1 | 200 | 254 |
| 2026-08-08T23:16:43-04:00 | DOV-1 | 6081139a-b4fe-4f72-8c0c-593ebff2bcf2 | DOV-00915 | 1 | c389503dac74 | 3.4.1 | 200 | 1824 |
| 2026-08-09T18:45:29-04:00 | DOV-1 | a7c393c6-4afe-4e25-96f0-fbea33819812 | DOV-00957 | 1 | 2717fad4c64e | 3.4.1 | 200 | 951 |
| 2026-08-10T10:21:01-04:00 | MIL-2 | 0e696d7d-ff1a-4d09-9273-4555f30473d1 | MIL-01339 | 1 | b0e5f7520536 | 3.4.1 | 200 | 1362 |
| 2026-08-10T12:50:32-04:00 | LIN-1 | e4f05397-d2c8-4cdb-9522-ad7cf3e7fbcc | LIN-01009 | 1 | c003c8fd39f4 | 3.4.1 | 200 | 1423 |
| 2026-08-11T10:05:20-04:00 | LIN-1 | ab765039-f9f6-4b90-94e7-ef4c40be4686 | LIN-01032 | 1 | 88539ea81775 | 3.4.1 | - |   |
| 2026-08-11T10:05:30-04:00 | LIN-1 | ab765039-f9f6-4b90-94e7-ef4c40be4686 | LIN-01032 | 2 | 110413bf9f5a | 3.4.1 | 499 | 14348 |
| 2026-08-11T10:05:40-04:00 | LIN-1 | ab765039-f9f6-4b90-94e7-ef4c40be4686 | LIN-01032 | 3 | c34df5017818 | 3.4.1 | - |   |
| 2026-08-11T10:05:50-04:00 | LIN-1 | ab765039-f9f6-4b90-94e7-ef4c40be4686 | LIN-01032 | 4 | 4023fd9e34d7 | 3.4.1 | 200 | 1280 |
| 2026-08-11T12:10:37-04:00 | LIN-2 | 4edaad29-c904-4cf9-a3ed-dd17bd6a4bd2 | LIN-01039 | 1 | a9d45a442670 | 3.4.1 | 200 | 626 |
| 2026-08-12T03:41:33-04:00 | MIL-1 | 7f9e5b5f-a3a1-402e-afac-ca2162b760a5 | MIL-01354 | 1 | d2e73f1ea3a5 | 3.4.1 | 200 | 248 |
| 2026-08-12T08:09:36-04:00 | ASH-1 | a65ad58a-cb0e-4295-85b0-9ac53989a453 | ASH-00803 | 1 | 9dbc859bad45 | 3.4.1 | 200 | 1735 |
| 2026-08-12T10:22:56-04:00 | MIL-2 | f4e84f39-9d28-4d95-8439-a3cdf9c9f916 | MIL-01377 | 1 | b33f73ce060b | 3.4.1 | 200 | 1532 |
| 2026-08-12T12:03:12-04:00 | ASH-1 | b2eac22a-b1ef-4baa-9cfa-2daadeccc167 | ASH-00832 | 1 | a6cff6de18c7 | 3.4.1 | 200 | 1389 |
| 2026-08-12T18:29:40-04:00 | LIN-1 | 7d224ad9-6d7b-4e1d-b34b-0d56d29b6333 | LIN-01050 | 1 | 947db8c757f1 | 3.4.1 | 200 | 1838 |
| 2026-08-13T07:50:12-04:00 | MIL-2 | 8f532c1c-bda7-47f5-ab33-816d3380cc77 | MIL-01389 | 1 | 50ab4ae78370 | 3.4.1 | 200 | 2199 |
| 2026-08-13T09:02:41-04:00 | LIN-1 | db0c6409-26be-4fb6-bb96-03188817e048 | LIN-01068 | 1 | 384ecfb63756 | 3.4.1 | 200 | 726 |
| 2026-08-13T12:08:03-04:00 | LIN-1 | e867bfdb-fabc-4763-88d3-3c3e26414fe9 | LIN-01106 | 1 | a77ab7e57167 | 3.4.1 | 200 | 2145 |
| 2026-08-13T14:12:22-04:00 | ASH-1 | d9ff5011-890e-4031-b9b2-09c94de64ddb | ASH-00843 | 1 | 455f26fa313d | 3.4.1 | 200 | 719 |
| 2026-08-13T15:39:51-04:00 | ASH-1 | 28c53b28-741b-4ead-bc1d-fa6c935592f9 | ASH-00814 | 1 | 20e9b757de39 | 3.4.1 | 200 | 2105 |
| 2026-08-13T15:43:13-04:00 | DOV-1 | d072c52b-ac4d-434f-bb01-2c54ad31a5c1 | DOV-00987 | 1 | b52bd1494ec6 | 3.4.1 | 200 | 616 |
| 2026-08-14T09:34:49-04:00 | MIL-2 | 89bb6b70-8266-46ad-950e-1a90a6d98873 | MIL-01412 | 1 | 87ea0798f1d3 | 3.4.1 | - |   |
| 2026-08-14T09:34:59-04:00 | MIL-2 | 89bb6b70-8266-46ad-950e-1a90a6d98873 | MIL-01412 | 2 | acf2deccd011 | 3.4.1 | 200 | 1255 |
| 2026-08-14T09:37:35-04:00 | MIL-2 | c039ec61-7ed5-4417-9304-ddfd06acf66c | MIL-01432 | 1 | 2c3dc8b5c9d0 | 3.4.1 | - |   |
| 2026-08-14T09:37:45-04:00 | MIL-2 | c039ec61-7ed5-4417-9304-ddfd06acf66c | MIL-01432 | 2 | 5a87964da6b1 | 3.4.1 | 200 | 2293 |
| 2026-08-14T09:44:32-04:00 | MIL-1 | 262181a4-a301-4294-9c61-4334a1409fad | MIL-01447 | 1 | 6d95b4f0a4e9 | 3.4.1 | 200 | 1360 |
| 2026-08-14T10:15:00-04:00 | MIL-2 | 6f752462-11db-44ca-9330-8959c4796170 | MIL-01461 | 1 | ca7227e044de | 3.4.1 | 200 | 1072 |
| 2026-08-14T10:18:16-04:00 | DOV-1 | a9ab236d-786f-40ec-9686-23e261a916ac | DOV-01000 | 1 | 33eaf07be621 | 3.4.1 | - |   |
| 2026-08-14T10:18:26-04:00 | DOV-1 | a9ab236d-786f-40ec-9686-23e261a916ac | DOV-01000 | 2 | 4a74e9c1d9f1 | 3.4.1 | - |   |
| 2026-08-14T10:18:36-04:00 | DOV-1 | a9ab236d-786f-40ec-9686-23e261a916ac | DOV-01000 | 3 | eab0aec9865c | 3.4.1 | - |   |
| 2026-08-14T10:18:46-04:00 | DOV-1 | a9ab236d-786f-40ec-9686-23e261a916ac | DOV-01000 | 4 | 33e3e3720a3d | 3.4.1 | 200 | 450 |
| 2026-08-14T11:15:05-04:00 | MIL-1 | 07c02729-2191-4975-9abf-e4cbc2834ec0 | MIL-01479 | 1 | 4e0cd947032b | 3.4.1 | - |   |
| 2026-08-14T11:15:15-04:00 | MIL-1 | 07c02729-2191-4975-9abf-e4cbc2834ec0 | MIL-01479 | 2 | 7ab692f88ece | 3.4.1 | 200 | 1385 |
| 2026-08-14T14:50:17-04:00 | LIN-1 | ed4b436f-0e11-4104-9319-5f5b227596b3 | LIN-01133 | 1 | d5e5e6fda302 | 3.4.1 | 200 | 302 |

… (333 more rows in the original file)

## ticket\_lines.csv

[Open the file](inputs/ticket_lines.csv) · CSV table, 2.2 MB

| client\_ref | log\_no | species | product | length\_ft | dia\_in | gross\_bf | defect\_bf | net\_bf |
|---|---|---|---|---|---|---|---|---|
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 1 | BF | SAW | 12 | 12 | 70 | 0 | 70 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 2 | BF | SAW | 16 | 16 | 180 | 0 | 180 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 3 | RS | SAW | 12 | 16 | 130 | 0 | 130 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 4 | RS | SAW | 8 | 16 | 85 | 0 | 85 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 5 | BF | SAW | 16 | 16 | 180 | 10 | 170 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 6 | BF | SAW | 12 | 15 | 115 | 15 | 100 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 7 | RS | SAW | 12 | 11 | 55 | 10 | 45 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 8 | RS | SAW | 16 | 15 | 155 | 0 | 155 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 9 | RS | SAW | 8 | 10 | 30 | 0 | 30 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 10 | RS | SAW | 12 | 17 | 150 | 5 | 145 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 11 | BF | SAW | 8 | 12 | 45 | 0 | 45 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 12 | RS | SAW | 12 | 13 | 85 | 0 | 85 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 13 | BF | SAW | 16 | 10 | 65 | 0 | 65 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 14 | RS | STUD | 16 | 6 | 20 | 0 | 20 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 15 | BF | SAW | 16 | 9 | 50 | 0 | 50 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 16 | RS | SAW | 12 | 14 | 100 | 0 | 100 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 17 | BF | STUD | 8 | 7 | 10 | 0 | 10 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 18 | RS | SAW | 16 | 15 | 155 | 0 | 155 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 19 | BF | SAW | 12 | 16 | 130 | 15 | 115 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 20 | BF | SAW | 16 | 9 | 50 | 15 | 35 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 21 | BF | SAW | 12 | 14 | 100 | 0 | 100 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 22 | RS | SAW | 12 | 17 | 150 | 15 | 135 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 23 | BF | STUD | 12 | 6 | 15 | 0 | 15 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 24 | BF | SAW | 16 | 17 | 205 | 0 | 205 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 25 | BF | SAW | 16 | 9 | 50 | 0 | 50 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 26 | RS | STUD | 8 | 7 | 10 | 0 | 10 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 27 | RS | STUD | 12 | 9 | 35 | 0 | 35 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 28 | BF | STUD | 12 | 6 | 15 | 0 | 15 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 29 | RS | SAW | 16 | 13 | 115 | 0 | 115 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 30 | RS | SAW | 16 | 13 | 115 | 10 | 105 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 31 | BF | SAW | 12 | 13 | 85 | 0 | 85 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 32 | RS | STUD | 16 | 8 | 40 | 15 | 25 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 33 | BF | SAW | 16 | 10 | 65 | 0 | 65 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 34 | RS | SAW | 8 | 15 | 75 | 0 | 75 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 35 | BF | SAW | 12 | 16 | 130 | 0 | 130 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 36 | BF | SAW | 12 | 9 | 35 | 0 | 35 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 37 | RS | SAW | 8 | 12 | 45 | 5 | 40 |
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 38 | RS | SAW | 8 | 11 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 1 | RS | SAW | 16 | 10 | 65 | 0 | 65 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 2 | RS | SAW | 8 | 16 | 85 | 10 | 75 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 3 | EH | SAW | 12 | 12 | 70 | 0 | 70 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 4 | RS | SAW | 12 | 16 | 130 | 15 | 115 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 5 | EH | SAW | 16 | 17 | 205 | 15 | 190 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 6 | RS | SAW | 16 | 16 | 180 | 10 | 170 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 7 | RS | SAW | 12 | 16 | 130 | 5 | 125 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 8 | EH | SAW | 8 | 11 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 9 | RS | SAW | 16 | 9 | 50 | 15 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 10 | RS | SAW | 8 | 10 | 30 | 0 | 30 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 11 | EH | SAW | 16 | 13 | 115 | 15 | 100 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 12 | EH | SAW | 16 | 11 | 80 | 15 | 65 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 13 | RS | SAW | 16 | 10 | 65 | 0 | 65 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 14 | RS | SAW | 8 | 11 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 15 | EH | SAW | 12 | 10 | 45 | 0 | 45 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 16 | EH | SAW | 8 | 11 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 17 | EH | SAW | 16 | 9 | 50 | 15 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 18 | RS | SAW | 12 | 9 | 35 | 0 | 35 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 19 | EH | SAW | 16 | 17 | 205 | 0 | 205 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 20 | RS | SAW | 12 | 12 | 70 | 15 | 55 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 21 | EH | SAW | 8 | 11 | 35 | 0 | 35 |

… (37,328 more rows in the original file)

## tickets.csv

[Open the file](inputs/tickets.csv) · CSV table, 88 KB

| client\_ref | received\_at | yard | ticket\_no | scaled\_at | station | scaler | contract\_no | trucker\_no | log\_count | paper\_week |
|---|---|---|---|---|---|---|---|---|---|---|
| 70df4085-7d9a-4e39-a57d-a41b75385505 | 2026-02-02T10:45:18-05:00 | ASH | 01914 | 2026-02-02T10:41:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 38 | 2026-02-07 |
| 4db443d8-9d70-4bd1-ac89-f438d7ba0a7e | 2026-02-02T14:11:05-05:00 | LIN | 01119 | 2026-02-02T13:49:00-05:00 | LIN-2 | SC-15 | C-26-006 | 1052 | 69 | 2026-02-07 |
| 363da6fb-ae23-4eba-a5d8-efc7921ac66a | 2026-02-02T14:29:29-05:00 | LIN | 01171 | 2026-02-02T14:13:00-05:00 | LIN-1 | SC-15 | C-26-006 | 1052 | 62 | 2026-02-07 |
| d46b911c-43de-4732-b1af-5b3ff468d3b8 | 2026-02-03T08:12:51-05:00 | MIL | 01491 | 2026-02-03T08:08:00-05:00 | MIL-2 | SC-12 | C-25-088 | 1051 | 54 | 2026-02-07 |
| e057f536-5f98-4dd6-88dd-011459dc0dd7 | 2026-02-03T09:32:23-05:00 | MIL | 01568 | 2026-02-03T09:26:00-05:00 | MIL-2 | SC-07 | C-26-006 | 1054 | 63 | 2026-02-07 |
| 3a94981a-f3cf-494f-9e4e-3665f0e95746 | 2026-02-03T10:00:30-05:00 | LIN | 01223 | 2026-02-03T09:42:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1032 | 40 | 2026-02-07 |
| d8d887bd-4e02-42cd-be99-45220a26b391 | 2026-02-03T12:25:31-05:00 | DOV | 01001 | 2026-02-03T12:15:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 50 | 2026-02-07 |
| c332d82a-7c8c-4b6b-afd5-2f7e5f9a33bb | 2026-02-03T13:37:25-05:00 | LIN | 01275 | 2026-02-03T13:19:00-05:00 | LIN-1 | SC-03 | C-25-091 | 1054 | 39 | 2026-02-07 |
| 784a951b-69ff-4f8f-a78c-b80a7609ef25 | 2026-02-03T19:43:24-05:00 | LIN | 01328 | 2026-02-03T19:25:00-05:00 | LIN-2 | SC-15 | C-25-091 | 1032 | 73 | 2026-02-07 |
| 459a76aa-20f2-4c54-8a2f-0a5c82f540ac | 2026-02-04T08:16:34-05:00 | LIN | 01415 | 2026-02-04T08:02:00-05:00 | LIN-2 | SC-15 | C-25-091 | 1054 | 44 | 2026-02-07 |
| d7cc5506-91cc-4644-8e80-875e1403834f | 2026-02-04T13:09:29-05:00 | DOV | 01050 | 2026-02-04T13:04:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1033 | 46 | 2026-02-07 |
| c1f3493d-68d7-4381-a3bd-d1fe8fd72b1d | 2026-02-05T09:15:37-05:00 | ASH | 01937 | 2026-02-04T08:55:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 50 | 2026-02-07 |
| c569ba84-9ae8-4b7a-9888-c2d2e4945aec | 2026-02-05T09:20:39-05:00 | MIL | 01643 | 2026-02-05T09:03:00-05:00 | MIL-2 | SC-07 | C-25-088 | 1051 | 56 | 2026-02-07 |
| 77d36d8a-89f9-4112-a7ed-8d70f2f9354c | 2026-02-06T12:06:31-05:00 | DOV | 01096 | 2026-02-06T11:51:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1033 | 69 | 2026-02-07 |
| 6138a429-0b7c-4bbc-b126-fc6d03dc9e9a | 2026-02-06T12:26:09-05:00 | ASH | 01952 | 2026-02-04T16:00:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 64 | 2026-02-07 |
| ce6d0ab9-6b6a-4974-b2f6-68cb015c24a3 | 2026-02-07T07:52:50-05:00 | MIL | 01720 | 2026-02-07T07:45:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1052 | 45 | 2026-02-07 |
| f3a1470c-d351-4ad3-bfa3-69f1b3830a1b | 2026-02-07T12:25:19-05:00 | DOV | 01186 | 2026-02-07T12:09:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 48 | 2026-02-07 |
| 86b02bd8-52c6-492d-b5b0-62df6760a231 | 2026-02-07T17:56:26-05:00 | DOV | 01142 | 2026-02-06T15:00:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 66 | 2026-02-07 |
| ddef2c67-0fb0-47fd-a622-553f31ffee7e | 2026-02-09T14:00:45-05:00 | MIL | 01826 | 2026-02-09T13:45:00-05:00 | MIL-1 | SC-07 | C-25-088 | 1051 | 63 | 2026-02-14 |
| f4839674-e119-4c05-a102-0cf867b562da | 2026-02-09T15:38:40-05:00 | DOV | 01231 | 2026-02-09T15:27:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 63 | 2026-02-14 |
| fe359112-5518-4ba2-adab-0d9689f74248 | 2026-02-10T11:28:31-05:00 | MIL | 01877 | 2026-02-10T11:10:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1052 | 53 | 2026-02-14 |
| 413bd22c-890b-41f2-b3ea-c5195c71da74 | 2026-02-10T12:33:54-05:00 | LIN | 01432 | 2026-02-10T12:23:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 45 | 2026-02-14 |
| 6e5d7d13-8dbf-4ae1-b18d-57d80096a8e4 | 2026-02-10T19:25:39-05:00 | ASH | 01976 | 2026-02-10T19:02:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 69 | 2026-02-14 |
| 74629e1f-54d9-4dd0-95d0-26e459e1257e | 2026-02-11T06:53:39-05:00 | DOV | 01280 | 2026-02-11T06:41:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 48 | 2026-02-14 |
| 550b051d-663a-41f2-81f6-dd4c8bdcc0ee | 2026-02-11T14:53:34-05:00 | LIN | 01482 | 2026-02-11T14:40:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 46 | 2026-02-14 |
| bda2ea21-df37-495e-b1ba-adc731ffb018 | 2026-02-12T07:29:01-05:00 | LIN | 01535 | 2026-02-12T07:22:00-05:00 | LIN-1 | SC-03 | C-26-006 | 1052 | 49 | 2026-02-14 |
| 222ffcc1-c2e9-4973-9c19-959db5a6691f | 2026-02-12T08:38:13-05:00 | DOV | 01328 | 2026-02-12T08:27:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 69 | 2026-02-14 |
| 61c11edc-5799-4003-baf8-ee8ab4b9e822 | 2026-02-12T15:54:44-05:00 | LIN | 01590 | 2026-02-12T15:46:00-05:00 | LIN-2 | SC-15 | C-25-091 | 1032 | 55 | 2026-02-14 |
| 4113491c-d18e-41d7-811e-f094ca409512 | 2026-02-13T08:54:27-05:00 | MIL | 01950 | 2026-02-13T08:50:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1051 | 63 | 2026-02-14 |
| 7a1f986e-88ae-4124-b886-28cf112b1d61 | 2026-02-13T15:38:11-05:00 | LIN | 01640 | 2026-02-13T15:33:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 59 | 2026-02-14 |
| 917b8f1f-bfa4-45d3-84fb-456550631f42 | 2026-02-16T13:36:00-05:00 | MIL | 02029 | 2026-02-16T13:25:00-05:00 | MIL-1 | SC-07 | C-25-088 | 1052 | 61 | 2026-02-21 |
| db82227b-9458-4380-855c-cb5abbf503f6 | 2026-02-16T15:50:21-05:00 | MIL | 02074 | 2026-02-16T15:31:00-05:00 | MIL-1 | SC-07 | C-25-088 | 1052 | 48 | 2026-02-21 |
| 63d822be-901e-4366-b90e-c8ef31e4a2a3 | 2026-02-17T08:47:00-05:00 | DOV | 01378 | 2026-02-17T08:24:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 49 | 2026-02-21 |
| ad676dac-ba57-4879-805a-b3acf76cea4f | 2026-02-17T20:55:16-05:00 | ASH | 02013 | 2026-02-17T20:33:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 65 | 2026-02-21 |
| a03d7fac-dca0-4872-a0da-180eac9f112a | 2026-02-18T17:53:18-05:00 | MIL | 02184 | 2026-02-18T17:38:00-05:00 | MIL-2 | SC-07 | C-25-088 | 1052 | 64 | 2026-02-21 |
| c8c8c109-2886-4d96-9df5-27ba17513972 | 2026-02-19T03:45:19-05:00 | DOV | 01420 | 2026-02-18T11:31:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1033 | 59 | 2026-02-21 |
| 0d28c826-b22f-41f8-8140-3564e7b8197c | 2026-02-19T09:25:43-05:00 | LIN | 01644 | 2026-02-19T09:12:00-05:00 | LIN-2 | SC-03 | C-26-006 | 1054 | 61 | 2026-02-21 |
| dd7248cd-c3f0-4b20-97b2-0fd85d31919b | 2026-02-20T07:14:28-05:00 | MIL | 02263 | 2026-02-20T07:00:00-05:00 | MIL-2 | SC-12 | C-25-088 | 1052 | 50 | 2026-02-21 |
| c9f924bd-bf95-4cce-a6fc-c533200f233c | 2026-02-20T14:05:02-05:00 | ASH | 02044 | 2026-02-19T11:46:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 69 | 2026-02-21 |
| 2e7b51ef-4846-48b0-a0bd-c203c3d794c1 | 2026-02-20T14:44:21-05:00 | DOV | 01466 | 2026-02-18T12:56:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 64 | 2026-02-21 |
| 144a892f-f0a5-4cd6-98b2-076617dfa1a5 | 2026-02-20T20:09:14-05:00 | DOV | 01512 | 2026-02-20T19:55:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1054 | 53 | 2026-02-21 |
| 39bbf81c-edd5-463e-865e-993ae86c4f13 | 2026-02-21T10:41:58-05:00 | DOV | 01556 | 2026-02-21T10:29:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 73 | 2026-02-21 |
| 5965f062-b459-4314-8498-16f7ed5e18e3 | 2026-02-23T10:49:38-05:00 | LIN | 01745 | 2026-02-23T10:24:00-05:00 | LIN-2 | SC-15 | C-25-091 | 1054 | 38 | 2026-02-28 |
| 76992cd4-10be-48a7-bf43-c6aeb7691080 | 2026-02-23T11:38:28-05:00 | MIL | 02339 | 2026-02-23T11:27:00-05:00 | MIL-1 | SC-07 | C-26-006 | 1052 | 40 | 2026-02-28 |
| ae5cabd0-718b-4f7c-bf3e-dba671632064 | 2026-02-23T14:22:11-05:00 | LIN | 01800 | 2026-02-23T14:15:00-05:00 | LIN-2 | SC-15 | C-26-006 | 1054 | 62 | 2026-02-28 |
| bb9433b7-1e33-4b19-b9e9-031a05c5f255 | 2026-02-24T15:18:58-05:00 | MIL | 02342 | 2026-02-24T14:58:00-05:00 | MIL-2 | SC-12 | C-25-088 | 1051 | 73 | 2026-02-28 |
| 43ed427b-7404-45de-a826-4051b7ae1ac0 | 2026-02-25T01:38:33-05:00 | DOV | 01605 | 2026-02-23T11:58:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 70 | 2026-02-28 |
| bf4b1344-c0dc-4118-a8c8-82632ea5b0fa | 2026-02-25T08:10:41-05:00 | MIL | 02492 | 2026-02-25T08:03:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1051 | 72 | 2026-02-28 |
| ab7d9c20-f918-400d-8464-b2332475e5de | 2026-02-25T08:32:31-05:00 | MIL | 02568 | 2026-02-25T08:11:00-05:00 | MIL-2 | SC-07 | C-26-006 | 1054 | 66 | 2026-02-28 |
| da1a9f0c-4a08-4e17-b4ef-0a78f69997fb | 2026-02-25T10:10:53-05:00 | LIN | 01851 | 2026-02-25T09:54:00-05:00 | LIN-1 | SC-03 | C-25-091 | 1032 | 56 | 2026-02-28 |
| cc98c621-21a7-45a8-bdd3-54b66fc305ce | 2026-02-25T11:37:42-05:00 | LIN | 01900 | 2026-02-25T11:18:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1032 | 42 | 2026-02-28 |
| e535f6aa-d3c5-46b1-b539-1e9d82a6fef1 | 2026-02-25T12:25:20-05:00 | ASH | 02071 | 2026-02-24T11:57:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 61 | 2026-02-28 |
| 7dba346a-9b98-48cf-8b84-0b415703c818 | 2026-02-25T13:41:05-05:00 | LIN | 01955 | 2026-02-25T13:30:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 40 | 2026-02-28 |
| 2218b7f4-fc50-4d30-acb4-aa612fcb53d8 | 2026-02-25T15:05:22-05:00 | DOV | 01695 | 2026-02-25T14:48:00-05:00 | DOV-1 | SC-09 | C-26-003 | 1033 | 61 | 2026-02-28 |
| 0bc34e15-34e3-4f8e-bd90-aa42e15c9af5 | 2026-02-26T15:18:30-05:00 | MIL | 02648 | 2026-02-26T14:55:00-05:00 | MIL-1 | SC-12 | C-26-006 | 1054 | 39 | 2026-02-28 |
| 48e21082-2f3c-4a89-b521-cea911eb36da | 2026-02-27T05:15:32-05:00 | ASH | 02099 | 2026-02-25T07:39:00-05:00 | ASH-1 | SC-18 | C-25-097 | 1053 | 72 | 2026-02-28 |
| 22410c63-1feb-47e0-9384-bd4fc4df16c1 | 2026-02-27T07:04:42-05:00 | DOV | 01649 | 2026-02-25T10:05:00-05:00 | DOV-1 | SC-09 | C-25-102 | 1033 | 53 | 2026-02-28 |
| 532047c4-1f10-41a8-8f30-2275f3a3dd5d | 2026-02-27T08:06:00-05:00 | LIN | 02052 | 2026-02-27T07:49:00-05:00 | LIN-2 | SC-03 | C-25-091 | 1054 | 73 | 2026-02-28 |
| 3ebe3a02-f290-4453-8505-7467c272c791 | 2026-02-27T08:22:16-05:00 | MIL | 02767 | 2026-02-27T07:58:00-05:00 | MIL-1 | SC-12 | C-25-088 | 1052 | 69 | 2026-02-28 |

… (601 more rows in the original file)

## workload\_and\_volumes.xlsx

[Open the file](inputs/workload_and_volumes.xlsx) · Excel workbook, 8 KB

**Sheet: Volumes**

| What | Today (all yards, old system) | Expected | Notes |
|---|---|---|---|
| Loads scaled per year | 72000 | +4% a year | Pilot is 16 contracts only. All yards move over 10/5. |
| Logs per load | 62 | same | Range 20 to 110 |
| Loads on the busiest day | 610 | 700 | Late January, frozen roads |
| Contracts open at once | 410 | 450 |   |
| Parties with a portal login | 1480 | 2,500 | Owners, contractors, truckers, 14 forester firms |
| Share of loads, largest single owner | 22% | same | Passadumkeag Heritage Timberlands |
| Share of loads, largest forester firm | 11% | same | Penquis Ridge, about 290 owner/lot agreements once all yards are in |
| Typical small woodlot owner | 20 to 40 loads, all in one season, often years ago | same | About 900 of them |
| Weekly close, statements | 310 | 350 |   |
| Portal sessions, Monday 7 to 9 am | 340 | 600 | Statements go up Monday morning |
| Keep online | 7 years |   | See requirements, section 7 |

**Sheet: Statements (pilot)**

| Caller | Statement | Calls, busiest day | Mean ms | Rows |
|---|---|---|---|---|
| portal\_app | SELECT \* FROM portal.my\_tickets ORDER BY scaled\_at DESC LIMIT 50 | 6120 | 38 | 50 |
| portal\_app | SELECT \* FROM portal.my\_tickets WHERE scaled\_at &gt;= \$1 AND scaled\_at &lt; \$2 ORDER BY scaled\_at DESC LIMIT 50 | 1480 | 41 | 50 |
| portal\_app | SELECT \* FROM portal.my\_statement\_lines WHERE week\_ending = \$1 ORDER BY ticket\_id | 4350 | 22 | 64 |
| portal\_app | SELECT \* FROM portal.my\_lot\_volume WHERE season = \$1 | 2240 | 510 | 9 |
| portal\_app | SELECT yt.set\_viewer(\$1) | 14190 | 0.1 | 1 |
| station\_app | SELECT yt.post\_ticket(\$1) | 214 | 96 | 1 |
| office\_app | SELECT \* FROM office.waiting\_tickets ORDER BY scaled\_at | 160 | 74 | 30 |
| office\_app | SELECT yt.close\_week(\$1, \$2) | 1 | 8800 | 1 |
| report\_ro | volume by yard, species and month (Power BI refresh) | 12 | 2900 | 400 |

**Sheet: Targets**

| What | Target, measured in the database | At what volume |
|---|---|---|
| my\_tickets, newest 50, any viewer | 300 ms or better | Seven years of loads on file. Any viewer means the largest owner, the largest forester and an owner with 30 old loads. |
| post\_ticket, one load | 1 second or better | Two yards reconnecting at once, about 120 tickets in 3 minutes |
| close\_week | 2 minutes or better | 350 statements. Posting carries on while it runs. |
| my\_lot\_volume, one season | 1 second or better | Seven years of loads on file |

## yardticket\_db\_requirements\_v1.3.docx

[Open the file](inputs/yardticket_db_requirements_v1.3.docx) · Word document, 39 KB

#### YardTicket production database: what the business needs

Sunkhaze Wood Marketing Cooperative, Bangor, Maine. Version 1.3, September 10, 2026. Written up by Tunde Jones from sessions with each department between August 12 and September 3. Section owners have read their own sections only.

| Section                       | Owner                            |
|-------------------------------|----------------------------------|
| 3 Scale tickets               | Brandon Arnold, yard operations  |
| 4 Contracts and volume        | Ann Stephens, landowner services |
| 5 Prices and the weekly close | Winona Taylor, controller        |
| 6 Portal                      | Randy Tanaka, member services    |
| 7 Records and audit           | Margaret Morris, compliance      |

##### 1. Background

The co-op sells wood for about 1,200 landowners through four concentration yards: Milford (MIL), Lincoln (LIN), Dover-Foxcroft (DOV) and Ashland (ASH). YardTicket replaces the old scale program and the spreadsheet settlement. A pilot on sixteen contracts has been collecting tickets since February 2, 2026, while Accounting kept paying from paper. All yards move over on Monday, October 5. The application is written. It has been running against a throwaway pilot database that will not be kept.

Pulpwood and biomass are bought by weight in a separate system and are out of scope. Everything here is measured in board feet, International 1/4-inch rule.

##### 2. How a load becomes a payment

A truck arrives with one load, cut on one contract. A licensed scaler measures every log, deducts defect and writes a ticket. Each Saturday night ends a settlement week. Accounting closes the week the following Monday, and each party owed money gets one statement covering everything they are owed. A load can pay three kinds of party: the lot's owners (STUMPAGE), the logging contractor (LOGGING) and the trucker (TRUCKING). One company can be more than one of these, sometimes on the same load, and still gets one statement.

##### 3. Scale tickets

The ticket is printed in the scale house and the driver leaves with a copy. Once it is printed and the load is on the ground, that ticket is the record of what came in. The truck is empty and gone by the time the office sees it.

- Tickets come from numbered books. Each yard has its own run of five-digit numbers, shared by all the stations in that yard.

- There are two scaling seasons. Winter books run November 1 to April 30 and summer books run May 1 to October 31. Both start again from 00001. We write the seasons W26 (winter ending April 2026) and S26.

- The season goes by the date the load was scaled, not when the ticket reached the office.

- The scale houses lose their connection often, Ashland and Dover worst. Stations keep scaling and send when they are back, sometimes two days later.

- When a tablet is re-imaged its queue is rebuilt from the printed tickets and sent again. This happened at Lincoln on August 25 and at Milford on August 28. The station software gives a rebuilt ticket a new client_ref.

- A printed ticket is never changed. If it is wrong, it is voided with a reason and a new ticket is written on the next number in the book. A voided number is never used again.

- If the office ever receives a second version of a ticket that does not match the first, the first stands until somebody has looked at the paper. We need to be able to see both.

##### 4. Contracts and volume

Every contract has an authorised volume in net MBF. It is the most the owner has agreed to sell, so it matters. Volume is used up in the order tickets reach the office, whatever their scale date, and every ticket on the contract counts until it is voided. The load that takes a contract past its authorised volume, and every load after it, cannot be paid until an amendment is signed. Loads before that are paid as usual.

Amendments are phase 2. Until then Landowner Services will send each one to Tunde, who will release the loads by hand.

Wood sometimes starts moving before the paperwork for a new contract has been keyed. It is not common, but it happens every month.

Ownership changes hands in the middle of contracts. Stumpage on a load belongs to whoever owned the lot on the day it was scaled.

##### 5. Prices and the weekly close

Prices are per contract, per kind of payment, per species and product. The price is the one in force on the day the load was scaled. A new price line takes over from its From date. Accounting does not go back to fill in Through on the old line, so most are blank.

All dates that affect money (scale day, price day, settlement week, season) are Bangor dates.

The arithmetic, as Accounting does it by hand:

- For each ticket, add up the net board feet by species and product.

- For each of the three kinds of payment, multiply by the price per MBF and round to the cent, half a cent up. That is one amount per ticket, species, product and kind of payment.

- Split each stumpage amount among the lot's owners by deed interest. Work each owner's piece down to the whole cent. Whatever cents are left all go to the largest interest. If the largest is tied, they go to the lowest party number among those tied.

- If any part of a ticket cannot be priced or split, the whole ticket waits. It must not hold up anybody else, and Accounting must be able to see it and why.

A close picks up every payable ticket scaled on or before the week-ending Saturday that has not been paid yet, however late it arrived. Posting does not stop during a close.

A closed week is final. If a paid ticket is voided later, the next close takes back exactly what each party was paid for it. A statement may come out negative. Tickets already paid on paper carry the week in the paper_week column. Accounting handles anything to do with those outside YardTicket, and YardTicket must never pay or reverse them.

##### 6. Portal

The portal has one database login. It identifies the person, then tells the database which party they are. We had two incidents on the old portal where a coding mistake showed one party's figures to another, so the rules below must hold in the database even when the portal gets a query wrong.

| Viewer              | Tickets                                                                     | Statement lines                                                                 |
|---------------------|-----------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| Owner               | Loads scaled while they owned an interest in the lot                        | Their own only, including against co-owners                                     |
| Contractor          | Loads on their contracts                                                    | Their own only                                                                  |
| Trucker             | Loads they hauled                                                           | Their own only                                                                  |
| Consulting forester | Loads their client can see on a lot where their agreement is in force today | The client's stumpage lines for that lot, while the agreement is in force today |

While an agreement is in force the forester sees that client's history on the lot too. When it ends they lose all of it the next day. What a contractor or trucker is paid is never shown to an owner or forester, and stumpage is never shown to a contractor or trucker unless they are also the owner. No viewer set means nothing is shown.

##### 7. Records and audit

- No application login, including the office's, may change or delete a posted ticket, its log lines or a closed statement. Voiding is the only correction, and it keeps who and why.

- Scale tickets and statements stay online for seven years after the scale date, then are removed.

- TINs and bank details are visible to nobody through the station, portal or reporting logins.

- An auditor must be able to take any statement line back to its ticket, log lines and price without asking IT.

##### 8. Logins

| Login       | Used by              | Needs                                                                                |
|-------------|----------------------|--------------------------------------------------------------------------------------|
| station_app | Scale house stations | To send tickets, nothing else                                                        |
| portal_app  | Landowner portal     | The three portal views                                                               |
| office_app  | Office screens       | Void, close, waiting list, statements, upkeep of parties, lots, contracts and prices |
| report_ro   | Power BI             | Read volumes, tickets and statements                                                 |
