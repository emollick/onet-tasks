# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Charlotte\_Dean\_Saturday\_the\_24th.eml

[Open the file](inputs/Charlotte_Dean_Saturday_the_24th.eml) · email, 2 KB

```
From: Charlotte Dean <cdean@sandybayougin.example>
To: Priya Richardson <prichardson@quiverriversystems.example>
Cc: Heather Warren <hwarren@quiverriversystems.example>
Date: Mon, 12 Jan 2026 11:52:08 -0600
Subject: Re: Saturday the 24th

Hi Priya,

The 24th is good. I will have the door open at 7 and the coffee on. I do have to lock up at noon, my granddaughter has a ball game.

A copy of our file from this morning went up to Kavita. So you know where we are:

- 26 settlements still open. I have been sitting on them for the new version because of the seed price. I may go ahead and post two or three small ones before the 24th if somebody needs their money.
- Everything already posted is final. The auditor has been through them and nearly all of those growers have their money; the last seven get paid this week. I don't want to see any of those move.
- Account 00266, the landlord goes from 25 to 30 percent. They signed the new lease Friday. I will change it first thing Monday the 26th, before we post anything else, and the one still open on that farm should go out at the new split.
- I run the patronage base Tuesday the 27th and the directors meet on it Wednesday night.
- Checks and the bank file for the open ones go Friday the 30th.

Tell Ryan I have not forgotten I owe him a plate lunch.

Charlotte

Charlotte Dean
Office Manager
Sandy Bayou Gin Association (A.A.L.)
Doddsville, Mississippi
662-555-0148
```

## GinLedger\_7.4\_release\_notes.docx

[Open the file](inputs/GinLedger_7.4_release_notes.docx) · Word document, 38 KB

**GinLedger 7.4 release notes**

*Internal edition for QA and Support. Wei Vandenberg, Development. 9 January 2026. Build due to QA Tuesday 20 January.*

#### What this release is for

7.4 moves the settlement engine onto whole cents and a proper share table, and brings the calculation up to Revision F of the settlement rules. The first gin to take it is Sandy Bayou Gin Association, Doddsville, which still has 26 of this season's settlements open. General release to the other 61 gins follows in March.

#### Changes

| **Ref** | **Area**       | **7.3**                                                   | **7.4**                                                                         |
|---------|----------------|-----------------------------------------------------------|---------------------------------------------------------------------------------|
| CR-2214 | Ginning charge | Charge worked out and rounded bale by bale, then added up | Worked out on the settlement as a whole and rounded once                        |
| CR-2231 | Volume rate    | Season-to-date bales counted for the farm account alone   | Season-to-date bales counted across every account the operator has              |
| CR-2240 | Seed credit    | Seed price in force on the settlement date                | Seed price in force on the day each load was delivered                          |
| CR-2247 | Shares         | One landlord percent on the account                       | Share table, one row per party. Account screen reads and writes the share table |
| CR-2252 | Money          | Dollars held as decimals                                  | Whole cents. New columns; the old ones are left in place                        |
| CR-2253 | Dates          | MM/DD/YYYY text                                           | YYYY-MM-DD text, converted in place                                             |

#### Fixes

| **Bug** | **Summary**                                                                               |
|---------|-------------------------------------------------------------------------------------------|
| GL-3187 | Load ticket prints 12.0 percent but the settlement has no drying charge                   |
| GL-3195 | Voiding a settlement leaves its loads tied to the voided number                           |
| GL-3202 | Two payees on a settlement add up to a cent more than the net                             |
| GL-3210 | Two seats making drafts at the same moment: the second is lost with "number already used" |

#### Upgrade

- The installer copies the gin file, then runs the upgrade script. Draft 3 of the script is with QA now; the build on the 20th will carry the final.

- Amounts already in the file come across to the cent.

- Open settlements are flagged and recalculated with Settlements \> Recalculate. Posted and void settlements are not touched.

- The settlement statement, the check run and the open settlements screen were rewritten to use the new columns.

- To go back to 7.3, put the copy back.

#### No change in this release

Reports menu, year-end menu (patronage base, close season), ACH bank file, load and scale screens, bale tags, warehouse receipt export, users and permissions, forms, help.

## Settlement\_rules\_Rev\_F.pdf

[Open the file](inputs/Settlement_rules_Rev_F.pdf) · PDF, 51 KB

```
--- page 1 of 2 ---
GinLedger settlement rules
Document QRS-SR-01, Revision F.  Applies from release 7.4.  Owner: Jean Brooks, Product.  Approved 7 January 2026.
1. Settlements and their status
A settlement covers one or more delivered loads from a single farm account. It credits the grower for seed, 
takes off the gin's charges, and divides what is left between the operator and the landlord, if there is one.
Status
Meaning
DRAFT
Open. Amounts can still move and follow the current rules whenever it is recalculated.
HELD
A draft with a lien hold on it. It cannot be posted until released. In every other way it is a draft.
POSTED
Final. The grower has been paid or is about to be. Amounts are never recalculated, whatever rules 
come in later.
VOID
Cancelled after posting. Kept on file with its original amounts.
2. Ginning charge
2.1  Standard rate $9.75 per hundredweight of net lint. Volume rate $9.15 per hundredweight.
2.2  The volume rate applies to an operator's bales over 650 in the season. Bale 651 is the first at the volume 
rate. Where a settlement crosses the line, its bales are counted in bale number order: those up to 650 are 
charged at the standard rate and the rest at the volume rate.
2.3  Season-to-date bales for a settlement are the bales on all settlements with a lower settlement number, on 
any farm account with the same operator, in any status except VOID.
2.4  The charge is worked out for the settlement as a whole, both rates together, and rounded once.
3. Other charges
3.1  Bagging and ties: $4.50 a bale.
3.2  Drying: $0.40 per hundredweight of seed cotton on each load at 12.0 percent moisture or more. Moisture 
for this purpose is the figure the grower sees on the load ticket, which is the probe reading rounded to one 
decimal. Rounded load by load.
3.3  Hauling: the first 15 miles, one way, are free. Past that, $2.85 a mile on each load, tenths of a mile 
included. Rounded load by load.
4. Seed credit
Pounds of seed on the load, at the price per ton (2,000 lb) in force on the day the load was delivered. Rounded 
load by load. A price applies from its effective date, that day included.
Quiver River Systems, Inc.  |  Ruleville, Mississippi  |  Settlement rules, Revision F

--- page 2 of 2 ---
5. Net and shares
5.1  Net is the seed credit less all charges.
5.2  The landlord's amount is the net times the landlord's share, rounded. The operator receives the rest, so 
the two always add up to the net.
5.3  An account with no landlord pays the operator in full.
5.4  When the net is below zero, nothing is payable. The amount is carried on the account as owed to the gin, 
and no check or bank item is made, not even one for zero.
6. Void and reissue
Voiding books a reversal of the amounts as first posted and frees the loads. A reissue takes the next settlement 
number and follows the rules in force when it is made.
7. Rounding
To the cent; an exact half cent goes away from zero. Moisture rounds the same way, to the tenth.
8. Reports and payments
8.1  Every report, check and bank item shows the amounts on the settlement as they stand when it is run.
8.2  Patronage base is the season's net lint pounds on each account, divided at the shares on file when the 
report is run. Shares are not dated.
8.3  The payables summary adds amounts below zero into "still open" with their sign.
Revision history
Rev
Date
Change
D
06/2023
Hauling tenths
E
07/2025
2025 rates. Used by release 7.3: per-bale rounding of ginning; volume by farm account; 
seed price by settlement date; each share rounded on its own
F
01/07/2026
Sections 2.2 to 2.4, 4, 5.2, 5.4 and 6 reworded for 7.4. Rates unchanged
Quiver River Systems, Inc.  |  Ruleville, Mississippi  |  Settlement rules, Revision F
```

