# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## fleet\_erd.pdf

[Open the file](output/fleet_erd.pdf) · PDF, 39 KB

```
Fleet agreements: fleet schema
ltcapp, PostgreSQL 16. Drawn from fleet_model.sql, November 10, 2026.
Author: Austin Alvarez. Standard DA-STD-04 rev 7.
core.customer
PK
customer_id
bigint
agreement_tier
PK
agreement_tier_id
bigint
FK U1 U2 agreement_id
bigint
U1
tier_no
smallint
U2
min_gallons
integer
created_at
timestamptz
created_by
varchar(63)
updated_at
timestamptz
null
updated_by
varchar(63)
null
tier_posting
PK
tier_posting_id
bigint
FK U
agreement_id
bigint
U
posted_date
date
gallons_month
date
gallons
integer
FK
tier_no
smallint
FK
posted_by_employee_id
bigint
reason
varchar(500)
null
created_at
timestamptz
created_by
varchar(63)
updated_at
timestamptz
null
updated_by
varchar(63)
null
core.product
PK
product_id
bigint
agreement
PK
agreement_id
bigint
U
agreement_no
varchar(12)
FK
customer_id
bigint
FK
rep_employee_id
bigint
null
effective_date
date
end_date
date
null
FK
approved_by_employee_id
bigint
null
signed_date
date
null
note
varchar(500)
null
created_at
timestamptz
created_by
varchar(63)
updated_at
timestamptz
null
updated_by
varchar(63)
null
EX
No overlap per customer_id (approved only)
core.employee
PK
employee_id
bigint
discount_type
PK
discount_type_code
char(2)
discount_type_name
varchar(40)
uses_retail_minus_flag
char(1)
uses_cost_plus_flag
char(1)
sort_order
smallint
active_flag
char(1)
discount
PK
discount_id
bigint
FK
agreement_id
bigint
FK
product_id
bigint
FK
site_group_id
bigint
null
FK
site_id
bigint
null
FK
discount_type_code
char(2)
effective_date
date
end_date
date
null
FK
keyed_by_employee_id
bigint
keyed_date
date
note
varchar(500)
null
created_at
timestamptz
created_by
varchar(63)
updated_at
timestamptz
null
updated_by
varchar(63)
null
EX
No overlap per agreement, product, location
discount_rate
PK
discount_rate_id
bigint
FK U
discount_id
bigint
U
tier_no
smallint
retail_minus
numeric(9,4)
null
cost_plus
numeric(9,4)
null
created_at
timestamptz
created_by
varchar(63)
updated_at
timestamptz
null
updated_by
varchar(63)
null
site_group
PK
site_group_id
bigint
U2
site_group_code
varchar(8)
site_group_name
varchar(60)
U1
rank_no
smallint
established_date
date
created_at
timestamptz
created_by
varchar(63)
updated_at
timestamptz
null
updated_by
varchar(63)
null
site_group_member
PK
site_group_member_id
bigint
FK
site_group_id
bigint
FK
site_id
bigint
effective_date
date
end_date
date
null
created_at
timestamptz
created_by
varchar(63)
updated_at
timestamptz
null
updated_by
varchar(63)
null
EX
No overlap per site_group_id, site_id
core.site
PK
site_id
bigint
sales rep
approved by
posted by
keyed by
Where a discount applies
site_id filled: that one store
site_group_id filled: every store in the group that day
both null: every store
exactly one
zero or one
zero or more
PK primary key
FK foreign key
U unique, across all columns marked (U1 and U2 are separate rules)
EX dates may not overlap
null may be empty
In core. Read only; name and key shown.
A dated row is good on both its effective_date and its end_date.
```

## fleet\_load.sql

[Open the file](output/fleet_load.sql) · SQL code, 72 KB

