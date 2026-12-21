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
    (113, 'FA-26-005', '009361', 'DSL',     'ALL',  '-25',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-15', NULL),
    (114, 'FA-26-005', '009361', 'UNL',     'ALL',  '-5',        NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-16', NULL),
    (115, 'FA-26-006', '010500', 'DSL',     'I70',  '-33',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-18', NULL),
    (116, 'FA-26-006', '010500', 'DSL',     '194',  '-39',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-19', NULL),
    (117, 'FA-26-006', '010500', 'DSL',     '132',  '-37',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-17', NULL),
    (118, 'FA-26-007', '005702', 'DSL',     'ALL',  '-39',       '-42',       '-45',      NULL,         NULL,         'BR', '2025-12-19', NULL),
    (119, 'FA-26-007', '005702', 'DSL',     'I70',  '-47/+8',    '-50/+7.25', '-53/+6.5', NULL,         NULL,         'BR', '2025-12-19', NULL),
    (120, 'FA-26-007', '005702', 'DSL',     'SOPL', '-43',       '-46',       '-49',      NULL,         NULL,         'BR', '2025-12-19', NULL),
    (121, 'FA-26-007', '005702', 'DEF',     'ALL',  '-38',       NULL,        NULL,       NULL,         NULL,         'JP', '2025-12-19', NULL),
    (122, 'FA-26-007', '005702', 'DSL',     '248',  '+4.5',      '+4',        '+3.5',     NULL,         NULL,         'BR', '2025-12-19', NULL),
    (123, 'FA-26-007', '005702', 'UNL',     'ALL',  '-6',        NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-19', NULL),
    (124, 'FA-26-008', '011058', 'DSL',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-19', NULL),
    (125, 'FA-26-008', '011058', 'DSL',     'I70',  '-38/+11',   NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-19', NULL),
    (126, 'FA-26-008', '011058', 'DEF',     'I70',  '-33',       NULL,        NULL,       NULL,         NULL,         'JP', '2025-12-19', NULL),
    (127, 'FA-26-011', '005440', 'DSL/RFR', 'ALL',  '-29',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-23', NULL),
    (128, 'FA-26-011', '005440', 'DSL',     'I70',  '-34',       NULL,        NULL,       NULL,         NULL,         'JP', '2025-12-24', NULL),
    (129, 'FA-26-011', '005440', 'DEF',     'ALL',  '-25',       NULL,        NULL,       NULL,         NULL,         'JP', '2025-12-25', NULL),
    (130, 'FA-26-014', '014200', 'DSL',     'I80E', '+6.5',      NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-26', NULL),
    (131, 'FA-26-014', '014200', 'DEF',     'I80E', '-45',       NULL,        NULL,       NULL,         NULL,         'BR', '2025-12-26', NULL),
    (132, 'FA-26-017', '014286', 'DSL',     'PRB',  '+7.5',      NULL,        NULL,       NULL,         NULL,         'BR', '2026-01-09', NULL),
    (133, 'FA-26-017', '014286', 'DSL',     'ALL',  '-34',       NULL,        NULL,       NULL,         NULL,         'JP', '2026-01-08', NULL),
    (134, 'FA-26-018', '012086', 'DSL/RFR', 'ALL',  '-31',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-01-08', NULL),
    (135, 'FA-26-018', '012086', 'DSL',     'SOPL', '-38',       NULL,        NULL,       NULL,         NULL,         'JP', '2026-01-09', NULL),
    (136, 'FA-26-018', '012086', 'RFR',     'SOPL', '-33',       NULL,        NULL,       NULL,         NULL,         'JP', '2026-01-08', NULL),
    (137, 'FA-26-018', '012086', 'DEF',     'ALL',  '-28',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-01-09', NULL),
    (138, 'FA-26-018', '012086', 'DSL',     '239',  'N/D',       NULL,        NULL,       '2026-05-15', NULL,         'BR', '2026-05-12', NULL),
    (139, 'FA-26-019', '006204', 'DSL/RFR', 'PRB',  '-36',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-01-16', NULL),
    (140, 'FA-26-019', '006204', 'DSL',     'ALL',  '-28',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-01-16', NULL),
    (141, 'FA-26-022', '010054', 'DSL/RFR', 'ALL',  '-33',       '-37',       NULL,       NULL,         NULL,         'BR', '2026-01-27', NULL),
    (142, 'FA-26-022', '010054', 'DSL/RFR', 'I80W', '-40',       '-44',       NULL,       NULL,         NULL,         'BR', '2026-01-27', NULL),
    (143, 'FA-26-022', '010054', 'DEF',     'ALL',  '-34',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-01-28', NULL),
    (144, 'FA-26-022', '010054', 'DSL',     '128',  '+6',        '+5.5',      NULL,       NULL,         NULL,         'BR', '2026-01-27', NULL),
    (145, 'FA-26-022', '010054', 'DSL',     '106',  '-43',       '-46',       NULL,       NULL,         NULL,         'BR', '2026-01-27', NULL),
    (146, 'FA-26-023', '005292', 'DSL',     'ALL',  '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-02-13', NULL),
    (147, 'FA-26-023', '005292', 'DSL',     'FRNT', '-37',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-02-13', NULL),
    (148, 'FA-26-023', '005292', 'DSL',     'I80W', '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-02-13', NULL),
    (149, 'FA-26-023', '005292', 'DSL',     '157',  '-40',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-02-13', NULL),
    (150, 'FA-26-023', '005292', 'DEF',     'ALL',  '-25',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-02-13', NULL),
    (151, 'FA-26-023', '005292', 'DSL',     '231',  'N/D',       NULL,        NULL,       '2026-09-01', NULL,         'BR', '2026-08-31', 'they have a card-lock across the street'),
    (152, 'FA-26-024', '009094', 'DSL/RFR', 'ALL',  '-34',       '-37',       NULL,       NULL,         NULL,         'BR', '2026-02-17', NULL),
    (153, 'FA-26-024', '009094', 'DSL',     'I80E', '-40',       '-43',       NULL,       NULL,         NULL,         'BR', '2026-02-16', NULL),
    (154, 'FA-26-024', '009094', 'DSL',     '158',  '+6',        '+5.25',     NULL,       NULL,         NULL,         'BR', '2026-02-16', NULL),
    (155, 'FA-26-024', '009094', 'DEF',     'ALL',  '-33',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-02-18', NULL),
    (156, 'FA-26-024', '009094', 'DSL',     '173',  'N/D',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-02-18', NULL),
    (157, 'FA-26-027', '012378', 'DSL',     'ALL',  '-29',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-03-17', NULL),
    (158, 'FA-26-027', '012378', 'DSL',     '137',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-03-17', NULL),
    (159, 'FA-26-027', '012378', 'DSL',     '123',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-03-17', NULL),
    (160, 'FA-26-027', '012378', 'DSL',     '192',  '-33',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-03-16', NULL),
    (161, 'FA-26-030', '013937', 'DSL/RFR', 'ALL',  '-41',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-03-19', NULL),
    (162, 'FA-26-030', '013937', 'DSL',     'I80E', '+7',        NULL,        NULL,       NULL,         NULL,         'BR', '2026-03-17', NULL),
    (163, 'FA-26-030', '013937', 'DEF',     'ALL',  '-40',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-03-17', NULL),
    (164, 'FA-26-031', '007909', 'DSL/RFR', 'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-03-27', NULL),
    (165, 'FA-26-031', '007909', 'DSL',     'DAK',  '-36',       NULL,        NULL,       NULL,         '2026-10-31', 'BR', '2026-03-26', NULL),
    (166, 'FA-26-031', '007909', 'DSL',     'DAK',  '-38.5',     NULL,        NULL,       '2026-11-01', NULL,         'BR', '2026-10-28', NULL),
    (167, 'FA-26-031', '007909', 'DSL',     'PRB',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-03-27', NULL),
    (168, 'FA-26-031', '007909', 'DEF',     'ALL',  '-28',       NULL,        NULL,       NULL,         NULL,         'JP', '2026-03-26', NULL),
    (169, 'FA-26-033', '006859', 'DSL',     'ALL',  '-33',       '-37',       NULL,       NULL,         NULL,         'BR', '2026-04-03', NULL),
    (170, 'FA-26-033', '006859', 'DSL',     'SOPL', '-39',       '-43',       NULL,       NULL,         '2026-09-30', 'BR', '2026-04-03', NULL),
    (171, 'FA-26-033', '006859', 'DSL',     'SOPL', '-41/+9.5',  '-44/+8.5',  NULL,       '2026-10-01', NULL,         'BR', '2026-09-28', 'added the cost side, BR ok'),
    (172, 'FA-26-033', '006859', 'DEF',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-04-03', NULL),
    (173, 'FA-26-034', '011324', 'DSL',     'ALL',  '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-04-10', NULL),
    (174, 'FA-26-034', '011324', 'DSL',     'DAK',  '-35',       NULL,        NULL,       NULL,         NULL,         'JP', '2026-04-10', NULL),
    (175, 'FA-26-034', '011324', 'DSL',     '163',  '+8',        NULL,        NULL,       NULL,         NULL,         'BR', '2026-04-10', NULL),
    (176, 'FA-26-034', '011324', 'DSL',     '146',  '-37',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-04-10', NULL),
    (177, 'FA-26-034', '011324', 'DEF',     'ALL',  '-29',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-04-10', NULL),
    (178, 'FA-26-035', '013640', 'DSL/RFR', 'ALL',  '-27',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-01', NULL),
    (179, 'FA-26-035', '013640', 'DSL',     '101',  '-34',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-01', NULL),
    (180, 'FA-26-035', '013640', 'DEF',     'ALL',  '-22',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-01', NULL),
    (181, 'FA-26-036', '010696', 'DSL',     'FRNT', '-39/+10',   NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-08', NULL),
    (182, 'FA-26-036', '010696', 'DSL',     'ALL',  '-31',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-08', NULL),
    (183, 'FA-26-036', '010696', 'RFR',     'FRNT', '-28',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-08', NULL),
    (184, 'FA-26-036', '010696', 'DEF',     'ALL',  '-27',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-08', NULL),
    (185, 'FA-26-036', '010696', 'DSL',     '217',  '+7',        NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-08', NULL),
    (186, 'FA-26-037', '006656', 'DSL',     'ALL',  '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-15', NULL),
    (187, 'FA-26-037', '006656', 'DSL',     'PRB',  '-34',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-15', NULL),
    (188, 'FA-26-037', '006656', 'DSL',     'DAK',  '-33',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-15', NULL),
    (189, 'FA-26-037', '006656', 'DEF',     'ALL',  '-25',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-15', NULL),
    (190, 'FA-26-040', '013108', 'DSL',     'I80E', '-34',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-22', NULL),
    (191, 'FA-26-040', '013108', 'DSL',     '150',  '-40',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-22', NULL),
    (192, 'FA-26-040', '013108', 'DSL',     '214',  '-34',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-05-22', NULL),
    (193, 'FA-26-041', '009762', 'DSL',     'I80W', '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-06-19', NULL),
    (194, 'FA-26-041', '009762', 'DSL',     'ALL',  '-28',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-06-19', NULL),
    (195, 'FA-26-041', '009762', 'DEF',     'I80W', '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-06-19', NULL),
    (196, 'FA-26-043', '012735', 'DSL',     'ALL',  '-31',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-07-03', NULL),
    (197, 'FA-26-043', '012735', 'DSL',     'DAK',  '-37',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-07-03', NULL),
    (198, 'FA-26-043', '012735', 'DSL',     'I80E', '-36',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-07-03', NULL),
    (199, 'FA-26-043', '012735', 'DEF',     'ALL',  '-29',       NULL,        NULL,       NULL,         NULL,         'JP', '2026-07-03', NULL),
    (200, 'FA-26-045', '008918', 'DSL',     'HOME', '-42/+9',    NULL,        NULL,       NULL,         NULL,         'BR', '2026-08-07', NULL),
    (201, 'FA-26-045', '008918', 'DSL',     '104',  '+6.5',      NULL,        NULL,       NULL,         NULL,         'JP', '2026-08-07', NULL),
    (202, 'FA-26-045', '008918', 'DEF',     'HOME', '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-08-07', NULL),
    (203, 'FA-26-046', '005820', 'DSL',     'ALL',  '-31',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-08-26', NULL),
    (204, 'FA-26-046', '005820', 'DSL',     'PRB',  '+9.5',      NULL,        NULL,       NULL,         NULL,         'BR', '2026-08-25', NULL),
    (205, 'FA-26-046', '005820', 'DEF',     'PRB',  '-40',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-08-25', NULL),
    (206, 'FA-26-046', '005820', 'DEF',     'ALL',  '-28',       NULL,        NULL,       NULL,         NULL,         'JP', '2026-08-25', NULL),
    (207, 'FA-26-048', '011628', 'DSL',     'ALL',  '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-09-04', NULL),
    (208, 'FA-26-048', '011628', 'DSL',     'I70',  '-36',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-09-04', NULL),
    (209, 'FA-26-048', '011628', 'DSL',     '152',  '-41',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-09-04', NULL),
    (210, 'FA-26-048', '011628', 'DEF',     'ALL',  '-28',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-09-04', NULL),
    (211, 'FA-26-049', '013372', 'DSL/RFR', 'FRNT', '-31',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-09-22', NULL),
    (212, 'FA-26-049', '013372', 'DSL',     'I70',  '-29',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-09-23', NULL),
    (213, 'FA-26-049', '013372', 'DEF',     'FRNT', '-30',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-09-23', NULL),
    (214, 'FA-26-052', '007683', 'DSL',     'DAK',  '-37',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-16', NULL),
    (215, 'FA-26-052', '007683', 'DEF',     'DAK',  '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-16', NULL),
    (216, 'FA-26-052', '007683', 'DSL',     '245',  '+7',        NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-16', NULL),
    (217, 'FA-26-053', '008199', 'DSL',     'ALL',  '-28',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-11-03', NULL),
    (218, 'FA-26-053', '008199', 'DSL',     'I70',  '-33',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-11-04', NULL),
    (219, 'FA-26-053', '008199', 'DSL',     'SOPL', '-34',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-11-02', NULL),
    (220, 'FA-27-001', '007131', 'DSL',     'ALL',  '-32',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-21', NULL),
    (221, 'FA-27-001', '007131', 'DSL',     'SOPL', '-38',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-23', NULL),
    (222, 'FA-27-001', '007131', 'DSL',     'I70',  '-35',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-21', NULL),
    (223, 'FA-27-001', '007131', 'DEF',     'ALL',  '-27',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-22', NULL),
    (224, 'FA-27-002', '004423', 'DSL',     'ALL',  '-33',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-30', NULL),
    (225, 'FA-27-002', '004423', 'DSL',     'HOME', '-43',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-29', NULL),
    (226, 'FA-27-002', '004423', 'DEF',     'ALL',  '-28',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-30', NULL),
    (227, 'FA-27-002', '004423', 'DSL',     '243',  '+6',        NULL,        NULL,       NULL,         NULL,         'BR', '2026-10-29', NULL),
    (228, 'FA-27-003', '006004', 'DSL',     'ALL',  '-38',       '-42',       '-46',      NULL,         NULL,         'BR', '2026-11-05', NULL),
    (229, 'FA-27-003', '006004', 'DSL',     'I80E', '-47/+7.5',  '-50/+6.5',  '-53/+5.5', NULL,         NULL,         'BR', '2026-11-06', NULL),
    (230, 'FA-27-003', '006004', 'RFR',     'ALL',  '-31',       '-33',       '-35',      NULL,         NULL,         'BR', '2026-11-06', NULL),
    (231, 'FA-27-003', '006004', 'DEF',     'ALL',  '-37',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-11-06', NULL),
    (232, 'FA-27-003', '006004', 'DSL',     'DAK',  '-43',       '-46',       '-49',      NULL,         NULL,         'BR', '2026-11-06', NULL),
    (233, 'FA-27-004', '011058', 'DSL',     'ALL',  '-31',       NULL,        NULL,       NULL,         NULL,         'BR', '2026-11-05', NULL),
    (234, 'FA-27-004', '011058', 'DSL',     'I70',  '-40/+10.5', NULL,        NULL,       NULL,         NULL,         'BR', '2026-11-06', NULL),
    (235, 'FA-27-004', '011058', 'DEF',     'I70',  '-34',       NULL,        NULL,       NULL,         NULL,         'JP', '2026-11-06', NULL);

-- Tier Log tab
CREATE TEMPORARY TABLE wb_tier_log
    (sheet_row int, posted date, agreement_no text, fleet text, gallons_for date, gallons int,
     tier int, posted_by text, notes text) ON COMMIT DROP;
INSERT INTO wb_tier_log
    (sheet_row, posted, agreement_no, fleet, gallons_for, gallons, tier, posted_by, notes) VALUES
    ( 2, '2026-06-03', 'FA-25-004', 'Loess Hills Express Inc',      '2026-05-01', 153436, 2, 'BR', NULL),
    ( 3, '2026-06-03', 'FA-25-012', 'Box Elder Tank Lines',         '2026-05-01', 108839, 3, 'BR', NULL),
    ( 4, '2026-06-03', 'FA-25-017', 'Platte Bend Refrigerated Inc', '2026-05-01', 113048, 2, 'BR', NULL),
    ( 5, '2026-06-03', 'FA-25-023', 'Sweetwater Crude Transport',   '2026-05-01',  55597, 2, 'BR', NULL),
    ( 6, '2026-06-03', 'FA-25-029', 'Dismal River Transport Co',    '2026-05-01',  72179, 2, 'BR', NULL),
    ( 7, '2026-06-03', 'FA-25-035', 'Big Sioux Package Co',         '2026-05-01', 104438, 2, 'BR', NULL),
    ( 8, '2026-06-03', 'FA-26-007', 'Smoky Valley Motor Freight',   '2026-05-01', 149186, 2, 'BR', NULL),
    ( 9, '2026-06-03', 'FA-26-022', 'Uinta Reefer Lines',           '2026-05-01',  48564, 1, 'JP', NULL),
    (10, '2026-06-03', 'FA-26-024', 'Elkhorn Poultry Express',      '2026-05-01',  34931, 1, 'BR', NULL),
    (11, '2026-06-03', 'FA-26-033', 'Cimarron Bend Trucking',       '2026-05-01',  26741, 1, 'BR', NULL),
    (12, '2026-07-06', 'FA-25-004', 'Loess Hills Express Inc',      '2026-06-01', 132082, 2, 'BR', NULL),
    (13, '2026-07-06', 'FA-25-012', 'Box Elder Tank Lines',         '2026-06-01',  92792, 2, 'BR', NULL),
    (14, '2026-07-06', 'FA-25-017', 'Platte Bend Refrigerated Inc', '2026-06-01', 100169, 2, 'JP', NULL),
    (15, '2026-07-06', 'FA-25-023', 'Sweetwater Crude Transport',   '2026-06-01',  56683, 2, 'BR', NULL),
    (16, '2026-07-06', 'FA-25-029', 'Dismal River Transport Co',    '2026-06-01',  70822, 2, 'BR', NULL),
    (17, '2026-07-06', 'FA-25-035', 'Big Sioux Package Co',         '2026-06-01', 105504, 2, 'BR', NULL),
    (18, '2026-07-06', 'FA-26-007', 'Smoky Valley Motor Freight',   '2026-06-01', 166757, 3, 'BR', NULL),
    (19, '2026-07-06', 'FA-26-022', 'Uinta Reefer Lines',           '2026-06-01',  50907, 2, 'BR', NULL),
    (20, '2026-07-06', 'FA-26-024', 'Elkhorn Poultry Express',      '2026-06-01',  32751, 1, 'BR', NULL),
    (21, '2026-07-06', 'FA-26-033', 'Cimarron Bend Trucking',       '2026-06-01',  30048, 2, 'JP', NULL),
    (22, '2026-08-04', 'FA-25-004', 'Loess Hills Express Inc',      '2026-07-01', 170872, 3, 'BR', NULL),
    (23, '2026-08-04', 'FA-25-012', 'Box Elder Tank Lines',         '2026-07-01',  91631, 2, 'BR', NULL),
    (24, '2026-08-04', 'FA-25-017', 'Platte Bend Refrigerated Inc', '2026-07-01', 122981, 3, 'BR', NULL),
    (25, '2026-08-04', 'FA-25-023', 'Sweetwater Crude Transport',   '2026-07-01',  56002, 2, 'BR', NULL),
    (26, '2026-08-04', 'FA-25-029', 'Dismal River Transport Co',    '2026-07-01',  76255, 2, 'JP', NULL),
    (27, '2026-08-04', 'FA-25-035', 'Big Sioux Package Co',         '2026-07-01', 114127, 3, 'BR', NULL),
    (28, '2026-08-04', 'FA-26-007', 'Smoky Valley Motor Freight',   '2026-07-01', 172749, 3, 'BR', NULL),
    (29, '2026-08-04', 'FA-26-022', 'Uinta Reefer Lines',           '2026-07-01',  44827, 1, 'BR', NULL),
    (30, '2026-08-04', 'FA-26-024', 'Elkhorn Poultry Express',      '2026-07-01',  39596, 2, 'BR', NULL),
    (31, '2026-08-04', 'FA-26-033', 'Cimarron Bend Trucking',       '2026-07-01',  35785, 2, 'JP', NULL),
    (32, '2026-09-03', 'FA-25-004', 'Loess Hills Express Inc',      '2026-08-01', 139256, 2, 'BR', NULL),
    (33, '2026-09-03', 'FA-25-012', 'Box Elder Tank Lines',         '2026-08-01',  87008, 2, 'BR', NULL),
    (34, '2026-09-03', 'FA-25-017', 'Platte Bend Refrigerated Inc', '2026-08-01',  97929, 2, 'JP', NULL),
    (35, '2026-09-03', 'FA-25-023', 'Sweetwater Crude Transport',   '2026-08-01',  39848, 2, 'BR', 'kept on 2, rigs stacked for the month. JP ok'),
    (36, '2026-09-03', 'FA-25-029', 'Dismal River Transport Co',    '2026-08-01',  76892, 2, 'BR', NULL),
    (37, '2026-09-03', 'FA-25-035', 'Big Sioux Package Co',         '2026-08-01', 119052, 3, 'BR', NULL),
    (38, '2026-09-03', 'FA-26-007', 'Smoky Valley Motor Freight',   '2026-08-01', 141002, 2, 'BR', NULL),
    (39, '2026-09-03', 'FA-26-022', 'Uinta Reefer Lines',           '2026-08-01',  51437, 2, 'JP', NULL),
    (40, '2026-09-03', 'FA-26-024', 'Elkhorn Poultry Express',      '2026-08-01',  38852, 2, 'JP', NULL),
    (41, '2026-09-03', 'FA-26-033', 'Cimarron Bend Trucking',       '2026-08-01',  33711, 2, 'JP', NULL),
    (42, '2026-10-05', 'FA-25-004', 'Loess Hills Express Inc',      '2026-09-01', 128708, 2, 'BR', NULL),
    (43, '2026-10-05', 'FA-25-012', 'Box Elder Tank Lines',         '2026-09-01', 104989, 3, 'BR', NULL),
    (44, '2026-10-05', 'FA-25-017', 'Platte Bend Refrigerated Inc', '2026-09-01', 114700, 2, 'BR', NULL),
    (45, '2026-10-05', 'FA-25-023', 'Sweetwater Crude Transport',   '2026-09-01',  38114, 2, 'BR', 'kept on 2, rigs stacked for the month. JP ok'),
    (46, '2026-10-05', 'FA-25-029', 'Dismal River Transport Co',    '2026-09-01',  81156, 2, 'BR', NULL),
    (47, '2026-10-05', 'FA-25-035', 'Big Sioux Package Co',         '2026-09-01',  93428, 2, 'BR', NULL),
    (48, '2026-10-05', 'FA-26-007', 'Smoky Valley Motor Freight',   '2026-09-01', 182907, 3, 'BR', NULL),
    (49, '2026-10-05', 'FA-26-022', 'Uinta Reefer Lines',           '2026-09-01',  40954, 1, 'BR', NULL),
    (50, '2026-10-05', 'FA-26-024', 'Elkhorn Poultry Express',      '2026-09-01',  37170, 2, 'BR', NULL),
    (51, '2026-10-05', 'FA-26-033', 'Cimarron Bend Trucking',       '2026-09-01',  33073, 2, 'BR', NULL),
    (52, '2026-11-04', 'FA-25-004', 'Loess Hills Express Inc',      '2026-10-01', 141527, 2, 'JP', NULL),
    (53, '2026-11-04', 'FA-25-012', 'Box Elder Tank Lines',         '2026-10-01', 100069, 3, 'BR', NULL),
    (54, '2026-11-04', 'FA-25-017', 'Platte Bend Refrigerated Inc', '2026-10-01', 100284, 2, 'BR', NULL),
    (55, '2026-11-04', 'FA-25-023', 'Sweetwater Crude Transport',   '2026-10-01',  51874, 2, 'BR', NULL),
    (56, '2026-11-04', 'FA-25-029', 'Dismal River Transport Co',    '2026-10-01',  72354, 2, 'BR', NULL),
    (57, '2026-11-04', 'FA-25-035', 'Big Sioux Package Co',         '2026-10-01', 118014, 3, 'JP', NULL),
    (58, '2026-11-04', 'FA-26-007', 'Smoky Valley Motor Freight',   '2026-10-01', 168826, 3, 'BR', NULL),
    (59, '2026-11-04', 'FA-26-022', 'Uinta Reefer Lines',           '2026-10-01',  48730, 2, 'BR', 'close enough, BR ok'),
    (60, '2026-11-04', 'FA-26-024', 'Elkhorn Poultry Express',      '2026-10-01',  40623, 2, 'BR', NULL),
    (61, '2026-11-04', 'FA-26-033', 'Cimarron Bend Trucking',       '2026-10-01',  26987, 1, 'BR', NULL);

-- -------------------------------------------------------------------------------------
-- Step 2. Into the fleet tables
-- -------------------------------------------------------------------------------------

INSERT INTO fleet.site_group (site_group_code, site_group_name, rank_no, established_date)
SELECT w.group_code, w.what_it_is, w.rank_no, w.set_up
FROM   wb_group w
ORDER BY w.sheet_row;

INSERT INTO fleet.site_group_member (site_group_id, site_id, effective_date, end_date)
SELECT g.site_group_id, s.site_id, w.from_date, w.to_date
FROM   wb_group_site w
JOIN   fleet.site_group g ON g.site_group_code = w.group_code
JOIN   core.site s        ON s.site_no = w.site_no
ORDER BY w.sheet_row;

INSERT INTO fleet.agreement
    (agreement_no, customer_id, rep_employee_id, effective_date, end_date,
     approved_by_employee_id, signed_date, note)
SELECT w.agreement_no, c.customer_id, rep.employee_id, w.start_date, w.end_date,
       app.employee_id, w.signed, w.notes
FROM   wb_agreement w
JOIN   core.customer c        ON c.customer_no = w.customer_no
LEFT JOIN wb_initials ri      ON ri.initials = w.rep
LEFT JOIN core.employee rep   ON rep.employee_no = ri.employee_no
LEFT JOIN wb_initials ai      ON ai.initials = w.appr
LEFT JOIN core.employee app   ON app.employee_no = ai.employee_no
ORDER BY w.sheet_row;

INSERT INTO fleet.agreement_tier (agreement_id, tier_no, min_gallons)
SELECT a.agreement_id, t.tier_no, t.min_gallons
FROM   wb_agreement w
JOIN   fleet.agreement a ON a.agreement_no = w.agreement_no
CROSS JOIN LATERAL (VALUES (1, 0), (2, w.t2_at), (3, w.t3_at)) AS t (tier_no, min_gallons)
WHERE  w.t2_at IS NOT NULL
AND    t.min_gallons IS NOT NULL
ORDER BY w.sheet_row, t.tier_no;

INSERT INTO fleet.tier_posting
    (agreement_id, posted_date, gallons_month, gallons, tier_no, posted_by_employee_id, reason)
SELECT a.agreement_id, w.posted, w.gallons_for, w.gallons, w.tier, e.employee_id, w.notes
FROM   wb_tier_log w
JOIN   fleet.agreement a ON a.agreement_no = w.agreement_no
JOIN   wb_initials i     ON i.initials = w.posted_by
JOIN   core.employee e   ON e.employee_no = i.employee_no
ORDER BY w.sheet_row;

-- Location: ALL leaves both keys null, digits are a store number, anything else is a group.
-- Rate: N/D is ND, "/" is BO, a leading + is CP, a leading - is RM.
INSERT INTO fleet.discount
    (agreement_id, product_id, site_group_id, site_id, discount_type_code,
     effective_date, end_date, keyed_by_employee_id, keyed_date, note)
SELECT a.agreement_id, p.product_id, g.site_group_id, s.site_id,
       CASE WHEN w.t1 = 'N/D'    THEN 'ND'
            WHEN w.t1 LIKE '%/%' THEN 'BO'
            WHEN w.t1 LIKE '+%'  THEN 'CP'
            WHEN w.t1 LIKE '-%'  THEN 'RM' END,
       COALESCE(w.from_date, a.effective_date), w.to_date, e.employee_id, w.keyed, w.notes
FROM   wb_discount w
JOIN   fleet.agreement a       ON a.agreement_no = w.agreement_no
JOIN   wb_product wp           ON wp.shorthand = w.product
JOIN   core.product p          ON p.product_code = wp.product_code
JOIN   wb_initials i           ON i.initials = w.keyed_by
JOIN   core.employee e         ON e.employee_no = i.employee_no
LEFT JOIN fleet.site_group g   ON g.site_group_code = w.location
LEFT JOIN core.site s          ON s.site_no::text = w.location
ORDER BY w.sheet_row, p.product_code;

INSERT INTO fleet.discount_rate (discount_id, tier_no, retail_minus, cost_plus)
SELECT d.discount_id, t.tier_no,
       substring(t.rate FROM '-([0-9.]+)')::numeric / 100,
       substring(t.rate FROM '\+([0-9.]+)')::numeric / 100
FROM   wb_discount w
JOIN   fleet.agreement a       ON a.agreement_no = w.agreement_no
JOIN   wb_product wp           ON wp.shorthand = w.product
JOIN   core.product p          ON p.product_code = wp.product_code
LEFT JOIN fleet.site_group g   ON g.site_group_code = w.location
LEFT JOIN core.site s          ON s.site_no::text = w.location
JOIN   fleet.discount d        ON d.agreement_id = a.agreement_id
                              AND d.product_id = p.product_id
                              AND d.site_group_id IS NOT DISTINCT FROM g.site_group_id
                              AND d.site_id IS NOT DISTINCT FROM s.site_id
                              AND d.effective_date = COALESCE(w.from_date, a.effective_date)
CROSS JOIN LATERAL (VALUES (1, w.t1), (2, w.t2), (3, w.t3)) AS t (tier_no, rate)
WHERE  t.rate <> 'N/D'
ORDER BY d.discount_id, t.tier_no;

-- -------------------------------------------------------------------------------------
-- Step 3. Stop if the tables do not match the workbook
-- -------------------------------------------------------------------------------------
DO $$
DECLARE
    v_problem text;
BEGIN
    SELECT string_agg(c.what || ': workbook ' || c.expected || ', loaded ' || c.loaded, '; ')
    INTO   v_problem
    FROM (
        SELECT 'groups' AS what,
               (SELECT count(*) FROM wb_group) AS expected,
               (SELECT count(*) FROM fleet.site_group) AS loaded
        UNION ALL
        SELECT 'group sites', (SELECT count(*) FROM wb_group_site),
               (SELECT count(*) FROM fleet.site_group_member)
        UNION ALL
        SELECT 'agreements', (SELECT count(*) FROM wb_agreement),
               (SELECT count(*) FROM fleet.agreement)
        UNION ALL
        SELECT 'agreements with a rep', (SELECT count(*) FROM wb_agreement WHERE rep <> 'HSE'),
               (SELECT count(rep_employee_id) FROM fleet.agreement)
        UNION ALL
        SELECT 'approved agreements', (SELECT count(appr) FROM wb_agreement),
               (SELECT count(approved_by_employee_id) FROM fleet.agreement)
        UNION ALL
        SELECT 'tiers',
               (SELECT count(t2_at) + count(t2_at) + count(t3_at) FROM wb_agreement),
               (SELECT count(*) FROM fleet.agreement_tier)
        UNION ALL
        SELECT 'tier postings', (SELECT count(*) FROM wb_tier_log),
               (SELECT count(*) FROM fleet.tier_posting)
        UNION ALL
        SELECT 'discount rows',
               (SELECT sum(CASE WHEN product LIKE '%/%' THEN 2 ELSE 1 END) FROM wb_discount),
               (SELECT count(*) FROM fleet.discount)
        UNION ALL
        SELECT 'every-store discount rows',
               (SELECT sum(CASE WHEN product LIKE '%/%' THEN 2 ELSE 1 END) FROM wb_discount
                WHERE location = 'ALL'),
               (SELECT count(*) FROM fleet.discount WHERE site_group_id IS NULL AND site_id IS NULL)
        UNION ALL
        SELECT 'rates',
               (SELECT sum((count_t) * CASE WHEN product LIKE '%/%' THEN 2 ELSE 1 END)
                FROM  (SELECT product, num_nonnulls(t1, t2, t3) AS count_t
                       FROM   wb_discount WHERE t1 <> 'N/D') n),
               (SELECT count(*) FROM fleet.discount_rate)
        UNION ALL
        SELECT 'agreements whose fleet name matches core', (SELECT count(*) FROM wb_agreement),
               (SELECT count(*) FROM wb_agreement w
                JOIN   core.customer c ON c.customer_no = w.customer_no
                                      AND c.customer_name = w.fleet)
        UNION ALL
        SELECT 'group sites whose city matches core', (SELECT count(*) FROM wb_group_site),
               (SELECT count(*) FROM wb_group_site w
                JOIN   core.site s ON s.site_no = w.site_no
                                  AND s.city || ', ' || s.state_code = w.site)
        UNION ALL
        SELECT 'discount rows whose account matches their agreement',
               (SELECT count(*) FROM wb_discount),
               (SELECT count(*) FROM wb_discount w
                JOIN   wb_agreement a ON a.agreement_no = w.agreement_no
                                     AND a.customer_no = w.customer_no)
    ) c
    WHERE c.expected <> c.loaded;

    IF v_problem IS NOT NULL THEN
        RAISE EXCEPTION 'Load does not match the workbook. %', v_problem;
    END IF;
END
$$;

COMMIT;

-- Refresh planner statistics, so the first lookups after the load are fast.
ANALYZE fleet.site_group, fleet.site_group_member, fleet.agreement, fleet.agreement_tier,
        fleet.tier_posting, fleet.discount, fleet.discount_rate;

-- Rows in each table
SELECT 'agreement' AS table_name, count(*) AS row_count FROM fleet.agreement
UNION ALL SELECT 'agreement_tier',    count(*) FROM fleet.agreement_tier
UNION ALL SELECT 'discount',          count(*) FROM fleet.discount
UNION ALL SELECT 'discount_rate',     count(*) FROM fleet.discount_rate
UNION ALL SELECT 'discount_type',     count(*) FROM fleet.discount_type
UNION ALL SELECT 'site_group',        count(*) FROM fleet.site_group
UNION ALL SELECT 'site_group_member', count(*) FROM fleet.site_group_member
UNION ALL SELECT 'tier_posting',      count(*) FROM fleet.tier_posting
ORDER BY table_name;