## Test\_environments\_and\_pilot\_weekend.docx

[Open the file](inputs/Test_environments_and_pilot_weekend.docx) · Word document, 38 KB

**7.4 test environments and pilot weekend**

*Kavita Papadakis, Customer Support. 12 January 2026.*

#### Where and when

|                            | **Office VM (QRS-TEST2)**                                      | **Sandy Bayou office PC**                                                                                                    |
|----------------------------|----------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| What it is                 | Test machine in Ruleville. Shared with the contract developers | The gin's own machine and the only one it has. Holds the live file                                                           |
| Yours                      | Thu 22 and Fri 23 January, 1:00 to 4:30 pm each day            | Sat 24 January, 7:00 am to 12:00 noon                                                                                        |
| Seats                      | Two client seats                                               | One                                                                                                                          |
| Data                       | Sandy Bayou copy of 12 January                                 | Live file as it stands that morning                                                                                          |
| Devices                    | None                                                           | Scale head, tag scanner, ticket printer, check printer                                                                       |
| Connections                | No outside connection. Text notices queue and go nowhere       | Internet. Text notices go out as settlements post. The bank's sync program picks up anything in C:\BANK\OUT every 15 minutes |
| Put a gin file back        | 10 min                                                         | 35 min                                                                                                                       |
| Run the upgrade            | 10 min                                                         | 25 min                                                                                                                       |
| Take a backup              | with the above                                                 | 20 min                                                                                                                       |
| Settlements \> Recalculate | 10 min                                                         | 10 min                                                                                                                       |

#### Planning times

- Library cases: the minutes in the library.

- New case done by hand: 5 minutes. Ten if it needs both seats.

- A set of SQL checks against a gin file, with reading the output: 10 minutes.

- One person tests at a time. Ryan Clark drives out on Saturday to handle the scale and printer, and does not run cases.

#### Saturday at the gin

- Charlotte Dean opens up at 7:00 and locks up at noon. The scale house is idle until spring, so the scale is free.

- The check printer is loaded with Sandy Bayou's check stock. Ryan will bring plain paper.

- Heather Warren makes the go or no-go call from the results. On a go, the gin works on 7.4 from 7:00 Monday morning. On a no-go it works on 7.3.

## ginledger\_73\_schema\_and\_views.sql

[Open the file](inputs/ginledger_73_schema_and_views.sql) · SQL code, 6 KB