```
-- =====================================================================================
-- File:     fleet_load.sql
-- Purpose:  Loads everything in fleet_discounts.xlsx, past deals and ended rows included,
--           into the fleet schema.
-- Author:   Austin Alvarez
-- Date:     2026-11-10
-- Source:   Beverly Reynolds's workbook, current through November 9, 2026.
-- Run:      once, after fleet_model.sql, into empty fleet tables. One transaction: it all
--           loads or none of it does.
--
-- HOW IT WORKS
--   Step 1 copies each tab into a temporary table, one line per workbook row, in the desk's
--   own shorthand, so a line here can be checked against the sheet. sheet_row is the row
--   number in Excel. Step 2 turns the shorthand into fleet rows and finds every key by its
--   business key. Step 3 stops the load if anything failed to match or went missing.
--
-- DECISIONS
--  1. Cents become dollars: -27.5 is stored as retail_minus 0.2750.
--  2. A DSL/RFR row becomes two rows, one for each product, with the same dates, rates and
--     keyed-by. 12 workbook rows do this, so 234 rows on the tab become 246.
--  3. "#2" is loaded as DSL (ULSD2), as the Legend says.
--  4. A blank From takes the agreement's start date. A blank To stays null, which runs as
--     long as the agreement does.
--  5. A row on a tiered agreement with only T1 filled in gets only a tier 1 rate. The
--     pricing function holds it at every tier.
--  6. Account numbers are zero-filled to six. Excel had dropped the zeros.
--  7. Signed and Start are text (3/10/23) on the seven oldest agreements. Read as month/day/year.
--  8. "evergreen" and a blank End are both a null end_date. HSE is a null rep.
--  9. FA-27-003 is loaded as waiting: no approver, no signed date, so it prices nothing.
-- 10. Replaces is not loaded (fleet_model.sql, decision 11). Nor are the fleet and site names
--     and product descriptions, which core already has.
--
-- KNOWN GAP: JUNE 1 AND 2, 2026
--   The Tier Log starts with the June 3 posting. Older ones are in the desk's binder. Until
--   the early-May postings are added, lookups for June 1 and 2 put these nine agreements on
--   tier 1 whatever tier they were really on:
--     FA-25-004  FA-25-012  FA-25-017  FA-25-023  FA-25-029  FA-25-035
--     FA-26-007  FA-26-022  FA-26-024
--   To close it, add those nine postings to the wb_tier_log list below and the count in
--   step 3 follows. If the load has already run, post them from the screen or insert them
--   into fleet.tier_posting. FA-26-033 began May 1, so its first posting was
--   June 3 and tier 1 is right.
--
-- BEFORE GO-LIVE (JANUARY 4, 2027)
--   The desk keeps working in the workbook until then. Refresh the lists in step 1 from the
--   final workbook and run this again into empty fleet tables.
-- =====================================================================================

BEGIN;

-- -------------------------------------------------------------------------------------
-- Step 1. The workbook as it stands
-- -------------------------------------------------------------------------------------

-- Legend tab: initials
CREATE TEMPORARY TABLE wb_initials (initials text, employee_no char(6)) ON COMMIT DROP;
INSERT INTO wb_initials (initials, employee_no) VALUES
    ('BR', '005102'),   -- Beverly Reynolds
    ('JP', '004418'),   -- Julie Pierce
    ('JM', '006377'),   -- Jacob Miller
    ('SW', '007015'),   -- Sophia Ward
    ('AA', '009248');   -- Alejandra Allen

-- Legend tab: products
CREATE TEMPORARY TABLE wb_product (shorthand text, product_code text) ON COMMIT DROP;
INSERT INTO wb_product (shorthand, product_code) VALUES
    ('DSL',     'ULSD2'),
    ('#2',      'ULSD2'),
    ('RFR',     'ULSDR'),
    ('DEF',     'DEFB'),
    ('UNL',     'UNL87'),
    ('DSL/RFR', 'ULSD2'),
    ('DSL/RFR', 'ULSDR');

-- Groups tab
CREATE TEMPORARY TABLE wb_group
    (sheet_row int, group_code text, rank_no int, what_it_is text, set_up date) ON COMMIT DROP;
INSERT INTO wb_group (sheet_row, group_code, rank_no, what_it_is, set_up) VALUES
    (2, 'HOME', 1, 'Panhandle home stores',                     '2019-01-01'),
    (3, 'FRNT', 2, 'Front Range, I-25 Colorado and Cheyenne',   '2021-04-01'),
    (4, 'PRB',  3, 'Powder River Basin and Casper',             '2022-09-01'),
    (5, 'I80W', 4, 'I-80 west, North Platte to Salt Lake City', '2019-01-01'),
    (6, 'I80E', 5, 'I-80 east, Gothenburg to Davenport',        '2019-01-01'),
    (7, 'I70',  6, 'I-70, Kingdom City to Salina UT',           '2020-02-01'),
    (8, 'DAK',  7, 'I-29 and I-90 Dakotas and Siouxland',       '2023-05-01'),
    (9, 'SOPL', 8, 'Southern plains, KS and OK off-interstate', '2024-03-01');

-- Group Sites tab
CREATE TEMPORARY TABLE wb_group_site
    (sheet_row int, group_code text, site_no int, site text, from_date date, to_date date) ON COMMIT DROP;
INSERT INTO wb_group_site (sheet_row, group_code, site_no, site, from_date, to_date) VALUES
    (  2, 'HOME', 101, 'Sidney, NE',           '2019-01-01', NULL),
    (  3, 'HOME', 103, 'Kimball, NE',          '2019-01-01', NULL),
    (  4, 'HOME', 104, 'Scottsbluff, NE',      '2019-01-01', NULL),
    (  5, 'HOME', 108, 'Alliance, NE',         '2019-01-01', NULL),
    (  6, 'HOME', 110, 'Torrington, WY',       '2019-01-01', NULL),
    (  7, 'HOME', 179, 'Chadron, NE',          '2019-01-01', NULL),
    (  8, 'HOME', 228, 'Big Springs, NE',      '2026-08-03', NULL),
    (  9, 'HOME', 243, 'Bridgeport, NE',       '2021-11-17', NULL),
    ( 10, 'FRNT', 106, 'Cheyenne, WY',         '2021-04-01', NULL),
    ( 11, 'FRNT', 162, 'Fountain, CO',         '2021-04-01', NULL),
    ( 12, 'FRNT', 184, 'Wellington, CO',       '2021-04-01', NULL),
    ( 13, 'FRNT', 198, 'Pueblo, CO',           '2021-04-01', NULL),
    ( 14, 'FRNT', 205, 'Loveland, CO',         '2021-04-01', NULL),
    ( 15, 'FRNT', 209, 'Walsenburg, CO',       '2021-04-01', NULL),
    ( 16, 'FRNT', 212, 'Wheat Ridge, CO',      '2021-04-01', NULL),
    ( 17, 'FRNT', 217, 'Trinidad, CO',         '2021-04-01', NULL),
    ( 18, 'FRNT', 231, 'Commerce City, CO',    '2021-04-01', NULL),
    ( 19, 'FRNT', 251, 'Castle Rock, CO',      '2024-02-22', NULL),
    ( 20, 'PRB',  129, 'Douglas, WY',          '2022-09-01', NULL),
    ( 21, 'PRB',  149, 'Sheridan, WY',         '2022-09-01', NULL),
    ( 22, 'PRB',  157, 'Wheatland, WY',        '2022-09-01', '2026-06-30'),
    ( 23, 'PRB',  170, 'Casper, WY',           '2022-09-01', NULL),
    ( 24, 'PRB',  171, 'Gillette, WY',         '2022-09-01', NULL),
    ( 25, 'PRB',  218, 'Buffalo, WY',          '2022-09-01', NULL),
    ( 26, 'PRB',  240, 'Moorcroft, WY',        '2022-09-01', NULL),
    ( 27, 'PRB',  256, 'Glenrock, WY',         '2026-07-01', NULL),
    ( 28, 'I80W', 101, 'Sidney, NE',           '2019-01-01', NULL),
    ( 29, 'I80W', 102, 'Ogallala, NE',         '2019-01-01', NULL),
    ( 30, 'I80W', 103, 'Kimball, NE',          '2019-01-01', NULL),
    ( 31, 'I80W', 105, 'North Platte, NE',     '2019-01-01', NULL),
    ( 32, 'I80W', 106, 'Cheyenne, WY',         '2019-01-01', NULL),
    ( 33, 'I80W', 113, 'Wamsutter, WY',        '2019-01-01', NULL),
    ( 34, 'I80W', 115, 'Rawlins, WY',          '2019-01-01', NULL),
    ( 35, 'I80W', 128, 'Evanston, WY',         '2019-01-01', NULL),
    ( 36, 'I80W', 145, 'Paxton, NE',           '2019-01-01', NULL),
    ( 37, 'I80W', 151, 'Pine Bluffs, WY',      '2019-01-01', NULL),
    ( 38, 'I80W', 195, 'Green River, WY',      '2019-01-01', NULL),
    ( 39, 'I80W', 200, 'Laramie, WY',          '2019-01-01', NULL),
    ( 40, 'I80W', 210, 'Rock Springs, WY',     '2019-01-01', NULL),
    ( 41, 'I80W', 211, 'Salt Lake City, UT',   '2019-01-01', NULL),
    ( 42, 'I80W', 228, 'Big Springs, NE',      '2019-01-01', NULL),
    ( 43, 'I80E', 109, 'Kearney, NE',          '2019-01-01', NULL),
    ( 44, 'I80E', 125, 'Williamsburg, IA',     '2019-01-01', NULL),
    ( 45, 'I80E', 139, 'Cozad, NE',            '2019-01-01', NULL),
    ( 46, 'I80E', 143, 'Gretna, NE',           '2019-01-01', NULL),
    ( 47, 'I80E', 150, 'Newton, IA',           '2019-01-01', NULL),
    ( 48, 'I80E', 153, 'Aurora, NE',           '2019-01-01', NULL),
    ( 49, 'I80E', 154, 'Gothenburg, NE',       '2019-01-01', NULL),
    ( 50, 'I80E', 156, 'Stuart, IA',           '2019-01-01', NULL),
    ( 51, 'I80E', 167, 'Lincoln, NE',          '2019-01-01', NULL),
    ( 52, 'I80E', 173, 'Omaha, NE',            '2019-01-01', NULL),
    ( 53, 'I80E', 180, 'Altoona, IA',          '2019-01-01', NULL),
    ( 54, 'I80E', 181, 'Greenwood, NE',        '2019-01-01', '2026-08-31'),
    ( 55, 'I80E', 183, 'Lexington, NE',        '2019-01-01', NULL),
    ( 56, 'I80E', 188, 'Davenport, IA',        '2019-01-01', NULL),
    ( 57, 'I80E', 220, 'Grand Island, NE',     '2019-01-01', NULL),
    ( 58, 'I80E', 232, 'Avoca, IA',            '2019-01-01', NULL),
    ( 59, 'I80E', 236, 'York, NE',             '2019-06-27', NULL),
    ( 60, 'I80E', 249, 'Grinnell, IA',         '2023-07-03', NULL),
    ( 61, 'I80E', 252, 'Adair, IA',            '2024-06-13', '2024-09-30'),
    ( 62, 'I80E', 253, 'Council Bluffs, IA',   '2024-10-28', NULL),
    ( 63, 'I70',  111, 'Oak Grove, MO',        '2020-02-01', NULL),
    ( 64, 'I70',  114, 'Kingdom City, MO',     '2020-02-01', NULL),
    ( 65, 'I70',  120, 'Goodland, KS',         '2020-02-01', NULL),
    ( 66, 'I70',  121, 'Abilene, KS',          '2020-02-01', NULL),
    ( 67, 'I70',  124, 'Salina, UT',           '2020-02-01', NULL),
    ( 68, 'I70',  131, 'Hays, KS',             '2020-02-01', NULL),
    ( 69, 'I70',  132, 'Grand Junction, CO',   '2020-02-01', NULL),
    ( 70, 'I70',  134, 'Green River, UT',      '2020-02-01', NULL),
    ( 71, 'I70',  140, 'WaKeeney, KS',         '2020-02-01', NULL),
    ( 72, 'I70',  172, 'Limon, CO',            '2020-02-01', NULL),
    ( 73, 'I70',  175, 'Russell, KS',          '2020-02-01', NULL),
    ( 74, 'I70',  187, 'Boonville, MO',        '2020-02-01', NULL),
    ( 75, 'I70',  190, 'Burlington, CO',       '2020-02-01', NULL),
    ( 76, 'I70',  194, 'Rifle, CO',            '2020-02-01', NULL),
    ( 77, 'I70',  212, 'Wheat Ridge, CO',      '2020-02-01', NULL),
    ( 78, 'I70',  215, 'Junction City, KS',    '2020-02-01', NULL),
    ( 79, 'I70',  224, 'Topeka, KS',           '2020-02-01', NULL),
    ( 80, 'I70',  235, 'Oakley, KS',           '2020-02-01', NULL),
    ( 81, 'I70',  246, 'Colby, KS',            '2022-11-24', NULL),
    ( 82, 'I70',  248, 'Salina, KS',           '2023-03-17', NULL),
    ( 83, 'I70',  250, 'Fruita, CO',           '2023-11-09', NULL),
    ( 84, 'DAK',  116, 'Murdo, SD',            '2023-05-01', NULL),
    ( 85, 'DAK',  118, 'Onawa, IA',            '2023-05-01', NULL),
    ( 86, 'DAK',  127, 'Mitchell, SD',         '2023-05-01', NULL),
    ( 87, 'DAK',  135, 'Rapid City, SD',       '2023-05-01', NULL),
    ( 88, 'DAK',  141, 'Sioux City, IA',       '2023-05-01', NULL),
    ( 89, 'DAK',  142, 'Missouri Valley, IA',  '2023-05-01', NULL),
    ( 90, 'DAK',  144, 'Chamberlain, SD',      '2023-05-01', NULL),
    ( 91, 'DAK',  160, 'South Sioux City, NE', '2023-05-01', NULL),
    ( 92, 'DAK',  207, 'Spearfish, SD',        '2023-05-01', NULL),
    ( 93, 'DAK',  227, 'Sioux Falls, SD',      '2023-05-01', NULL),
    ( 94, 'DAK',  244, 'Wall, SD',             '2023-05-01', NULL),
    ( 95, 'DAK',  245, 'Brookings, SD',        '2023-05-01', NULL),
    ( 96, 'DAK',  254, 'Watertown, SD',        '2025-02-21', NULL),
    ( 97, 'SOPL', 161, 'Newton, KS',           '2026-07-01', NULL),
    ( 98, 'SOPL', 178, 'El Reno, OK',          '2024-03-01', NULL),
    ( 99, 'SOPL', 182, 'Clinton, OK',          '2024-03-01', NULL),
    (100, 'SOPL', 196, 'Garden City, KS',      '2024-03-01', NULL),
    (101, 'SOPL', 197, 'Guymon, OK',           '2024-03-01', NULL),
    (102, 'SOPL', 202, 'Wichita, KS',          '2024-03-01', NULL),
    (103, 'SOPL', 213, 'Pratt, KS',            '2024-03-01', NULL),
    (104, 'SOPL', 216, 'Sayre, OK',            '2024-03-01', NULL),
    (105, 'SOPL', 222, 'Dodge City, KS',       '2024-03-01', NULL),
    (106, 'SOPL', 234, 'McPherson, KS',        '2026-07-01', NULL),
    (107, 'SOPL', 239, 'Liberal, KS',          '2024-03-01', NULL),
    (108, 'SOPL', 255, 'Lamar, CO',            '2026-03-16', NULL);

-- Agreements tab
CREATE TEMPORARY TABLE wb_agreement
    (sheet_row int, agreement_no text, customer_no char(6), fleet text, rep text, signed date,
     start_date date, end_date date, t2_at int, t3_at int, appr text, notes text) ON COMMIT DROP;
INSERT INTO wb_agreement
    (sheet_row, agreement_no, customer_no, fleet, rep, signed,
     start_date, end_date, t2_at, t3_at, appr, notes) VALUES
    ( 2, 'FA-23-031', '013480', 'Mitchell Pass Ready Mix',                    'HSE', '2023-03-10', '2023-04-01', NULL,          NULL,   NULL, 'BR', NULL),
    ( 3, 'FA-23-032', '006366', 'Frenchman Creek Feeders',                    'HSE', '2023-09-15', '2023-10-01', NULL,          NULL,   NULL, 'BR', NULL),
    ( 4, 'FA-24-012', '010851', 'Spanish Peaks Moving',                       'JM',  '2024-03-15', '2024-04-01', '2026-03-31',  NULL,   NULL, 'BR', 'acct closed'),
    ( 5, 'FA-24-013', '005024', 'Niobrara Grain Haulers',                     'AA',  '2024-04-12', '2024-05-01', NULL,          NULL,   NULL, 'JP', 'runs till somebody cancels'),
    ( 6, 'FA-24-016', '007429', 'Arikaree Cattle Transport',                  'JM',  '2024-08-08', '2024-09-01', NULL,          NULL,   NULL, 'BR', NULL),
    ( 7, 'FA-24-018', '008694', 'Western Trails Charter Coach',               'HSE', '2024-08-08', '2024-08-15', NULL,          NULL,   NULL, 'JP', NULL),
    ( 8, 'FA-24-019', '009561', 'Prairie Dog Courier',                        'AA',  '2024-10-25', '2024-11-01', '2026-08-31',  NULL,   NULL, 'BR', 'sold to a competitor, ended early'),
    ( 9, 'FA-25-003', '004423', 'Pumpkin Creek Livestock Hauling LLC',        'JM',  '2024-12-12', '2025-01-01', '2025-12-31',  NULL,   NULL, 'JP', NULL),
    (10, 'FA-25-004', '006004', 'Loess Hills Express Inc',                    'SW',  '2024-12-20', '2025-01-01', '2026-12-31', 80000, 160000, 'JP', NULL),
    (11, 'FA-25-007', '013245', 'High Line Courier',                          'JM',  '2024-12-27', '2025-01-15', NULL,          NULL,   NULL, 'BR', NULL),
    (12, 'FA-25-010', '008479', 'Lonetree Building Supply',                   'JM',  '2025-01-10', '2025-02-01', NULL,          NULL,   NULL, 'BR', NULL),
    (13, 'FA-25-011', '005292', 'North Table Carriers Inc',                   'JM',  '2025-02-21', '2025-03-01', '2026-02-28',  NULL,   NULL, 'BR', NULL),
    (14, 'FA-25-012', '005567', 'Box Elder Tank Lines',                       'JM',  '2025-03-19', '2025-04-01', '2027-03-31', 50000, 100000, 'JP', NULL),
    (15, 'FA-25-013', '011863', 'Antelope Hills Energy Services',             'AA',  '2025-04-11', '2025-05-01', NULL,          NULL,   NULL, 'BR', NULL),
    (16, 'FA-25-014', '010696', 'Purgatoire Freight Systems',                 'JM',  '2025-05-16', '2025-06-01', '2026-05-31',  NULL,   NULL, 'BR', NULL),
    (17, 'FA-25-015', '006656', 'Big Dry Transport',                          'JM',  '2025-05-22', '2025-06-01', '2026-05-31',  NULL,   NULL, 'JP', NULL),
    (18, 'FA-25-017', '004330', 'Platte Bend Refrigerated Inc',               'SW',  '2025-06-06', '2025-07-01', '2027-06-30', 60000, 120000, 'JP', '2 yr. Covers the terminals too unless they have their own'),
    (19, 'FA-25-020', '009762', 'Bitter Creek Hauling',                       'JM',  '2025-06-17', '2025-07-01', '2026-06-30',  NULL,   NULL, 'BR', NULL),
    (20, 'FA-25-023', '009665', 'Sweetwater Crude Transport',                 'JM',  '2025-07-07', '2025-08-01', '2027-07-31', 45000,  90000, 'JP', NULL),
    (21, 'FA-25-025', '014036', 'Smoky Valley Motor Freight - Western Slope', 'AA',  '2025-07-25', '2025-08-01', '2026-07-31',  NULL,   NULL, 'BR', 'goes back on the Salina deal when this runs out'),
    (22, 'FA-25-026', '012735', 'Floyd River Pork Haulers',                   'SW',  '2025-07-25', '2025-08-01', '2026-07-31',  NULL,   NULL, 'BR', NULL),
    (23, 'FA-25-027', '005820', 'Medicine Bow Heavy Haul',                    'JM',  '2025-08-19', '2025-09-01', '2026-08-31',  NULL,   NULL, 'BR', NULL),
    (24, 'FA-25-028', '008918', 'Sugar Valley Beet Haulers',                  'JM',  '2025-08-21', '2025-09-01', '2026-02-28',  NULL,   NULL, 'JP', 'campaign only'),
    (25, 'FA-25-029', '004730', 'Dismal River Transport Co',                  'JM',  '2025-09-01', '2025-10-01', '2027-09-30', 40000,  90000, 'JP', NULL),
    (26, 'FA-25-032', '011628', 'Grand Prairie Auto Transport',               'AA',  '2025-09-12', '2025-10-01', '2026-09-30',  NULL,   NULL, 'BR', NULL),
    (27, 'FA-25-033', '013372', 'Cache Fork Beverage',                        'JM',  '2025-09-18', '2025-10-01', '2026-09-30',  NULL,   NULL, 'BR', NULL),
    (28, 'FA-25-035', '012483', 'Big Sioux Package Co',                       'SW',  '2025-10-10', '2025-11-01', '2027-10-31', 60000, 110000, 'JP', NULL),
    (29, 'FA-25-037', '007683', 'Whetstone Milk Haulers',                     'SW',  '2025-10-23', '2025-11-01', '2026-10-31',  NULL,   NULL, 'BR', NULL),
    (30, 'FA-25-040', '005132', 'Crow Butte Logistics',                       'JM',  '2025-11-06', '2025-12-01', '2026-11-30',  NULL,   NULL, 'BR', NULL),
    (31, 'FA-25-043', '010292', 'Wasatch Foods Distribution',                 'JM',  '2025-11-06', '2025-12-01', '2026-11-30',  NULL,   NULL, 'JP', NULL),
    (32, 'FA-25-046', '008199', 'Walnut Creek Grain Transport',               'AA',  '2025-11-14', '2025-12-01', '2026-11-30',  NULL,   NULL, 'BR', NULL),
    (33, 'FA-26-002', '004423', 'Pumpkin Creek Livestock Hauling LLC',        'JM',  '2025-12-05', '2026-01-01', '2026-12-31',  NULL,   NULL, 'BR', NULL),
    (34, 'FA-26-003', '007131', 'Sawlog Flatbed LLC',                         'AA',  '2025-12-09', '2026-01-01', '2026-12-31',  NULL,   NULL, 'BR', NULL),
    (35, 'FA-26-004', '012923', 'Raccoon River Dedicated',                    'SW',  '2025-12-12', '2026-01-01', '2026-12-31',  NULL,   NULL, 'BR', NULL),
    (36, 'FA-26-005', '009361', 'Big Blue Van & Storage',                     'SW',  '2025-12-15', '2026-01-01', '2026-12-31',  NULL,   NULL, 'BR', NULL),
    (37, 'FA-26-006', '010500', 'Sand Wash Drilling Fluids',                  'JM',  '2025-12-17', '2026-01-01', '2026-12-31',  NULL,   NULL, 'JP', NULL),
    (38, 'FA-26-007', '005702', 'Smoky Valley Motor Freight',                 'AA',  '2025-12-19', '2026-01-01', '2027-12-31', 75000, 150000, 'JP', NULL),
    (39, 'FA-26-008', '011058', 'Saline River Steel Haulers',                 'AA',  '2025-12-19', '2026-01-01', '2026-12-31',  NULL,   NULL, 'BR', NULL),
    (40, 'FA-26-011', '005440', 'Republican Valley Freight',                  'AA',  '2025-12-23', '2026-01-01', '2026-12-31',  NULL,   NULL, 'BR', NULL),
    (41, 'FA-26-014', '014200', 'Loess Hills Express - Dedicated',            'SW',  '2025-12-26', '2026-01-01', '2026-12-31',  NULL,   NULL, 'BR', NULL),
    (42, 'FA-26-017', '014286', 'Box Elder Tank Lines - Crude',               'JM',  '2026-01-07', '2026-02-01', '2027-01-31',  NULL,   NULL, 'BR', NULL),
    (43, 'FA-26-018', '012086', 'Beaver Flat Produce',                        'AA',  '2026-01-08', '2026-02-01', '2027-01-31',  NULL,   NULL, 'BR', NULL),
    (44, 'FA-26-019', '006204', 'Tongue River Oilfield Services',             'JM',  '2026-01-15', '2026-02-01', '2027-01-31',  NULL,   NULL, 'BR', NULL),
    (45, 'FA-26-022', '010054', 'Uinta Reefer Lines',                         'JM',  '2026-01-26', '2026-02-01', '2027-01-31', 50000,   NULL, 'JP', NULL),
    (46, 'FA-26-023', '005292', 'North Table Carriers Inc',                   'JM',  '2026-02-13', '2026-03-01', '2027-02-28',  NULL,   NULL, 'JP', NULL),
    (47, 'FA-26-024', '009094', 'Elkhorn Poultry Express',                    'SW',  '2026-02-16', '2026-03-01', '2028-02-29', 35000,   NULL, 'JP', NULL),
    (48, 'FA-26-027', '012378', 'Yellowstone Breaks Lumber',                  'JM',  '2026-03-16', '2026-04-01', '2027-03-31',  NULL,   NULL, 'BR', NULL),
    (49, 'FA-26-030', '013937', 'Platte Bend Refrigerated - Council Bluffs',  'SW',  '2026-03-17', '2026-04-01', '2027-03-31',  NULL,   NULL, 'JP', 'own deal, not on the Lexington agreement'),
    (50, 'FA-26-031', '007909', 'Bear Butte Carriers',                        'SW',  '2026-03-26', '2026-04-01', '2027-03-31',  NULL,   NULL, 'BR', NULL),
    (51, 'FA-26-033', '006859', 'Cimarron Bend Trucking',                     'AA',  '2026-04-03', '2026-05-01', '2027-04-30', 30000,   NULL, 'JP', NULL),
    (52, 'FA-26-034', '011324', 'Nodaway Valley Express',                     'AA',  '2026-04-10', '2026-05-01', '2027-04-30',  NULL,   NULL, 'BR', NULL),
    (53, 'FA-26-035', '013640', 'Lawrence Fork Custom Harvest',               'JM',  '2026-05-01', '2026-05-15', '2026-11-30',  NULL,   NULL, 'BR', 'harvest run, TX to MT'),
    (54, 'FA-26-036', '010696', 'Purgatoire Freight Systems',                 'JM',  '2026-05-08', '2026-06-01', '2027-05-31',  NULL,   NULL, 'BR', NULL),
    (55, 'FA-26-037', '006656', 'Big Dry Transport',                          'JM',  '2026-05-15', '2026-06-01', '2027-05-31',  NULL,   NULL, 'BR', NULL),
    (56, 'FA-26-040', '013108', 'Skunk River Bulk',                           'SW',  '2026-05-22', '2026-06-01', '2027-05-31',  NULL,   NULL, 'BR', NULL),
    (57, 'FA-26-041', '009762', 'Bitter Creek Hauling',                       'JM',  '2026-06-19', '2026-07-01', '2027-06-30',  NULL,   NULL, 'BR', NULL),
    (58, 'FA-26-043', '012735', 'Floyd River Pork Haulers',                   'SW',  '2026-07-03', '2026-08-01', '2027-07-31',  NULL,   NULL, 'BR', NULL),
    (59, 'FA-26-045', '008918', 'Sugar Valley Beet Haulers',                  'JM',  '2026-08-07', '2026-09-01', '2027-02-28',  NULL,   NULL, 'JP', 'campaign only'),
    (60, 'FA-26-046', '005820', 'Medicine Bow Heavy Haul',                    'JM',  '2026-08-24', '2026-09-01', '2027-08-31',  NULL,   NULL, 'JP', NULL),
    (61, 'FA-26-048', '011628', 'Grand Prairie Auto Transport',               'AA',  '2026-09-04', '2026-10-01', '2027-09-30',  NULL,   NULL, 'BR', NULL),
    (62, 'FA-26-049', '013372', 'Cache Fork Beverage',                        'JM',  '2026-09-22', '2026-10-01', '2027-09-30',  NULL,   NULL, 'BR', NULL),
    (63, 'FA-26-052', '007683', 'Whetstone Milk Haulers',                     'SW',  '2026-10-16', '2026-11-01', '2027-10-31',  NULL,   NULL, 'BR', NULL),
    (64, 'FA-26-053', '008199', 'Walnut Creek Grain Transport',               'AA',  '2026-11-02', '2026-12-01', '2027-11-30',  NULL,   NULL, 'JP', NULL),
    (65, 'FA-27-001', '007131', 'Sawlog Flatbed LLC',                         'AA',  '2026-10-21', '2027-01-01', '2027-12-31',  NULL,   NULL, 'BR', NULL),
    (66, 'FA-27-002', '004423', 'Pumpkin Creek Livestock Hauling LLC',        'JM',  '2026-10-29', '2027-01-01', '2027-12-31',  NULL,   NULL, 'JP', NULL),
    (67, 'FA-27-003', '006004', 'Loess Hills Express Inc',                    'SW',  NULL,         '2027-01-01', '2028-12-31', 80000, 160000, NULL, 'renewal, waiting on JP signature'),
    (68, 'FA-27-004', '011058', 'Saline River Steel Haulers',                 'AA',  '2026-11-05', '2027-01-01', '2027-12-31',  NULL,   NULL, 'JP', NULL);

-- Discounts tab
CREATE TEMPORARY TABLE wb_discount
    (sheet_row int, agreement_no text, customer_no char(6), product text, location text,
     t1 text, t2 text, t3 text, from_date date, to_date date, keyed_by text, keyed date,
     notes text) ON COMMIT DROP;
INSERT INTO wb_discount
    (sheet_row, agreement_no, customer_no, product, location,
     t1, t2, t3, from_date, to_date, keyed_by, keyed, notes) VALUES
    (  2, 'FA-23-031', '013480', 'DSL',     'HOME', '-24',       NULL,        NULL,       NULL,         '2024-12-31', 'BR', '2023-03-10', NULL),
    (  3, 'FA-23-031', '013480', 'DSL',     'HOME', '-27',       NULL,        NULL,       '2025-01-01', NULL,         'BR', '2024-12-27', NULL),
    (  4, 'FA-23-031', '013480', 'DSL',     '104',  '-32',       NULL,        NULL,       '2025-01-01', NULL,         'BR', '2024-12-26', NULL),
    (  5, 'FA-23-032', '006366', 'DSL',     '102',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2023-09-15', NULL),
    (  6, 'FA-23-032', '006366', 'DSL',     '228',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2023-09-15', NULL),
    (  7, 'FA-23-032', '006366', 'DSL',     '242',  '-27.5',     NULL,        NULL,       '2025-06-01', NULL,         'JP', '2025-05-27', NULL),
    (  8, 'FA-24-012', '010851', 'DSL',     'FRNT', '-20',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-03-15', NULL),
    (  9, 'FA-24-013', '005024', 'DSL',     'ALL',  '-25',       NULL,        NULL,       NULL,         '2025-12-31', 'BR', '2024-04-12', NULL),
    ( 10, 'FA-24-013', '005024', 'DSL',     'ALL',  '-28',       NULL,        NULL,       '2026-01-01', NULL,         'BR', '2025-12-31', NULL),
    ( 11, 'FA-24-013', '005024', 'DSL',     'DAK',  '-31',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-04-12', NULL),
    ( 12, 'FA-24-013', '005024', 'DSL',     '136',  '-36',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-04-12', NULL),
    ( 13, 'FA-24-016', '007429', '#2',      'ALL',  '-26',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-08-09', NULL),
    ( 14, 'FA-24-016', '007429', '#2',      'I70',  '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-08-08', NULL),
    ( 15, 'FA-24-016', '007429', 'DSL',     'HOME', '-33',       NULL,        NULL,       '2026-04-01', NULL,         'BR', '2026-03-26', NULL),
    ( 16, 'FA-24-018', '008694', 'DSL',     'ALL',  '-24',       NULL,        NULL,       NULL,         NULL,         'JP', '2024-08-08', NULL),
    ( 17, 'FA-24-018', '008694', 'DSL',     'HOME', '-30',       NULL,        NULL,       NULL,         NULL,         'JP', '2024-08-08', NULL),
    ( 18, 'FA-24-018', '008694', 'UNL',     'HOME', '-7',        NULL,        NULL,       NULL,         NULL,         'BR', '2024-08-09', NULL),
    ( 19, 'FA-24-019', '009561', 'DSL',     'I70',  '-26',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-10-25', NULL),
    ( 20, 'FA-24-019', '009561', 'UNL',     'I70',  '-8',        NULL,        NULL,       NULL,         NULL,         'BR', '2024-10-25', NULL),
    ( 21, 'FA-25-003', '004423', '#2',      'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-12-12', NULL),
    ( 22, 'FA-25-003', '004423', '#2',      'HOME', '-36',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-12-13', NULL),
    ( 23, 'FA-25-003', '004423', 'DEF',     'ALL',  '-25',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-12-13', NULL),
    ( 24, 'FA-25-004', '006004', 'DSL',     'ALL',  '-37',       '-41',       '-45',      NULL,         NULL,         'BR', '2024-12-20', NULL),
    ( 25, 'FA-25-004', '006004', 'DSL',     'I80E', '-46/+8',    '-49/+7',    '-52/+6',   NULL,         NULL,         'BR', '2024-12-20', NULL),
    ( 26, 'FA-25-004', '006004', 'RFR',     'ALL',  '-30',       '-32',       '-34',      NULL,         NULL,         'BR', '2024-12-20', NULL),
    ( 27, 'FA-25-004', '006004', 'DEF',     'ALL',  '-36',       NULL,        NULL,       NULL,         NULL,         'BR', '2024-12-20', NULL),
    ( 28, 'FA-25-004', '006004', 'DSL',     'DAK',  '-42',       '-45',       '-48',      '2026-03-01', NULL,         'BR', '2026-02-23', NULL),
    ( 29, 'FA-25-007', '013245', 'UNL',     'FRNT', '-9',        NULL,        NULL,       NULL,         NULL,         'BR', '2024-12-27', NULL),
    ( 30, 'FA-25-007', '013245', 'DSL',     'FRNT', '-25',       NULL,        NULL,       NULL,         '2026-04-30', 'JP', '2024-12-27', NULL),
    ( 31, 'FA-25-007', '013245', 'DSL',     'FRNT', '-27',       NULL,        NULL,       '2026-05-01', NULL,         'BR', '2026-04-24', NULL),
    ( 32, 'FA-25-010', '008479', 'DSL',     'FRNT', '-22',       NULL,        NULL,       NULL,         NULL,         'JP', '2025-01-10', NULL),
    ( 33, 'FA-25-010', '008479', 'UNL',     'FRNT', '-8',        NULL,        NULL,       NULL,         NULL,         'BR', '2025-01-10', NULL),
    ( 34, 'FA-25-011', '005292', 'DSL',     'ALL',  '-31',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-02-21', NULL),
    ( 35, 'FA-25-011', '005292', 'DSL',     'FRNT', '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-02-21', NULL),
    ( 36, 'FA-25-012', '005567', 'DSL',     'ALL',  '-36',       '-39',       '-42',      NULL,         NULL,         'BR', '2025-03-20', NULL),
    ( 37, 'FA-25-012', '005567', 'DSL',     'FRNT', '+8.5',      '+7.75',     '+7',       NULL,         NULL,         'BR', '2025-03-19', NULL),
    ( 38, 'FA-25-012', '005567', 'DSL',     'I80W', '+9',        '+8',        '+7',       NULL,         '2026-08-31', 'BR', '2025-03-21', NULL),
    ( 39, 'FA-25-012', '005567', 'DSL',     'I80W', '+8.5',      '+7.5',      '+6.5',     '2026-09-01', NULL,         'BR', '2026-08-28', NULL),
    ( 40, 'FA-25-012', '005567', 'DEF',     'ALL',  '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-03-19', NULL),
    ( 41, 'FA-25-012', '005567', 'DSL',     '107',  '+5',        '+4.5',      '+4',       NULL,         NULL,         'BR', '2025-03-19', NULL),
    ( 42, 'FA-25-013', '011863', 'DSL/RFR', 'SOPL', '-29',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-04-11', NULL),
    ( 43, 'FA-25-013', '011863', 'UNL',     'SOPL', '-6',        NULL,        NULL,       NULL,         NULL,         'BR', '2025-04-11', NULL),
    ( 44, 'FA-25-014', '010696', 'DSL',     'FRNT', '-36',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-05-16', NULL),
    ( 45, 'FA-25-014', '010696', 'DSL',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-05-16', NULL),
    ( 46, 'FA-25-015', '006656', 'DSL',     'ALL',  '-28',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-05-23', NULL),
    ( 47, 'FA-25-017', '004330', 'DSL',     'ALL',  '-38',       '-42',       '-46',      NULL,         NULL,         'BR', '2025-06-06', NULL),
    ( 48, 'FA-25-017', '004330', 'RFR',     'ALL',  '-30',       '-33',       '-36',      NULL,         NULL,         'BR', '2025-06-06', NULL),
    ( 49, 'FA-25-017', '004330', 'DSL',     'I80W', '-44/+9',    '-47/+8',    '-50/+7',   NULL,         '2026-05-31', 'BR', '2025-06-06', NULL),
    ( 50, 'FA-25-017', '004330', 'DSL',     'I80W', '-46/+8.5',  '-49/+7.5',  '-52/+6.5', '2026-06-01', NULL,         'BR', '2026-05-26', 'reworked after the spring bid'),
    ( 51, 'FA-25-017', '004330', 'DSL',     'I80E', '-44/+9',    '-47/+8',    '-50/+7',   NULL,         NULL,         'BR', '2025-06-06', NULL),
    ( 52, 'FA-25-017', '004330', 'RFR',     'I80E', '-34',       '-37',       '-40',      NULL,         NULL,         'BR', '2025-06-06', NULL),
    ( 53, 'FA-25-017', '004330', 'DEF',     'ALL',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-06-06', NULL),
    ( 54, 'FA-25-017', '004330', 'DSL',     '183',  '+5.5',      '+5',        '+4.5',     NULL,         NULL,         'BR', '2025-06-06', 'home yard'),
    ( 55, 'FA-25-017', '004330', 'DSL',     '212',  'N/D',       NULL,        NULL,       '2026-02-01', NULL,         'JP', '2026-01-28', NULL),
    ( 56, 'FA-25-020', '009762', 'DSL',     'I80W', '-33',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-06-18', NULL),
    ( 57, 'FA-25-023', '009665', 'DSL',     'ALL',  '-34',       '-37',       '-40',      NULL,         NULL,         'BR', '2025-07-07', NULL),
    ( 58, 'FA-25-023', '009665', 'DSL',     'I80W', '+8',        '+7',        '+6',       NULL,         NULL,         'BR', '2025-07-08', NULL),
    ( 59, 'FA-25-023', '009665', 'DSL',     'PRB',  '+8.5',      '+7.5',      '+6.5',     NULL,         NULL,         'BR', '2025-07-08', NULL),
    ( 60, 'FA-25-023', '009665', 'DEF',     'ALL',  '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-07-08', NULL),
    ( 61, 'FA-25-023', '009665', 'DSL',     '115',  '+5',        '+4.5',      '+4',       NULL,         NULL,         'BR', '2025-07-07', NULL),
    ( 62, 'FA-25-023', '009665', 'DSL',     '211',  '-40',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-07-07', NULL),
    ( 63, 'FA-25-025', '014036', 'DSL',     'ALL',  '-37',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-07-25', NULL),
    ( 64, 'FA-25-025', '014036', 'DSL',     'I70',  '-42',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-07-25', NULL),
    ( 65, 'FA-25-025', '014036', 'DEF',     'ALL',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-07-25', NULL),
    ( 66, 'FA-25-026', '012735', 'DSL',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-07-25', NULL),
    ( 67, 'FA-25-026', '012735', 'DSL',     'DAK',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-07-25', NULL),
    ( 68, 'FA-25-027', '005820', 'DSL',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-08-20', NULL),
    ( 69, 'FA-25-027', '005820', 'DSL',     'PRB',  '-38',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-08-20', NULL),
    ( 70, 'FA-25-028', '008918', 'DSL',     'HOME', '-40',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-08-21', NULL),
    ( 71, 'FA-25-029', '004730', 'DSL',     'ALL',  '-35',       '-39',       '-43',      NULL,         NULL,         'BR', '2025-09-01', NULL),
    ( 72, 'FA-25-029', '004730', 'DSL',     'I80W', '+9',        '+8',        '+7',       NULL,         NULL,         'BR', '2025-09-03', NULL),
    ( 73, 'FA-25-029', '004730', 'DSL',     'HOME', '+8',        '+7',        '+6',       NULL,         NULL,         'BR', '2025-09-03', NULL),
    ( 74, 'FA-25-029', '004730', 'DEF',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-09-03', NULL),
    ( 75, 'FA-25-029', '004730', 'DSL',     '105',  '+6',        '+5.5',      '+5',       NULL,         NULL,         'BR', '2025-09-01', NULL),
    ( 76, 'FA-25-029', '004730', 'RFR',     'ALL',  '-22',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-09-02', NULL),
    ( 77, 'FA-25-032', '011628', 'DSL',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-09-12', NULL),
    ( 78, 'FA-25-033', '013372', 'DSL',     'FRNT', '-29',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-09-19', NULL),
    ( 79, 'FA-25-035', '012483', 'DSL',     'ALL',  '-36',       '-39',       '-42',      NULL,         NULL,         'BR', '2025-10-10', NULL),
    ( 80, 'FA-25-035', '012483', 'DSL',     'DAK',  '-43/+9',    '-46/+8',    '-49/+7',   NULL,         NULL,         'BR', '2025-10-10', NULL),
    ( 81, 'FA-25-035', '012483', 'DEF',     'ALL',  '-34',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-10-10', NULL),
    ( 82, 'FA-25-035', '012483', 'UNL',     'DAK',  '-8',        NULL,        NULL,       NULL,         NULL,         'BR', '2025-10-10', NULL),
    ( 83, 'FA-25-035', '012483', 'DSL',     '227',  '+5.5',      '+5',        '+4.5',     NULL,         NULL,         'BR', '2025-10-10', NULL),
    ( 84, 'FA-25-035', '012483', 'DSL',     '135',  'N/D',       NULL,        NULL,       NULL,         '2026-09-30', 'BR', '2025-10-10', NULL),
    ( 85, 'FA-25-035', '012483', 'DSL',     '135',  '-40',       NULL,        NULL,       '2026-10-01', NULL,         'BR', '2026-09-25', NULL),
    ( 86, 'FA-25-037', '007683', 'DSL',     'DAK',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-10-23', NULL),
    ( 87, 'FA-25-037', '007683', 'DEF',     'DAK',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-10-24', NULL),
    ( 88, 'FA-25-040', '005132', 'DSL',     'ALL',  '-33',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-11-07', NULL),
    ( 89, 'FA-25-040', '005132', 'DSL',     'HOME', '-40/+10',   NULL,        NULL,       NULL,         NULL,         'JP', '2025-11-06', NULL),
    ( 90, 'FA-25-040', '005132', 'DSL',     'PRB',  '-37',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-11-06', NULL),
    ( 91, 'FA-25-040', '005132', 'DEF',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-11-06', NULL),
    ( 92, 'FA-25-043', '010292', 'DSL/RFR', 'I80W', '-38',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-11-07', NULL),
    ( 93, 'FA-25-043', '010292', 'DSL',     'I70',  '-35',       NULL,        NULL,       NULL,         NULL,         'JP', '2025-11-07', NULL),
    ( 94, 'FA-25-043', '010292', 'DSL',     '204',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-11-06', NULL),
    ( 95, 'FA-25-043', '010292', 'DEF',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'JP', '2025-11-07', NULL),
    ( 96, 'FA-25-046', '008199', 'DSL',     'ALL',  '-27',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-11-14', NULL),
    ( 97, 'FA-25-046', '008199', 'DSL',     'I70',  '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-11-14', NULL),
    ( 98, 'FA-25-046', '008199', 'DSL',     'SOPL', '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-11-14', NULL),
    ( 99, 'FA-26-002', '004423', 'DSL',     'ALL',  '-32',       NULL,        NULL,       NULL,         NULL,         'JP', '2025-12-05', NULL),
    (100, 'FA-26-002', '004423', 'DSL',     'HOME', '-38',       NULL,        NULL,       NULL,         '2026-07-31', 'BR', '2025-12-05', NULL),
    (101, 'FA-26-002', '004423', 'DSL',     'HOME', '-42',       NULL,        NULL,       '2026-08-01', NULL,         'BR', '2026-07-27', NULL),
    (102, 'FA-26-002', '004423', 'DEF',     'ALL',  '-27.5',     NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-05', NULL),
    (103, 'FA-26-002', '004423', 'DSL',     '243',  '+6',        NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-05', NULL),
    (104, 'FA-26-003', '007131', 'DSL',     'ALL',  '-31',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-09', NULL),
    (105, 'FA-26-003', '007131', 'DSL',     'SOPL', '-36',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-09', NULL),
    (106, 'FA-26-003', '007131', 'DSL',     'I70',  '-34',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-09', NULL),
    (107, 'FA-26-003', '007131', 'DEF',     'ALL',  '-26',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-11', NULL),
    (108, 'FA-26-004', '012923', 'DSL',     'I80E', '+8.5',      NULL,        NULL,       NULL,         '2026-06-30', 'BR', '2025-12-12', NULL),
    (109, 'FA-26-004', '012923', 'DSL',     'I80E', '+7.5',      NULL,        NULL,       '2026-07-01', NULL,         'BR', '2026-06-25', NULL),
    (110, 'FA-26-004', '012923', 'DSL',     'ALL',  '-33',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-12', NULL),
    (111, 'FA-26-004', '012923', 'DEF',     'ALL',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-12', NULL),
    (112, 'FA-26-004', '012923', 'DSL',     '180',  '+5',        NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-12', NULL),

… (the rest is in the original file)
```