```
-- GinLedger 7.3 schema, as shipped August 2025
-- One SQLite file per gin. Dates are text, MM/DD/YYYY. Money is REAL dollars.

CREATE TABLE app_meta (key TEXT PRIMARY KEY, value TEXT);

CREATE TABLE app_user (user_id TEXT PRIMARY KEY, role TEXT, active INTEGER);

CREATE TABLE party (
    party_id    INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    kind        TEXT,               -- OPERATOR / LANDLORD
    tin         TEXT,
    phone       TEXT,
    pay_method  TEXT,               -- CHECK / ACH
    routing     TEXT,
    bank_acct   TEXT
);

CREATE TABLE account (
    account_no   TEXT PRIMARY KEY,  -- five characters, leading zeros kept
    operator_id  INTEGER NOT NULL REFERENCES party(party_id),
    landlord_id  INTEGER REFERENCES party(party_id),
    landlord_pct REAL,              -- percent of net to the landlord
    miles        REAL               -- gin to turnrow, one way
);

CREATE TABLE load (
    load_no       INTEGER PRIMARY KEY,
    account_no    TEXT NOT NULL REFERENCES account(account_no),
    delivered_on  TEXT NOT NULL,
    seedcotton_lb INTEGER NOT NULL,
    moisture      REAL,             -- probe reading, two decimals
    seed_lb       INTEGER,          -- seed weighed back to the load
    source        TEXT,             -- SCALE / HANDHELD
    settlement_no TEXT              -- null until settled
);

CREATE TABLE bale (
    bale_no    TEXT PRIMARY KEY,    -- 12-digit permanent bale ID
    load_no    INTEGER NOT NULL REFERENCES load(load_no),
    ginned_on  TEXT,
    net_lb     INTEGER NOT NULL
);

CREATE TABLE rate (
    rate_code      TEXT,
    effective_from TEXT,
    amount         REAL,
    unit           TEXT,
    PRIMARY KEY (rate_code, effective_from)
);

CREATE TABLE settlement (
    settlement_no TEXT PRIMARY KEY,
    account_no    TEXT NOT NULL REFERENCES account(account_no),
    settled_on    TEXT NOT NULL,
    status        TEXT NOT NULL,    -- DRAFT / HELD / POSTED / VOID
    replaced_by   TEXT,             -- on a VOID, the reissue
    bales         INTEGER,
    lint_lb       INTEGER,
    gin_charge    REAL,
    bag_tie       REAL,
    drying        REAL,
    hauling       REAL,
    seed_credit   REAL,
    net_amount    REAL
);

CREATE TABLE settlement_payee (
    settlement_no TEXT NOT NULL REFERENCES settlement(settlement_no),
    role          TEXT NOT NULL,    -- OPERATOR / LANDLORD
    party_id      INTEGER NOT NULL REFERENCES party(party_id),
    amount        REAL,
    paid_on       TEXT,             -- null until a check prints or the bank file goes
    PRIMARY KEY (settlement_no, role)
);

CREATE TABLE check_register (
    check_no      INTEGER PRIMARY KEY,
    settlement_no TEXT,
    party_id      INTEGER,
    amount        REAL,
    status        TEXT              -- ISSUED / VOID
);

CREATE INDEX ix_load_acct ON load(account_no);
CREATE INDEX ix_load_settlement ON load(settlement_no);
CREATE INDEX ix_bale_load ON bale(load_no);

-- ------------------------------------------------------------------
-- Views behind the Reports menu and the bank file
-- (the settlement statement, check run and open-settlements screens
--  read the tables directly and have no view)
-- ------------------------------------------------------------------

-- Reports > Weekly receipts
CREATE VIEW v_weekly_receipts AS
SELECT strftime('%Y-%W', substr(delivered_on,7,4)||'-'||substr(delivered_on,1,2)||'-'||substr(delivered_on,4,2)) AS week,
       COUNT(*) AS loads, SUM(seedcotton_lb) AS seedcotton_lb
  FROM load GROUP BY 1;

-- Reports > Moisture log
CREATE VIEW v_moisture_log AS
SELECT load_no, account_no, printf('%.1f', moisture) AS moisture_ticket, seedcotton_lb
  FROM load;

-- Reports > Bale inventory, and the warehouse receipt export
CREATE VIEW v_bale_inventory AS
SELECT b.bale_no, b.net_lb, l.account_no, b.load_no
  FROM bale b JOIN load l ON l.load_no = b.load_no;

-- Reports > Landlord statement
CREATE VIEW v_landlord_statement AS
SELECT a.landlord_id AS party_id, p.name, a.account_no, a.landlord_pct,
       s.settlement_no, s.status, s.net_amount,
       ROUND(s.net_amount * a.landlord_pct / 100.0, 2) AS landlord_share
  FROM account a
  JOIN party p ON p.party_id = a.landlord_id
  JOIN settlement s ON s.account_no = a.account_no AND s.status <> 'VOID';

-- Reports > Payables summary
CREATE VIEW v_payables_summary AS
SELECT p.party_id, p.name, p.pay_method,
       SUM(CASE WHEN s.status = 'POSTED' THEN y.amount ELSE 0 END) AS posted_unpaid,
       SUM(CASE WHEN s.status IN ('DRAFT','HELD') THEN y.amount ELSE 0 END) AS still_open
  FROM settlement_payee y
  JOIN settlement s ON s.settlement_no = y.settlement_no
  JOIN party p ON p.party_id = y.party_id
 WHERE y.paid_on IS NULL AND s.status <> 'VOID'
 GROUP BY p.party_id;

-- Payments > Bank file (ACH)
CREATE VIEW v_ach_batch AS
SELECT y.settlement_no, y.role, p.party_id, p.name, p.routing, p.bank_acct, y.amount
  FROM settlement_payee y
  JOIN settlement s ON s.settlement_no = y.settlement_no
  JOIN party p ON p.party_id = y.party_id
 WHERE s.status = 'POSTED' AND y.paid_on IS NULL
   AND p.pay_method = 'ACH' AND y.amount > 0;

-- Year end > Patronage base (pounds of lint by party at the share on file)
CREATE VIEW v_patronage_base AS
WITH lint AS (
    SELECT l.account_no, SUM(b.net_lb) AS lb
      FROM bale b JOIN load l ON l.load_no = b.load_no GROUP BY l.account_no)
SELECT a.operator_id AS party_id,
       SUM(lint.lb * (100 - IFNULL(a.landlord_pct,0)) / 100.0) AS base_lb
  FROM account a JOIN lint ON lint.account_no = a.account_no GROUP BY a.operator_id
UNION ALL
SELECT a.landlord_id, SUM(lint.lb * a.landlord_pct / 100.0)
  FROM account a JOIN lint ON lint.account_no = a.account_no
 WHERE a.landlord_pct > 0 GROUP BY a.landlord_id;

-- System > User list
CREATE VIEW v_user_list AS SELECT user_id, role, active FROM app_user;
```

## regression\_library\_7.3.xlsx

[Open the file](inputs/regression_library_7.3.xlsx) · Excel workbook, 11 KB

**Sheet: Library**

| GinLedger regression library, settlement and gin office set. Expected results from the 7.3 run on the Sandy Bayou copy, 12 January 2026. H. Wagner |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Case | Area | Title | Priority | Data and steps | Expected result | Minutes | Where | Changes the file | Last run | Last result |
| RL-001 | Loads | Capture load weight from scale head | P1 | New load on account 00266, truck on scale | Gross, tare and net match the scale indicator; load saved with today's date | 15 | Gin PC | Adds a load | 2026-01-12 | Pass |
| RL-002 | Loads | Reject load with zero or negative weight | P3 | New load, seed cotton 0 and -20 | Not saved, message shown | 5 | Either | No | 2026-01-12 | Pass |
| RL-003 | Loads | Reject duplicate load number | P3 | Load 250854 again | Not saved, message shown | 5 | Either | No | 2026-01-12 | Pass |
| RL-005 | Loads | Print load ticket | P2 | Load 251083 | Ticket shows account with leading zeros, weight, moisture to one decimal (12.0) | 10 | Gin PC | No | 2026-01-12 | Pass |
| RL-006 | Loads | Import handheld load file | P2 | handheld\_test25.csv, 25 loads, dates 9/8 to 12/3 | 25 loads added, source HANDHELD, delivery dates saved as typed on the handheld (M/D/YYYY) | 15 | Either | Adds loads | 2026-01-12 | Pass |
| RL-010 | Bales | Scan bale tag at the press | P2 | 12-digit tag, gin code 42317 | Bale added to the load on the stand | 15 | Gin PC | Adds a bale | 2026-01-12 | Pass |
| RL-011 | Bales | Reject 11-digit and duplicate tags | P2 | 423173100001 and 423173100001 with a digit dropped | Neither saved | 5 | Either | No | 2026-01-12 | Pass |
| RL-012 | Bales | Bale weight limits | P3 | Net 349, 350, 650, 651 lb | 349 and 651 ask for an override | 10 | Either | No | 2026-01-12 | Pass |
| RL-013 | Bales | Bale inventory report | P3 | Whole season | 16,825 bales | 10 | Either | No | 2026-01-12 | Pass |
| RL-014 | Bales | Warehouse receipt export | P1 | All 16,825 bales, to file | File matches bale inventory, bale number and net weight only | 25 | Either | No | 2026-01-12 | Pass |
| RL-015 | Bales | Move a bale to another load | P3 | Any bale on an unsettled load | Bale and both load totals update | 10 | Either | Changes loads | 2025-10-02 | Pass |
| RL-020 | Drying | Wet load is charged | P2 | Load 251126 (12.7%) on S25-0248 | Drying \$80.40 | 10 | Either | No | 2026-01-12 | Pass |
| RL-021 | Drying | Load under the limit is not charged | P2 | Load 250950 (11.9%) on S25-0217 | Drying \$0.00 | 10 | Either | No | 2026-01-12 | Pass |
| RL-022 | Drying | Load at the limit is not charged | P2 | Load 251083 (12.0%) on S25-0274 | No drying on this load; S25-0274 drying total \$70.64 | 10 | Either | No | 2026-01-12 | Pass |
| RL-030 | Ginning charge | Ginning charge, standard rate | P1 | Draft S25-0251, 54 bales, 26,642 lb lint | Ginning \$2,597.69 | 10 | Either | No | 2026-01-12 | Pass |
| RL-031 | Ginning charge | Ginning charge, small settlement | P1 | Draft S25-0253, 23 bales, 11,414 lb lint | Ginning \$1,112.87 | 10 | Either | No | 2026-01-12 | Pass |
| RL-032 | Ginning charge | Ginning charge, farm under 650 bales stays at standard rate | P1 | Draft S25-0277, 76 bales, 37,331 lb lint | Ginning \$3,639.89 | 10 | Either | No | 2026-01-12 | Pass |
| RL-033 | Ginning charge | Ginning charge, farm past 650 bales | P1 | Posted S25-0236, open and read | Ginning \$2,877.88, net \$484.48 | 10 | Either | No | 2026-01-12 | Pass |
| RL-035 | Hauling | Hauling past 15 miles | P2 | Draft S25-0220, 19.4 miles, 2 loads | Hauling \$25.08 | 10 | Either | No | 2026-01-12 | Pass |
| RL-040 | Seed | Seed credit, deliveries before and after the November price change | P1 | Draft S25-0218, settled 12/03/2025 | Seed credit \$2,807.30 | 10 | Either | No | 2026-01-12 | Pass |
| RL-041 | Seed | Seed credit, one price | P1 | Draft S25-0251, settled 12/09/2025 | Seed credit \$3,124.47 | 10 | Either | No | 2026-01-12 | Pass |
| RL-042 | Seed | Seed credit, settled after the December price change | P1 | Draft S25-0273, settled 12/26/2025 | Seed credit \$2,908.76 | 10 | Either | No | 2026-01-12 | Pass |
| RL-044 | Setup | Enter a new seed price | P2 | SEED \$183.00 effective 01/19/2026 | Price saved with the date as MM/DD/YYYY and used from that day | 10 | Either | Adds a rate | 2026-01-12 | Pass |
| RL-045 | Shares | Change the split on an account | P2 | Account 00266, 25% to 30%, then back | Open settlement S25-0259 payees follow the split on file | 10 | Either | Changes an account | 2026-01-12 | Pass |
| RL-046 | Shares | Half and half split | P1 | Draft S25-0251 | Operator \$141.89, landlord \$141.89 | 10 | Either | No | 2026-01-12 | Pass |
| RL-047 | Shares | One-third split | P1 | Draft S25-0260 | Operator \$201.91, landlord \$100.94 | 10 | Either | No | 2026-01-12 | Pass |
| RL-048 | Shares | One-fifth split | P1 | Draft S25-0253 | Operator \$33.29, landlord \$8.32 | 10 | Either | No | 2026-01-12 | Pass |
| RL-049 | Shares | Owner-operated account, no landlord | P2 | Draft S25-0217 | One payee, \$134.85 | 10 | Either | No | 2026-01-12 | Pass |
| RL-050 | Settlements | Make a draft from unsettled loads | P1 | Two loads added by RL-001 or RL-006 on one account | Draft gets the next number and holds both loads | 15 | Either | Adds a draft | 2026-01-12 | Pass |
| RL-051 | Settlements | Hold and release | P2 | HELD S25-0270 | Held cannot post; after release it can | 10 | Either | Changes a status | 2026-01-12 | Pass |
| RL-052 | Settlements | Post a draft | P1 | Draft S25-0273 | Posts at \$312.86; amounts locked; text notice queued to each payee | 10 | Either | Posts a settlement | 2026-01-12 | Pass |
| RL-054 | Settlements | Void and reissue a posted settlement | P1 | Void posted S25-0188 (net \$145.20), free its loads in Load Edit, reissue as the next number | Reversal -\$145.20; reissue S25-0279 nets \$355.74 | 15 | Either | Voids and adds | 2026-01-12 | Pass |
| RL-055 | Settlements | Settlement that nets below zero | P2 | Draft S25-0246 | Net -\$17.11; nothing owed to the payees | 10 | Either | No | 2026-01-12 | Pass |
| RL-057 | Checks | Print a check run | P1 | Post two drafts with CHECK payees, print | Check amounts match the settlements; register numbers run in order from the last check | 25 | Gin PC | Posts, prints, registers | 2026-01-12 | Pass |
| RL-058 | Checks | Void and reprint a check | P2 | Any check from RL-057 | Old number VOID in the register, new number issued | 15 | Gin PC | Registers | 2026-01-12 | Pass |
| RL-061 | Bank file | Create the ACH bank file | P1 | Posted and unpaid items; file is written to C:\\BANK\\OUT | 4 items, \$1,099.40; items marked paid | 15 | Either | Marks items paid | 2026-01-12 | Pass |
| RL-062 | Reports | Payables summary | P2 | Whole gin | Posted unpaid \$2,288.95; still open \$6,481.71 | 10 | Either | No | 2026-01-12 | Pass |
| RL-071 | Reports | Weekly receipts | P3 | Whole season | 12 weeks, 2025-37 to 2025-48, 1,297 loads, with the known blank line of 19 handheld loads (GL-3174) | 10 | Either | No | 2026-01-12 | Pass |
| RL-072 | Reports | Landlord statement | P1 | Party 1069, Moorhead Switch Land Trust, all accounts | 29 settlements, landlord share \$4,244.82 in all | 10 | Either | No | 2026-01-12 | Pass |
| RL-073 | Reports | Moisture log | P3 | Whole season | 1,297 lines, moisture to one decimal | 10 | Either | No | 2026-01-12 | Pass |
| RL-074 | Reports | User list | P3 | - | 6 users, 1 inactive | 5 | Either | No | 2026-01-12 | Pass |
| RL-081 | Year end | Patronage base | P1 | Parties 1010 and 1069 | Indian Mound Farms II 55,719.75 lb; Moorhead Switch Land Trust 317,119.15 lb | 15 | Either | No | 2026-01-12 | Pass |
| RL-083 | Year end | Close the season | P1 | Post or void every open settlement first | Season 2025 locked. Cannot be reopened | 25 | Either | Locks the file | 2026-01-12 | Pass |
| RL-090 | Security | Login, lockout, password reset | P1 | temp user | Locks after 5 tries; reset works | 20 | Either | Changes a user | 2026-01-12 | Pass |
| RL-091 | Security | Role permissions | P1 | SCALE, CLERK, MANAGER, VENDOR | 40-item permission grid holds | 45 | Either | No | 2026-01-12 | Pass |
| RL-092 | Security | Inactive user cannot log in | P2 | temp25 | Refused | 5 | Either | No | 2026-01-12 | Pass |
| RL-094 | Setup | Company name and logo on forms | P3 | - | Prints on statement and ticket | 10 | Gin PC | No | 2026-01-12 | Pass |
| RL-095 | Setup | Back up and restore the gin file | P1 | Back up, change one load, restore | Change is gone; counts match the backup | 20 | Either | Replaces the file | 2026-01-12 | Pass |
| RL-096 | Setup | Add and edit a party | P2 | New landlord | Saved; TIN shows last four only | 10 | Either | Adds a party | 2026-01-12 | Pass |
| RL-097 | Setup | Screen sizes 1280 and 1920 | P3 | 12 main screens | Nothing cut off | 30 | Either | No | 2025-08-14 | Pass |
| RL-098 | Scale | Second scale head failover | P3 | Unplug head 1 | Prompts for head 2 | 20 | Gin PC | No | 2025-08-19 | Pass |
| RL-099 | Help | Help pages open from every menu | P3 | 38 pages | All open | 30 | Either | No | 2025-08-14 | Pass |