## fleet\_model.sql

[Open the file](output/fleet_model.sql) · SQL code, 36 KB

```
-- =====================================================================================
-- File:     fleet_model.sql
-- Purpose:  Creates the fleet schema: fleet discount agreements, their tiers, rows and
--           rates, site groups and tier postings, with the nightly feed, the any-day
--           lookup and the renewal list.
-- Author:   Austin Alvarez
-- Date:     2026-11-10
-- Database: ltcapp, PostgreSQL 16. Standard DA-STD-04 rev 7. Rule numbers (R1 to R14) are
--           from fleet_agreement_requirements v1.2.
--
-- Run order: core, then this script, then fleet_load.sql. This script needs btree_gist,
-- which every ltcapp database already has. On a scratch database run
-- CREATE EXTENSION btree_gist; first (DA-STD-04 3.3).
--
-- What to call
--   A  fleet.v_nightly_feed
--   B  fleet.fn_discount_lookup('013881', 103, 'ULSD2', DATE '2026-11-09')
--   C  fleet.v_renewal
--   A and B both read fleet.fn_discount_on(date). The pricing rules are written there and
--   nowhere else.
--
-- DECISIONS
--  1. In force means approved, signed on or before the day, and inside the agreement's
--     dates. The signed-date test matters only when a deal is signed after it starts. The
--     feed could not have carried it before then, so the lookup does not claim it did.
--  2. The no-overlap rule (R1) covers approved agreements only. A draft renewal may overlap
--     the deal it replaces; approving it while they still overlap is refused.
--  3. A discount row with no end_date runs as long as its agreement. Pricing always checks
--     the agreement's dates as well as the row's, so ending an agreement stops its rows
--     with nothing else to update (R12).
--  4. Scope is not a column. site_id filled = one store, site_group_id filled = a group,
--     both empty = every store (DA-STD-04 2.7).
--  5. Rates are one row per tier, so five tiers (R9) is five rows and no change here.
--     Tier 1 is stored with a threshold of 0 so a posting can point at it. Agreements
--     without tiers have no agreement_tier rows.
--  6. A pricing method is a row in discount_type. Its two flags say which amounts its rates
--     carry. A method built from the same two amounts is one new code row. A method with a
--     new kind of amount needs a column on discount_rate, a flag, and a feed field.
--  7. tier_no in A and B is the tier the fleet is on, even when the row carries fewer rates
--     and the price came from a lower one (R10).
--  8. Only the buying account's own open and close dates are tested (R14). If a parent
--     account closes, its agreement still covers its open terminals until it is ended.
--  9. Tiers are posted to the agreement, as in the workbook. A renewal therefore starts on
--     tier 1 until its own first posting (R11).
-- 10. Renewal list: end dates from today (0 days left) through today + 60, both included.
-- 11. The workbook's "Replaces" column is not stored. In all 16 cases it is the same
--     account's previous agreement by date, so it can be worked out (DA-STD-04 2.7).
-- 12. site_group is a working table, not a code table: the desk maintains it, and it has a
--     rank and dated members.
-- 13. Each amount must be under $3.00. The desk thinks in cents, and this refuses 38 typed
--     for 0.38. The smallest figure in the workbook, 3.5 cents, would be caught too.
-- 14. core keeps only today's ownership_code and parent_customer_id. If a store changes
--     hands or an account changes parent, lookups for earlier days use the new value.
-- 15. "Today" is the session's current_date. Set the time zone on the feed job so the date
--     does not turn over early on a server that runs in UTC.
--
-- LEFT TO THE APPLICATION (DA-STD-04 4.1)
--  a. Save a discount row and its rates in one transaction. They are checked together at
--     commit, by trigger, because a half-priced row would reach the pumps.
--  b. Rates are not typed over (R12). End the old row and add a new one. Do not back-date
--     rows, end dates or tier postings: the lookup would stop matching what the feed sent.
--  c. Keep a row's dates inside its agreement's (R12). A row outside them prices nothing.
--  d. Thresholds should rise with tier number, and a row should not carry a rate for a tier
--     its agreement lacks. Such a rate is never reached.
--  e. Ask for a reason when the posted tier is not the one the gallons earned (R11).
--  f. Offer only fleet accounts (customer_type_code FLT). Agreements on others price nothing.
--  g. Billing lookups start at June 1, 2026. Before that there are no postings, so a tiered
--     agreement would come back at tier 1.
--  h. To stop an agreement that has not started, clear its approver and signed date. An end
--     date before the start is refused.
--  i. Group ranks are not dated. Renumbering to fit in a new group is safe. Changing the
--     order of existing groups changes lookups for past days.
-- =====================================================================================

BEGIN;

-- -------------------------------------------------------------------------------------
-- Schema
-- -------------------------------------------------------------------------------------
CREATE SCHEMA fleet;

-- -------------------------------------------------------------------------------------
-- Code tables
-- -------------------------------------------------------------------------------------
CREATE TABLE fleet.discount_type (
    discount_type_code      char(2)      NOT NULL,
    discount_type_name      varchar(40)  NOT NULL,
    uses_retail_minus_flag  char(1)      NOT NULL,
    uses_cost_plus_flag     char(1)      NOT NULL,
    sort_order              smallint     NOT NULL,
    active_flag             char(1)      NOT NULL DEFAULT 'Y'
);

-- -------------------------------------------------------------------------------------
-- Tables
-- -------------------------------------------------------------------------------------
CREATE TABLE fleet.site_group (
    site_group_id     bigint       GENERATED ALWAYS AS IDENTITY,
    site_group_code   varchar(8)   NOT NULL,
    site_group_name   varchar(60)  NOT NULL,
    rank_no           smallint     NOT NULL,
    established_date  date         NOT NULL,
    created_at        timestamptz  NOT NULL DEFAULT now(),
    created_by        varchar(63)  NOT NULL DEFAULT current_user,
    updated_at        timestamptz,
    updated_by        varchar(63)
);

CREATE TABLE fleet.site_group_member (
    site_group_member_id  bigint       GENERATED ALWAYS AS IDENTITY,
    site_group_id         bigint       NOT NULL,
    site_id               bigint       NOT NULL,
    effective_date        date         NOT NULL,
    end_date              date,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            varchar(63)  NOT NULL DEFAULT current_user,
    updated_at            timestamptz,
    updated_by            varchar(63)
);

CREATE TABLE fleet.agreement (
    agreement_id             bigint        GENERATED ALWAYS AS IDENTITY,
    agreement_no             varchar(12)   NOT NULL,
    customer_id              bigint        NOT NULL,
    rep_employee_id          bigint,
    effective_date           date          NOT NULL,
    end_date                 date,
    approved_by_employee_id  bigint,
    signed_date              date,
    note                     varchar(500),
    created_at               timestamptz   NOT NULL DEFAULT now(),
    created_by               varchar(63)   NOT NULL DEFAULT current_user,
    updated_at               timestamptz,
    updated_by               varchar(63)
);

CREATE TABLE fleet.agreement_tier (
    agreement_tier_id  bigint       GENERATED ALWAYS AS IDENTITY,
    agreement_id       bigint       NOT NULL,
    tier_no            smallint     NOT NULL,
    min_gallons        integer      NOT NULL,
    created_at         timestamptz  NOT NULL DEFAULT now(),
    created_by         varchar(63)  NOT NULL DEFAULT current_user,
    updated_at         timestamptz,
    updated_by         varchar(63)
);

CREATE TABLE fleet.tier_posting (
    tier_posting_id        bigint        GENERATED ALWAYS AS IDENTITY,
    agreement_id           bigint        NOT NULL,
    posted_date            date          NOT NULL,
    gallons_month          date          NOT NULL,
    gallons                integer       NOT NULL,
    tier_no                smallint      NOT NULL,
    posted_by_employee_id  bigint        NOT NULL,
    reason                 varchar(500),
    created_at             timestamptz   NOT NULL DEFAULT now(),
    created_by             varchar(63)   NOT NULL DEFAULT current_user,
    updated_at             timestamptz,
    updated_by             varchar(63)
);

CREATE TABLE fleet.discount (
    discount_id           bigint        GENERATED ALWAYS AS IDENTITY,
    agreement_id          bigint        NOT NULL,
    product_id            bigint        NOT NULL,
    site_group_id         bigint,
    site_id               bigint,
    discount_type_code    char(2)       NOT NULL,
    effective_date        date          NOT NULL,
    end_date              date,
    keyed_by_employee_id  bigint        NOT NULL,
    keyed_date            date          NOT NULL,
    note                  varchar(500),
    created_at            timestamptz   NOT NULL DEFAULT now(),
    created_by            varchar(63)   NOT NULL DEFAULT current_user,
    updated_at            timestamptz,
    updated_by            varchar(63)
);

CREATE TABLE fleet.discount_rate (
    discount_rate_id  bigint        GENERATED ALWAYS AS IDENTITY,
    discount_id       bigint        NOT NULL,
    tier_no           smallint      NOT NULL,
    retail_minus      numeric(9,4),
    cost_plus         numeric(9,4),
    created_at        timestamptz   NOT NULL DEFAULT now(),
    created_by        varchar(63)   NOT NULL DEFAULT current_user,
    updated_at        timestamptz,
    updated_by        varchar(63)
);

-- -------------------------------------------------------------------------------------
-- Constraints
-- -------------------------------------------------------------------------------------

-- Primary keys
ALTER TABLE fleet.discount_type     ADD CONSTRAINT discount_type_pk     PRIMARY KEY (discount_type_code);
ALTER TABLE fleet.site_group        ADD CONSTRAINT site_group_pk        PRIMARY KEY (site_group_id);
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_pk PRIMARY KEY (site_group_member_id);
ALTER TABLE fleet.agreement         ADD CONSTRAINT agreement_pk         PRIMARY KEY (agreement_id);
ALTER TABLE fleet.agreement_tier    ADD CONSTRAINT agreement_tier_pk    PRIMARY KEY (agreement_tier_id);
ALTER TABLE fleet.tier_posting      ADD CONSTRAINT tier_posting_pk      PRIMARY KEY (tier_posting_id);
ALTER TABLE fleet.discount          ADD CONSTRAINT discount_pk          PRIMARY KEY (discount_id);
ALTER TABLE fleet.discount_rate     ADD CONSTRAINT discount_rate_pk     PRIMARY KEY (discount_rate_id);

-- Unique
ALTER TABLE fleet.site_group     ADD CONSTRAINT site_group_code_uq         UNIQUE (site_group_code);
-- Deferrable so the desk can renumber groups in one transaction without a temporary rank.
ALTER TABLE fleet.site_group     ADD CONSTRAINT site_group_rank_no_uq      UNIQUE (rank_no) DEFERRABLE INITIALLY IMMEDIATE;
ALTER TABLE fleet.agreement      ADD CONSTRAINT agreement_no_uq            UNIQUE (agreement_no);
ALTER TABLE fleet.agreement_tier ADD CONSTRAINT agreement_tier_tier_no_uq  UNIQUE (agreement_id, tier_no);
ALTER TABLE fleet.agreement_tier ADD CONSTRAINT agreement_tier_min_gallons_uq UNIQUE (agreement_id, min_gallons);
ALTER TABLE fleet.tier_posting   ADD CONSTRAINT tier_posting_posted_date_uq UNIQUE (agreement_id, posted_date);
ALTER TABLE fleet.discount_rate  ADD CONSTRAINT discount_rate_tier_no_uq   UNIQUE (discount_id, tier_no);

-- Foreign keys
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_site_group_fk
    FOREIGN KEY (site_group_id) REFERENCES fleet.site_group (site_group_id);
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_site_fk
    FOREIGN KEY (site_id) REFERENCES core.site (site_id);
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_customer_fk
    FOREIGN KEY (customer_id) REFERENCES core.customer (customer_id);
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_rep_fk
    FOREIGN KEY (rep_employee_id) REFERENCES core.employee (employee_id);
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_approved_by_fk
    FOREIGN KEY (approved_by_employee_id) REFERENCES core.employee (employee_id);
ALTER TABLE fleet.agreement_tier ADD CONSTRAINT agreement_tier_agreement_fk
    FOREIGN KEY (agreement_id) REFERENCES fleet.agreement (agreement_id);
-- Two columns, so a fleet cannot be posted to a tier its agreement does not have.
ALTER TABLE fleet.tier_posting ADD CONSTRAINT tier_posting_agreement_tier_fk
    FOREIGN KEY (agreement_id, tier_no) REFERENCES fleet.agreement_tier (agreement_id, tier_no);
ALTER TABLE fleet.tier_posting ADD CONSTRAINT tier_posting_posted_by_fk
    FOREIGN KEY (posted_by_employee_id) REFERENCES core.employee (employee_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_agreement_fk
    FOREIGN KEY (agreement_id) REFERENCES fleet.agreement (agreement_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_product_fk
    FOREIGN KEY (product_id) REFERENCES core.product (product_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_site_group_fk
    FOREIGN KEY (site_group_id) REFERENCES fleet.site_group (site_group_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_site_fk
    FOREIGN KEY (site_id) REFERENCES core.site (site_id);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_discount_type_fk
    FOREIGN KEY (discount_type_code) REFERENCES fleet.discount_type (discount_type_code);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_keyed_by_fk
    FOREIGN KEY (keyed_by_employee_id) REFERENCES core.employee (employee_id);
ALTER TABLE fleet.discount_rate ADD CONSTRAINT discount_rate_discount_fk
    FOREIGN KEY (discount_id) REFERENCES fleet.discount (discount_id);

-- Checks
ALTER TABLE fleet.discount_type ADD CONSTRAINT discount_type_flags_ck
    CHECK (uses_retail_minus_flag IN ('Y','N') AND uses_cost_plus_flag IN ('Y','N') AND active_flag IN ('Y','N'));
ALTER TABLE fleet.site_group ADD CONSTRAINT site_group_rank_ck
    CHECK (rank_no >= 1);
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_dates_ck
    CHECK (end_date >= effective_date);
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_dates_ck
    CHECK (end_date >= effective_date);
-- Approver and signed date arrive together or not at all (R3).
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_approval_ck
    CHECK ((approved_by_employee_id IS NULL) = (signed_date IS NULL));
ALTER TABLE fleet.agreement_tier ADD CONSTRAINT agreement_tier_threshold_ck
    CHECK ((tier_no = 1 AND min_gallons = 0) OR (tier_no > 1 AND min_gallons > 0));
ALTER TABLE fleet.tier_posting ADD CONSTRAINT tier_posting_gallons_ck
    CHECK (gallons >= 0);
ALTER TABLE fleet.tier_posting ADD CONSTRAINT tier_posting_gallons_month_ck
    CHECK (EXTRACT(DAY FROM gallons_month) = 1 AND gallons_month < posted_date);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_dates_ck
    CHECK (end_date >= effective_date);
ALTER TABLE fleet.discount ADD CONSTRAINT discount_scope_ck
    CHECK (site_group_id IS NULL OR site_id IS NULL);
ALTER TABLE fleet.discount_rate ADD CONSTRAINT discount_rate_tier_no_ck
    CHECK (tier_no >= 1);
ALTER TABLE fleet.discount_rate ADD CONSTRAINT discount_rate_retail_minus_ck
    CHECK (retail_minus >= 0 AND retail_minus < 3);
ALTER TABLE fleet.discount_rate ADD CONSTRAINT discount_rate_cost_plus_ck
    CHECK (cost_plus >= 0 AND cost_plus < 3);

-- Exclusions
-- R1. Approved agreements only; see decision 2.
ALTER TABLE fleet.agreement ADD CONSTRAINT agreement_dates_ex
    EXCLUDE USING gist (customer_id WITH =,
                        daterange(effective_date, end_date, '[]') WITH &&)
    WHERE (approved_by_employee_id IS NOT NULL);
ALTER TABLE fleet.site_group_member ADD CONSTRAINT site_group_member_dates_ex
    EXCLUDE USING gist (site_group_id WITH =,
                        site_id WITH =,
                        daterange(effective_date, end_date, '[]') WITH &&);
-- One row at a time per agreement, product and location. COALESCE because two nulls never
-- count as equal, which would let two "every store" rows overlap.
ALTER TABLE fleet.discount ADD CONSTRAINT discount_dates_ex
    EXCLUDE USING gist (agreement_id WITH =,
                        product_id WITH =,
                        COALESCE(site_group_id, 0) WITH =,
                        COALESCE(site_id, 0) WITH =,
                        daterange(effective_date, end_date, '[]') WITH &&);

-- -------------------------------------------------------------------------------------
-- Indexes: foreign keys that no index above already leads with
-- -------------------------------------------------------------------------------------
CREATE INDEX site_group_member_site_ix  ON fleet.site_group_member (site_id);
-- agreement_dates_ex leads with customer_id but skips drafts, so it does not cover this.
CREATE INDEX agreement_customer_ix      ON fleet.agreement (customer_id);
CREATE INDEX agreement_rep_ix           ON fleet.agreement (rep_employee_id);
CREATE INDEX agreement_approved_by_ix   ON fleet.agreement (approved_by_employee_id);
CREATE INDEX tier_posting_posted_by_ix  ON fleet.tier_posting (posted_by_employee_id);
CREATE INDEX discount_product_ix        ON fleet.discount (product_id);
CREATE INDEX discount_site_group_ix     ON fleet.discount (site_group_id);
CREATE INDEX discount_site_ix           ON fleet.discount (site_id);
CREATE INDEX discount_discount_type_ix  ON fleet.discount (discount_type_code);
CREATE INDEX discount_keyed_by_ix       ON fleet.discount (keyed_by_employee_id);

-- -------------------------------------------------------------------------------------
-- Code rows
-- -------------------------------------------------------------------------------------
INSERT INTO fleet.discount_type
    (discount_type_code, discount_type_name, uses_retail_minus_flag, uses_cost_plus_flag, sort_order, active_flag)
VALUES
    ('RM', 'Off posted retail',       'Y', 'N', 10, 'Y'),
    ('CP', 'Over cost',               'N', 'Y', 20, 'Y'),
    ('BO', 'Better of the two',       'Y', 'Y', 30, 'Y'),
    ('ND', 'No discount here',        'N', 'N', 40, 'Y');

-- -------------------------------------------------------------------------------------
-- Functions
-- -------------------------------------------------------------------------------------

-- The pricing rules. Everything that needs a fleet's price for a day reads this.
CREATE FUNCTION fleet.fn_discount_on (p_date date)
RETURNS TABLE (
    customer_no    char(6),
    site_no        smallint,
    product_code   varchar(8),
    discount_type  char(2),
    retail_minus   numeric(9,4),
    cost_plus      numeric(9,4),
    agreement_no   varchar(12),
    tier_no        smallint
)
LANGUAGE sql
STABLE
AS $$
    WITH in_force AS (
        -- R1 to R3: at most one per account, guaranteed by agreement_dates_ex.
        SELECT a.agreement_id, a.agreement_no, a.customer_id
        FROM   fleet.agreement a
        WHERE  a.approved_by_employee_id IS NOT NULL
        AND    a.signed_date <= p_date
        AND    a.effective_date <= p_date
        AND    (a.end_date IS NULL OR a.end_date >= p_date)
    ),
    account_agreement AS (
        -- R4: the account's own agreement if it has one in force, otherwise its parent's.
        -- R14: the account is open.
        SELECT c.customer_no,
               COALESCE(own.agreement_id, par.agreement_id) AS agreement_id,
               COALESCE(own.agreement_no, par.agreement_no) AS agreement_no
        FROM   core.customer c
        LEFT JOIN in_force own ON own.customer_id = c.customer_id
        LEFT JOIN in_force par ON par.customer_id = c.parent_customer_id
        WHERE  c.customer_type_code = 'FLT'
        AND    c.opened_date <= p_date
        AND    (c.closed_date IS NULL OR c.closed_date >= p_date)
    ),
    winning_row AS (
        -- R5 to R8: every row that fits the store that day, best one kept. Single store,
        -- then lowest-ranked group, then every store. "No discount here" competes like
        -- any other row.
        SELECT DISTINCT ON (aa.customer_no, s.site_no, p.product_code)
               aa.customer_no, s.site_no, p.product_code,
               d.discount_id, d.discount_type_code, aa.agreement_id, aa.agreement_no
        FROM   account_agreement aa
        JOIN   fleet.discount d ON d.agreement_id = aa.agreement_id
                               AND d.effective_date <= p_date
                               AND (d.end_date IS NULL OR d.end_date >= p_date)
        JOIN   core.product p   ON p.product_id = d.product_id
        -- R13, R14: company stores, open that day.
        JOIN   core.site s      ON s.ownership_code = 'C'
                               AND s.opened_date <= p_date
                               AND (s.closed_date IS NULL OR s.closed_date >= p_date)
                               AND (d.site_id IS NULL OR d.site_id = s.site_id)
        LEFT JOIN fleet.site_group g ON g.site_group_id = d.site_group_id
        -- R7: in the group on the day.
        LEFT JOIN fleet.site_group_member m ON m.site_group_id = d.site_group_id
                               AND m.site_id = s.site_id
                               AND m.effective_date <= p_date
                               AND (m.end_date IS NULL OR m.end_date >= p_date)
        WHERE  d.site_group_id IS NULL OR m.site_group_member_id IS NOT NULL
        ORDER BY aa.customer_no, s.site_no, p.product_code,
                 CASE WHEN d.site_id IS NOT NULL       THEN 1
                      WHEN d.site_group_id IS NOT NULL THEN 2
                      ELSE 3 END,
                 g.rank_no
    )
    SELECT w.customer_no, w.site_no, w.product_code, w.discount_type_code,
           r.retail_minus, r.cost_plus, w.agreement_no, t.tier_no
    FROM   winning_row w
    -- R11: latest posting on or before the day, tier 1 if there is none.
    CROSS JOIN LATERAL (
        SELECT COALESCE((SELECT tp.tier_no
                         FROM   fleet.tier_posting tp
                         WHERE  tp.agreement_id = w.agreement_id
                         AND    tp.posted_date <= p_date
                         ORDER BY tp.posted_date DESC
                         LIMIT 1), 1::smallint) AS tier_no
    ) t
    -- R10: highest rate on the row that does not pass the fleet's tier. Left join because
    -- "no discount here" rows have no rates.
    LEFT JOIN LATERAL (
        SELECT dr.retail_minus, dr.cost_plus
        FROM   fleet.discount_rate dr
        WHERE  dr.discount_id = w.discount_id
        AND    dr.tier_no <= t.tier_no
        ORDER BY dr.tier_no DESC
        LIMIT 1
    ) r ON true
$$;

-- Output B.
CREATE FUNCTION fleet.fn_discount_lookup (
    p_customer_no   text,
    p_site_no       integer,
    p_product_code  text,
    p_date          date
)
RETURNS TABLE (
    customer_no    char(6),
    site_no        smallint,
    product_code   varchar(8),
    discount_type  char(2),
    retail_minus   numeric(9,4),
    cost_plus      numeric(9,4),
    agreement_no   varchar(12),
    tier_no        smallint
)
LANGUAGE sql
STABLE
AS $$
    SELECT f.customer_no, f.site_no, f.product_code, f.discount_type,
           f.retail_minus, f.cost_plus, f.agreement_no, f.tier_no
    FROM   fleet.fn_discount_on(p_date) f
    WHERE  f.customer_no  = p_customer_no
    AND    f.site_no      = p_site_no
    AND    f.product_code = p_product_code
$$;

-- Refuses a discount row whose rates do not fit its type. It spans two tables, and a miss
-- would send the pumps a row with no price on it.
CREATE FUNCTION fleet.fn_check_discount_rates ()
RETURNS trigger
LANGUAGE plpgsql
AS $$
DECLARE
    v_discount_ids  bigint[];
    v_bad           record;
BEGIN
    IF TG_OP <> 'DELETE' THEN
        v_discount_ids := array_append(v_discount_ids, NEW.discount_id);
    END IF;
    IF TG_OP <> 'INSERT' THEN
        v_discount_ids := array_append(v_discount_ids, OLD.discount_id);
    END IF;

    SELECT d.discount_id, dt.discount_type_code, dt.discount_type_name
    INTO   v_bad
    FROM   fleet.discount d
    JOIN   fleet.discount_type dt ON dt.discount_type_code = d.discount_type_code
    WHERE  d.discount_id = ANY (v_discount_ids)
    AND   (   -- a type that uses an amount needs a tier 1 rate
              ((dt.uses_retail_minus_flag = 'Y' OR dt.uses_cost_plus_flag = 'Y')
               AND NOT EXISTS (SELECT 1 FROM fleet.discount_rate r
                               WHERE  r.discount_id = d.discount_id AND r.tier_no = 1))
              -- every rate carries the amounts its type uses and no others
           OR EXISTS (SELECT 1 FROM fleet.discount_rate r
                      WHERE  r.discount_id = d.discount_id
                      AND   (   (r.retail_minus IS NOT NULL) <> (dt.uses_retail_minus_flag = 'Y')
                             OR (r.cost_plus    IS NOT NULL) <> (dt.uses_cost_plus_flag    = 'Y')
                             OR (dt.uses_retail_minus_flag = 'N' AND dt.uses_cost_plus_flag = 'N'))))
    LIMIT 1;

    IF FOUND THEN
        RAISE EXCEPTION 'Discount % is type % (%) and its rates do not fit that type',
              v_bad.discount_id, v_bad.discount_type_code, v_bad.discount_type_name
        USING ERRCODE = 'check_violation',
              HINT = 'RM needs retail_minus, CP needs cost_plus, BO needs both, all starting at tier 1. '
                     'ND has no rates. Save the row and its rates in one transaction.';
    END IF;
    RETURN NULL;
END
$$;

CREATE CONSTRAINT TRIGGER discount_rates_tg
    AFTER INSERT OR UPDATE ON fleet.discount
    DEFERRABLE INITIALLY DEFERRED
    FOR EACH ROW EXECUTE FUNCTION fleet.fn_check_discount_rates();

CREATE CONSTRAINT TRIGGER discount_rate_rates_tg
    AFTER INSERT OR UPDATE OR DELETE ON fleet.discount_rate
    DEFERRABLE INITIALLY DEFERRED
    FOR EACH ROW EXECUTE FUNCTION fleet.fn_check_discount_rates();

-- -------------------------------------------------------------------------------------
-- Views
-- -------------------------------------------------------------------------------------

-- Output A.
CREATE VIEW fleet.v_nightly_feed AS
SELECT f.customer_no, f.site_no, f.product_code, f.discount_type,
       f.retail_minus, f.cost_plus, f.agreement_no, f.tier_no
FROM   fleet.fn_discount_on(current_date) f
WHERE  f.discount_type <> 'ND';

-- Output C.
CREATE VIEW fleet.v_renewal AS
SELECT a.agreement_no,
       c.customer_no,
       c.customer_name,
       e.first_name || ' ' || e.last_name AS rep_name,
       a.end_date,
       a.end_date - current_date AS days_left
FROM   fleet.agreement a
JOIN   core.customer c ON c.customer_id = a.customer_id
LEFT JOIN core.employee e ON e.employee_id = a.rep_employee_id
WHERE  a.approved_by_employee_id IS NOT NULL
AND    a.end_date BETWEEN current_date AND current_date + 60
AND    (c.closed_date IS NULL OR c.closed_date >= current_date)
AND    NOT EXISTS (SELECT 1
                   FROM   fleet.agreement later
                   WHERE  later.customer_id = a.customer_id
                   AND    later.effective_date > a.effective_date);

-- -------------------------------------------------------------------------------------
-- Comments (audit columns exempt, DA-STD-04 6.1)
-- -------------------------------------------------------------------------------------
COMMENT ON SCHEMA fleet IS 'Fleet discount agreements. Feeds the pump controllers and answers billing.';

COMMENT ON TABLE  fleet.discount_type IS 'One row per way a discount row can price a product, including not at all.';
COMMENT ON COLUMN fleet.discount_type.discount_type_code IS 'Code sent in the feed: RM, CP, BO. ND appears in the lookup only.';
COMMENT ON COLUMN fleet.discount_type.discount_type_name IS 'Wording shown on the agreement screen.';
COMMENT ON COLUMN fleet.discount_type.uses_retail_minus_flag IS 'Y if rates of this type must carry retail_minus, N if they must not.';
COMMENT ON COLUMN fleet.discount_type.uses_cost_plus_flag IS 'Y if rates of this type must carry cost_plus, N if they must not.';
COMMENT ON COLUMN fleet.discount_type.sort_order IS 'Position in the drop-down, low to high.';
COMMENT ON COLUMN fleet.discount_type.active_flag IS 'N hides the type from new rows. Existing rows keep pricing.';

COMMENT ON TABLE  fleet.site_group IS 'One row per named set of stores that a discount row can point at.';
COMMENT ON COLUMN fleet.site_group.site_group_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.site_group.site_group_code IS 'Short name the desk uses, such as HOME or I80W.';
COMMENT ON COLUMN fleet.site_group.site_group_name IS 'What the group covers, in words.';
COMMENT ON COLUMN fleet.site_group.rank_no IS 'Decides between two groups that hold the same store. Lower number wins. Not dated.';
COMMENT ON COLUMN fleet.site_group.established_date IS 'Day the desk set the group up. For reference; pricing goes by member dates.';

COMMENT ON TABLE  fleet.site_group_member IS 'One row per unbroken stretch of days a store is in a site group.';
COMMENT ON COLUMN fleet.site_group_member.site_group_member_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.site_group_member.site_group_id IS 'The group.';
COMMENT ON COLUMN fleet.site_group_member.site_id IS 'The store. Franchise stores may be listed for the site map; they never price.';
COMMENT ON COLUMN fleet.site_group_member.effective_date IS 'First day the store counts as in the group.';
COMMENT ON COLUMN fleet.site_group_member.end_date IS 'Last day the store counts as in the group. Null while it is still in.';

COMMENT ON TABLE  fleet.agreement IS 'One row per fleet discount agreement with one account, approved or waiting.';
COMMENT ON COLUMN fleet.agreement.agreement_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.agreement.agreement_no IS 'Number the desk files the deal under, FA-yy-nnn.';
COMMENT ON COLUMN fleet.agreement.customer_id IS 'Account that holds the deal. Its terminals use it when they have none of their own in force.';
COMMENT ON COLUMN fleet.agreement.rep_employee_id IS 'Fleet sales rep. Null for a house account.';
COMMENT ON COLUMN fleet.agreement.effective_date IS 'First day the deal can price.';
COMMENT ON COLUMN fleet.agreement.end_date IS 'Last day the deal can price. Null runs until cancelled; cancelling means filling this in.';
COMMENT ON COLUMN fleet.agreement.approved_by_employee_id IS 'Who approved the deal. Null while it is waiting, and a waiting deal prices nothing.';
COMMENT ON COLUMN fleet.agreement.signed_date IS 'Day the deal was signed. Filled in together with the approver.';
COMMENT ON COLUMN fleet.agreement.note IS 'Desk notes on the deal. Nothing reads this for pricing.';

COMMENT ON TABLE  fleet.agreement_tier IS 'One row per volume tier on a tiered agreement. Agreements without tiers have none.';
COMMENT ON COLUMN fleet.agreement_tier.agreement_tier_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.agreement_tier.agreement_id IS 'The tiered agreement.';
COMMENT ON COLUMN fleet.agreement_tier.tier_no IS 'Tier number, 1 for the lowest volume. No upper limit.';
COMMENT ON COLUMN fleet.agreement_tier.min_gallons IS 'Gallons a month at which the tier is earned. 0 for tier 1.';

COMMENT ON TABLE  fleet.tier_posting IS 'One row per tier the desk posted to a tiered agreement. Holds from posted_date until the next posting.';
COMMENT ON COLUMN fleet.tier_posting.tier_posting_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.tier_posting.agreement_id IS 'The agreement whose tier was posted. Applies to terminals priced from it as well.';
COMMENT ON COLUMN fleet.tier_posting.posted_date IS 'First day the posted tier applies.';
COMMENT ON COLUMN fleet.tier_posting.gallons_month IS 'Month the gallons were bought in, held as the first of that month.';
COMMENT ON COLUMN fleet.tier_posting.gallons IS 'Gallons bought that month by the fleet and its terminals together.';
COMMENT ON COLUMN fleet.tier_posting.tier_no IS 'Tier the desk gave the fleet. May differ from the one the gallons earned.';
COMMENT ON COLUMN fleet.tier_posting.posted_by_employee_id IS 'Who on the desk posted it.';
COMMENT ON COLUMN fleet.tier_posting.reason IS 'Why the fleet was left on a tier its gallons did not earn. Null when the tier was earned.';

COMMENT ON TABLE  fleet.discount IS 'One row per discount line on an agreement: one product, at one store, one site group or every store, for a span of days.';
COMMENT ON COLUMN fleet.discount.discount_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.discount.agreement_id IS 'The agreement the line belongs to.';
COMMENT ON COLUMN fleet.discount.product_id IS 'The one product the line prices.';
COMMENT ON COLUMN fleet.discount.site_group_id IS 'Group the line applies to. Null when it is for one store or every store.';
COMMENT ON COLUMN fleet.discount.site_id IS 'Single store the line applies to. Null when it is for a group. Null with site_group_id also null means every store.';
COMMENT ON COLUMN fleet.discount.discount_type_code IS 'How the line prices. Decides which amounts its rates carry.';
COMMENT ON COLUMN fleet.discount.effective_date IS 'First day the line applies.';
COMMENT ON COLUMN fleet.discount.end_date IS 'Last day the line applies. Null runs as long as the agreement does.';
COMMENT ON COLUMN fleet.discount.keyed_by_employee_id IS 'Who on the desk keyed the line.';
COMMENT ON COLUMN fleet.discount.keyed_date IS 'Day the desk keyed the line.';
COMMENT ON COLUMN fleet.discount.note IS 'Desk notes on the line. Nothing reads this for pricing.';

COMMENT ON TABLE  fleet.discount_rate IS 'One row per tier rate on a discount line. A line can carry fewer rates than its agreement has tiers. "No discount here" lines have none.';
COMMENT ON COLUMN fleet.discount_rate.discount_rate_id IS 'Surrogate key.';
COMMENT ON COLUMN fleet.discount_rate.discount_id IS 'The discount line.';
COMMENT ON COLUMN fleet.discount_rate.tier_no IS 'Tier the rate starts at. Holds for higher tiers until a higher rate on the same line. 1 when there are no tiers.';
COMMENT ON COLUMN fleet.discount_rate.retail_minus IS 'Dollars per gallon taken off posted retail. Positive. Null when the type does not use it.';
COMMENT ON COLUMN fleet.discount_rate.cost_plus IS 'Dollars per gallon added to cost (rack plus freight). Positive. Null when the type does not use it.';

COMMENT ON FUNCTION fleet.fn_discount_on (date) IS 'One row per fleet account, store and product with a winning discount row on the given day, including "no discount here" (ND). Holds the pricing rules for the feed and the lookup.';
COMMENT ON FUNCTION fleet.fn_discount_lookup (text, integer, text, date) IS 'One row: what an account got at a store on a product on a day. Type ND means the deal says no discount there; no row means the account had nothing there. For days from June 1, 2026.';
COMMENT ON FUNCTION fleet.fn_check_discount_rates () IS 'Trigger check at commit that a discount line has the rates its type calls for.';

COMMENT ON VIEW   fleet.v_nightly_feed IS 'One row per fleet account, store and product that has a discount today. Read by the pump controller feed.';
COMMENT ON COLUMN fleet.v_nightly_feed.customer_no IS 'Six-digit account number of the buying account, even when the deal is its parent''s.';
COMMENT ON COLUMN fleet.v_nightly_feed.site_no IS 'Store number.';
COMMENT ON COLUMN fleet.v_nightly_feed.product_code IS 'Product code from core.product.';
COMMENT ON COLUMN fleet.v_nightly_feed.discount_type IS 'RM off retail, CP over cost, BO better of the two.';
COMMENT ON COLUMN fleet.v_nightly_feed.retail_minus IS 'Dollars per gallon off posted retail. Null for CP.';
COMMENT ON COLUMN fleet.v_nightly_feed.cost_plus IS 'Dollars per gallon over cost. Null for RM.';
COMMENT ON COLUMN fleet.v_nightly_feed.agreement_no IS 'Agreement the price came from.';
COMMENT ON COLUMN fleet.v_nightly_feed.tier_no IS 'Tier the fleet is on today. 1 when the agreement has no tiers.';

COMMENT ON VIEW   fleet.v_renewal IS 'One row per approved agreement ending within 60 days whose open account has no later agreement on file, approved or not.';
COMMENT ON COLUMN fleet.v_renewal.agreement_no IS 'Agreement that is about to end.';
COMMENT ON COLUMN fleet.v_renewal.customer_no IS 'Six-digit account number.';
COMMENT ON COLUMN fleet.v_renewal.customer_name IS 'Account name.';
COMMENT ON COLUMN fleet.v_renewal.rep_name IS 'Fleet sales rep to call. Null for a house account.';
COMMENT ON COLUMN fleet.v_renewal.end_date IS 'Last day the agreement prices.';
COMMENT ON COLUMN fleet.v_renewal.days_left IS 'Days from today to end_date. 0 when it ends today.';

COMMIT;
```