**Sheet: Notes**

- Where: "Gin PC" needs the scale, scanner or a printer. "Either" runs on any seat.
- Minutes include setting up the data and writing down the result.
- Priority was set when each case was first written.

## sandybayou\_20260112.db

[Open the file](inputs/sandybayou_20260112.db) · SQLite database, 1.4 MB

**Table: app\_meta** (5 rows)

| key | value |
|---|---|
| schema\_version | 7.3 |
| gin\_name | Sandy Bayou Gin Association (A.A.L.) |
| gin\_code | 42317 |
| season | 2025 |
| last\_backup | 01/12/2026 06:40 |

**Table: app\_user** (6 rows)

| user\_id | role | active |
|---|---|---|
| cdean | MANAGER | 1 |
| scale1 | SCALE | 1 |
| scale2 | SCALE | 1 |
| office2 | CLERK | 1 |
| qrs\_support | VENDOR | 1 |
| temp25 | SCALE | 0 |

**Table: party** (84 rows)

| party\_id | name | kind | tin | phone | pay\_method | routing | bank\_acct |
|---|---|---|---|---|---|---|---|
| 1001 | Rome Road Planting Partnership | OPERATOR | 952-37-8479 | 662-555-0100 | CHECK |   |   |
| 1002 | Cottondale Planting Co. | OPERATOR | 951-27-4952 | 662-555-0101 | ACH | 000015438 | 5065634691 |
| 1003 | Crooked Bend Farms | OPERATOR | 991-25-4023 | 662-555-0102 | CHECK |   |   |
| 1004 | Sandy Ridge Planting Partnership | OPERATOR | 981-31-9092 | 662-555-0103 | ACH | 000085983 | 9500728805 |
| 1005 | Holly Ridge Farms II | OPERATOR | 927-10-5440 | 662-555-0104 | ACH | 000032516 | 8937902831 |
| 1006 | Kinlock Farms | OPERATOR | 967-18-8156 | 662-555-0105 | CHECK |   |   |
| 1007 | Hopson Bayou Farms LLC | OPERATOR | 972-24-8092 | 662-555-0106 | ACH | 000094513 | 9931711400 |
| 1008 | Dry Bayou Farms II | OPERATOR | 913-25-9041 | 662-555-0107 | ACH | 000031226 | 1676839425 |
| 1009 | Wildwood Farms Partnership | OPERATOR | 942-12-2587 | 662-555-0108 | CHECK |   |   |
| 1010 | Indian Mound Farms II | OPERATOR | 914-28-6048 | 662-555-0109 | ACH | 000043140 | 2837984992 |
| 1011 | Triumph Farms II | OPERATOR | 942-31-2894 | 662-555-0110 | ACH | 000033904 | 5491228032 |
| 1012 | Alligator Slough Planting Co. | OPERATOR | 929-44-6982 | 662-555-0111 | ACH | 000087470 | 2527592581 |
| 1013 | Stillwater Farms LLC | OPERATOR | 962-12-5184 | 662-555-0112 | CHECK |   |   |
| 1014 | Cypress Brake Farms II | OPERATOR | 930-22-1112 | 662-555-0113 | ACH | 000052342 | 868221536 |
| 1015 | Hopson Bayou Farms Partnership | OPERATOR | 974-41-5296 | 662-555-0114 | CHECK |   |   |

… (69 more rows in the original file)

**Table: account** (75 rows)

| account\_no | operator\_id | landlord\_id | landlord\_pct | miles |
|---|---|---|---|---|
| 00109 | 1001 | 1051 | 25 | 13.3 |
| 00112 | 1001 |   | 0 | 6.8 |
| 00121 | 1001 |   |   | 10.5 |
| 00124 | 1001 |   | 0 | 19.3 |
| 00129 | 1002 | 1069 | 50 | 8 |
| 00133 | 1002 |   | 0 | 20.3 |
| 00141 | 1002 | 1064 | 12.5 | 19.4 |
| 00150 | 1002 | 1070 | 20 | 2.6 |
| 00159 | 1003 | 1052 | 25 | 23.2 |
| 00167 | 1003 | 1054 | 33.33 | 16.8 |
| 00174 | 1003 | 1069 | 20 | 11.3 |
| 00180 | 1004 | 1084 | 20 | 9.3 |
| 00189 | 1004 | 1069 | 20 | 4.2 |
| 00192 | 1004 |   |   | 6.8 |
| 00197 | 1005 | 1050 | 20 | 7.2 |

… (60 more rows in the original file)

**Table: load** (1,297 rows)

| load\_no | account\_no | delivered\_on | seedcotton\_lb | moisture | seed\_lb | source | settlement\_no |
|---|---|---|---|---|---|---|---|
| 250001 | 00312 | 09/16/2025 | 17580 | 9.68 | 8790 | SCALE | S25-0100 |
| 250002 | 00375 | 09/17/2025 | 18500 | 9.96 | 9451 | SCALE | S25-0004 |
| 250003 | 00124 | 09/17/2025 | 13840 | 10.72 | 7098 | SCALE | S25-0024 |
| 250004 | 00109 | 09/18/2025 | 16640 | 10.81 | 8526 | SCALE | S25-0005 |
| 250005 | 00255 | 9/18/2025 | 19420 | 10.58 | 9801 | HANDHELD | S25-0038 |
| 250006 | 00473 | 09/18/2025 | 19880 | 10.44 | 9976 | SCALE | S25-0013 |
| 250007 | 00133 | 09/19/2025 | 17960 | 13.2 | 8827 | SCALE | S25-0002 |
| 250008 | 00386 | 09/19/2025 | 16740 | 11.17 | 8591 | SCALE | S25-0069 |
| 250009 | 00493 | 09/19/2025 | 14520 | 10.02 | 7608 | SCALE | S25-0145 |
| 250010 | 00321 | 09/20/2025 | 19180 | 11.34 | 9797 | SCALE | S25-0012 |
| 250011 | 00133 | 09/20/2025 | 16280 | 10.3 | 8451 | SCALE | S25-0002 |
| 250012 | 00415 | 09/20/2025 | 19640 | 9.32 | 9859 | SCALE | S25-0057 |
| 250013 | 00230 | 09/20/2025 | 15160 | 9.43 | 7858 | SCALE | S25-0028 |
| 250014 | 00129 | 09/20/2025 | 17960 | 8.87 | 8741 | SCALE | S25-0001 |
| 250015 | 00230 | 9/20/2025 | 16480 | 10.29 | 8453 | HANDHELD | S25-0028 |

… (1,282 more rows in the original file)

**Table: bale** (16,825 rows)

| bale\_no | load\_no | ginned\_on | net\_lb |
|---|---|---|---|
| 423173100001 | 250001 | 09/18/2025 | 504 |
| 423173100002 | 250001 | 09/18/2025 | 496 |
| 423173100003 | 250001 | 09/18/2025 | 524 |
| 423173100004 | 250001 | 09/18/2025 | 497 |
| 423173100005 | 250001 | 09/18/2025 | 486 |
| 423173100006 | 250001 | 09/18/2025 | 501 |
| 423173100007 | 250001 | 09/18/2025 | 488 |
| 423173100008 | 250001 | 09/18/2025 | 492 |
| 423173100009 | 250001 | 09/18/2025 | 516 |
| 423173100010 | 250001 | 09/18/2025 | 485 |
| 423173100011 | 250001 | 09/18/2025 | 539 |
| 423173100012 | 250001 | 09/18/2025 | 467 |
| 423173100013 | 250001 | 09/18/2025 | 458 |
| 423173100014 | 250002 | 09/20/2025 | 476 |
| 423173100015 | 250002 | 09/20/2025 | 496 |

… (16,810 more rows in the original file)

**Table: rate** (11 rows)

| rate\_code | effective\_from | amount | unit |
|---|---|---|---|
| GIN\_STD | 09/01/2025 | 9.75 | USD per cwt lint |
| GIN\_VOL | 09/01/2025 | 9.15 | USD per cwt lint |
| VOL\_OVER | 09/01/2025 | 650 | bales |
| BAG\_TIE | 09/01/2025 | 4.5 | USD per bale |
| DRY | 09/01/2025 | 0.4 | USD per cwt seed cotton |
| DRY\_AT | 09/01/2025 | 12 | percent |
| HAUL\_FREE | 09/01/2025 | 15 | miles |
| HAUL\_MILE | 09/01/2025 | 2.85 | USD per mile per load |
| SEED | 09/01/2025 | 186 | USD per ton |
| SEED | 11/03/2025 | 172 | USD per ton |
| SEED | 12/15/2025 | 181 | USD per ton |

**Table: settlement** (278 rows)

| settlement\_no | account\_no | settled\_on | status | replaced\_by | bales | lint\_lb | gin\_charge | bag\_tie | drying | hauling | seed\_credit | net\_amount |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S25-0001 | 00129 | 10/02/2025 | POSTED |   | 49 | 24253 | 2364.72 | 220.5 | 0 | 0 | 2897.14 | 311.92 |
| S25-0002 | 00133 | 10/06/2025 | POSTED |   | 79 | 38871 | 3790.01 | 355.5 | 71.84 | 90.66 | 4920.81 | 612.8 |
| S25-0003 | 00205 | 10/06/2025 | POSTED |   | 49 | 24125 | 2352.27 | 220.5 | 0 | 0 | 2931.45 | 358.68 |
| S25-0004 | 00375 | 10/07/2025 | POSTED |   | 38 | 18649 | 1818.32 | 171 | 0 | 0 | 2376.43 | 387.11 |
| S25-0005 | 00109 | 10/08/2025 | POSTED |   | 80 | 39133 | 3815.55 | 360 | 0 | 0 | 4869.85 | 694.3 |
| S25-0006 | 00150 | 10/08/2025 | POSTED |   | 78 | 38195 | 3724.08 | 351 | 124.96 | 0 | 4709.44 | 509.4 |
| S25-0007 | 00461 | 10/08/2025 | POSTED |   | 52 | 25553 | 2491.51 | 234 | 0 | 0 | 3222.26 | 496.75 |
| S25-0008 | 00214 | 10/10/2025 | POSTED |   | 36 | 17610 | 1717.03 | 162 | 0 | 0 | 2242.79 | 363.76 |
| S25-0009 | 00150 | 10/13/2025 | POSTED |   | 53 | 26090 | 2543.81 | 238.5 | 0 | 0 | 3289.23 | 506.92 |
| S25-0010 | 00197 | 10/13/2025 | POSTED |   | 89 | 43910 | 4281.35 | 400.5 | 0 | 0 | 5608.55 | 926.7 |
| S25-0011 | 00251 | 10/13/2025 | POSTED |   | 66 | 32402 | 3159.29 | 297 | 69.92 | 0 | 4012.01 | 485.8 |
| S25-0012 | 00321 | 10/13/2025 | POSTED |   | 44 | 21426 | 2089.09 | 198 | 0 | 0 | 2761.17 | 474.08 |
| S25-0013 | 00473 | 10/13/2025 | POSTED |   | 54 | 26482 | 2582.06 | 243 | 0 | 45.6 | 3378.04 | 507.38 |
| S25-0014 | 00205 | 10/14/2025 | POSTED |   | 63 | 30832 | 3006.22 | 283.5 | 65.84 | 0 | 4010.54 | 654.98 |
| S25-0015 | 00221 | 10/14/2025 | POSTED |   | 68 | 33258 | 3242.73 | 306 | 0 | 0 | 4213.74 | 665.01 |

… (263 more rows in the original file)

**Table: settlement\_payee** (473 rows)

| settlement\_no | role | party\_id | amount | paid\_on |
|---|---|---|---|---|
| S25-0001 | OPERATOR | 1002 | 155.96 | 10/03/2025 |
| S25-0001 | LANDLORD | 1069 | 155.96 | 10/03/2025 |
| S25-0002 | OPERATOR | 1002 | 612.8 | 10/07/2025 |
| S25-0003 | OPERATOR | 1005 | 269.01 | 10/07/2025 |
| S25-0003 | LANDLORD | 1075 | 89.67 | 10/07/2025 |
| S25-0004 | OPERATOR | 1025 | 387.11 | 10/08/2025 |
| S25-0005 | OPERATOR | 1001 | 520.73 | 10/09/2025 |
| S25-0005 | LANDLORD | 1051 | 173.58 | 10/09/2025 |
| S25-0006 | OPERATOR | 1002 | 407.52 | 10/09/2025 |
| S25-0006 | LANDLORD | 1070 | 101.88 | 10/09/2025 |
| S25-0007 | OPERATOR | 1037 | 496.75 | 10/09/2025 |
| S25-0008 | OPERATOR | 1005 | 291.01 | 10/13/2025 |
| S25-0008 | LANDLORD | 1071 | 72.75 | 10/13/2025 |
| S25-0009 | OPERATOR | 1002 | 405.54 | 10/14/2025 |
| S25-0009 | LANDLORD | 1070 | 101.38 | 10/14/2025 |

… (458 more rows in the original file)

**Table: check\_register** (206 rows)

| check\_no | settlement\_no | party\_id | amount | status |
|---|---|---|---|---|
| 18205 | S25-0001 | 1069 | 155.96 | ISSUED |
| 18206 | S25-0003 | 1075 | 89.67 | ISSUED |
| 18207 | S25-0005 | 1001 | 520.73 | ISSUED |
| 18208 | S25-0005 | 1051 | 173.58 | ISSUED |
| 18209 | S25-0006 | 1070 | 101.88 | ISSUED |
| 18210 | S25-0007 | 1037 | 496.75 | ISSUED |
| 18211 | S25-0009 | 1070 | 101.38 | ISSUED |
| 18212 | S25-0011 | 1053 | 121.45 | ISSUED |
| 18213 | S25-0012 | 1017 | 316.07 | ISSUED |
| 18214 | S25-0012 | 1052 | 158.01 | ISSUED |
| 18215 | S25-0013 | 1070 | 101.48 | ISSUED |
| 18216 | S25-0014 | 1075 | 163.75 | ISSUED |
| 18217 | S25-0015 | 1082 | 166.25 | ISSUED |
| 18218 | S25-0017 | 1028 | 285.23 | ISSUED |
| 18219 | S25-0018 | 1069 | 427.59 | ISSUED |

… (191 more rows in the original file)

## tracker\_export\_20260112.csv

[Open the file](inputs/tracker_export_20260112.csv) · CSV table, 3 KB

| Key | Summary | Status | Severity | Found in | Target | Gin | Reported by | Opened | Details | Developer comment |
|---|---|---|---|---|---|---|---|---|---|---|
| GL-3109 | Help page for Load Edit shows old screenshot | Open | Low | 7.2 | Backlog | - | Hassan Wagner | 06/18/2025 |   |   |
| GL-3122 | Export to accounting package drops apostrophes in names | Open | Medium | 7.2 | 7.5 | Tutwiler | Kavita Papadakis | 07/02/2025 | O'-names come out with a space |   |
| GL-3131 | Ticket printer feeds one blank ticket at start of day | Closed | Low | 7.2 | 7.3 | Sandy Bayou | Ryan Clark | 07/21/2025 |   | Driver setting. Closed |
| GL-3140 | Bale inventory slow over 40,000 bales | Open | Medium | 7.3 | 7.5 | Marks | Kavita Papadakis | 08/27/2025 | About 50 seconds to open | Index planned |
| GL-3158 | Scale head drops first reading after power-up | Closed | Medium | 7.3 | 7.3.1 | Drew | Ryan Clark | 09/16/2025 |   | Fixed in 7.3.1 |
| GL-3166 | Tab order wrong on party screen | Open | Low | 7.3 | Backlog | - | Hassan Wagner | 10/01/2025 |   |   |
| GL-3174 | Weekly receipts has a line with no week on it | Deferred | Low | 7.3 | 7.5 | Sandy Bayou | Charlotte Dean | 10/14/2025 | Loads brought in from the handheld land on the blank line. Total is right | Handheld writes 11/3/2025 and the report wants 11/03/2025 |
| GL-3187 | Load ticket prints 12.0 but no drying charged | Fixed | High | 7.3 | 7.4 | Sandy Bayou | Charlotte Dean | 11/24/2025 | Load 251083, ticket says 12.0 percent. Draft has no drying for it. Now on S25-0274 | EK 12/29: was &gt; 12.0 in calc\_drying, now &gt;= 12.0. Unit test with moisture 12.0 passes |
| GL-3190 | Text notice goes to landlord with operator's name | Closed | Medium | 7.3 | 7.3.2 | Drew | Kavita Papadakis | 11/25/2025 |   | Fixed in 7.3.2 |
| GL-3195 | Void leaves loads tied to the voided settlement | Fixed | Medium | 7.3 | 7.4 | Marks | Kavita Papadakis | 12/01/2025 | Have to free them one at a time in Load Edit before you can reissue | EK 12/30: void now clears load.settlement\_no |
| GL-3202 | Payees add up to one cent more than the net | Fixed | High | 7.3 | 7.4 | Sandy Bayou | Charlotte Dean | 12/05/2025 | S25-0222, half and half. Net \$101.21, both payees \$50.61 | EK 01/05: landlord rounded, operator takes the rest. Retest on S25-0222 |
| GL-3206 | Cannot widen the account column in Load Edit | Open | Low | 7.3 | Backlog | - | Hassan Wagner | 12/08/2025 |   |   |
| GL-3210 | Second seat loses its draft: "number already used" | Fixed | High | 7.3 | 7.4 | Tutwiler | Kavita Papadakis | 12/10/2025 | Two clerks pressed Make Draft together. Happens now and then, not every time | WV 01/06: number is taken at save, tries again if it is gone |
| GL-3213 | Season label missing on landlord statement header | Open | Low | 7.3 | 7.5 | Drew | Kavita Papadakis | 12/15/2025 |   |   |
| GL-3216 | Settlement below zero still comes up in the check run | Fixed | High | 7.3 | 7.4 | Sandy Bayou | Charlotte Dean | 12/17/2025 | S25-0246 nets -\$17.11 and the check run offers a check for \$0.00. Has printed some already this season | EK 01/08: payees at or below zero skipped in check run and bank file. Retest on S25-0246 |
| GL-3219 | Moisture log prints in portrait | Open | Low | 7.3 | Backlog | - | Hassan Wagner | 12/22/2025 |   |   |
| GL-3223 | Request: show season-to-date bales on the statement | Open | Low | 7.3 | 7.5 | Sandy Bayou | Charlotte Dean | 01/06/2026 |   |   |
| GL-3224 | Manager role cannot see closed seasons before 2021 | Open | Low | 7.3 | Backlog | Marks | Kavita Papadakis | 01/07/2026 |   |   |

## upgrade\_73\_to\_74\_draft3.sql

[Open the file](inputs/upgrade_73_to_74_draft3.sql) · SQL code, 3 KB

```
-- GinLedger 7.3 -> 7.4 data upgrade
-- upgrade_73_to_74.sql   DRAFT 3   E. Kowalski   2026-01-09
-- Run by the installer:  sqlite3 <gin>.db < upgrade_73_to_74.sql
-- Installer takes a copy of the gin file first; going back = put the copy back.

-- ---------------------------------------------------------------
-- 1. Dates to YYYY-MM-DD, converted in place
-- ---------------------------------------------------------------
UPDATE load       SET delivered_on   = substr(delivered_on,7,4)  ||'-'||substr(delivered_on,1,2)  ||'-'||substr(delivered_on,4,2);
UPDATE bale       SET ginned_on      = substr(ginned_on,7,4)     ||'-'||substr(ginned_on,1,2)     ||'-'||substr(ginned_on,4,2);
UPDATE settlement SET settled_on     = substr(settled_on,7,4)    ||'-'||substr(settled_on,1,2)    ||'-'||substr(settled_on,4,2);
UPDATE rate       SET effective_from = substr(effective_from,7,4)||'-'||substr(effective_from,1,2)||'-'||substr(effective_from,4,2);

-- ---------------------------------------------------------------
-- 2. Money to whole cents
--    Old dollar columns stay in the file for one release (rollback).
--    7.4 does not write to them.
-- ---------------------------------------------------------------
ALTER TABLE settlement ADD COLUMN gin_cents     INTEGER;
ALTER TABLE settlement ADD COLUMN bagtie_cents  INTEGER;
ALTER TABLE settlement ADD COLUMN drying_cents  INTEGER;
ALTER TABLE settlement ADD COLUMN hauling_cents INTEGER;
ALTER TABLE settlement ADD COLUMN seed_cents    INTEGER;
ALTER TABLE settlement ADD COLUMN net_cents     INTEGER;
UPDATE settlement SET
       gin_cents     = CAST(gin_charge  * 100 AS INTEGER),
       bagtie_cents  = CAST(bag_tie     * 100 AS INTEGER),
       drying_cents  = CAST(drying      * 100 AS INTEGER),
       hauling_cents = CAST(hauling     * 100 AS INTEGER),
       seed_cents    = CAST(seed_credit * 100 AS INTEGER),
       net_cents     = CAST(net_amount  * 100 AS INTEGER);

ALTER TABLE settlement_payee ADD COLUMN amount_cents INTEGER;
UPDATE settlement_payee SET amount_cents = CAST(amount * 100 AS INTEGER);

-- ---------------------------------------------------------------
-- 3. Shares: one row per party, in basis points (25% = 2500)
--    account.landlord_id / landlord_pct stay for one release, as above.
-- ---------------------------------------------------------------
CREATE TABLE account_share (
    account_no  TEXT    NOT NULL REFERENCES account(account_no),
    party_id    INTEGER NOT NULL REFERENCES party(party_id),
    role        TEXT    NOT NULL CHECK (role IN ('OPERATOR','LANDLORD')),
    share_bp    INTEGER,
    PRIMARY KEY (account_no, role)
);
INSERT INTO account_share (account_no, party_id, role, share_bp)
SELECT account_no, operator_id, 'OPERATOR', CAST(ROUND((100 - landlord_pct) * 100) AS INTEGER) FROM account;
INSERT INTO account_share (account_no, party_id, role, share_bp)
SELECT account_no, landlord_id, 'LANDLORD', CAST(ROUND(landlord_pct * 100) AS INTEGER)
  FROM account WHERE landlord_pct > 0;

-- ---------------------------------------------------------------
-- 4. Flag settlements for the Recalculate batch
-- ---------------------------------------------------------------
ALTER TABLE settlement ADD COLUMN recalc_due INTEGER NOT NULL DEFAULT 0;
UPDATE settlement SET recalc_due = 1 WHERE status <> 'VOID';

-- ---------------------------------------------------------------
-- 5. Version stamp
-- ---------------------------------------------------------------
UPDATE app_meta SET value = '7.4' WHERE key = 'schema_version';
```
