# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## for\_Svetlana/Change\_Note\_pace\_views\_2026-05-12.docx

[Open the file](output/for_Svetlana/Change_Note_pace_views_2026-05-12.docx) · Word document, 45 KB

For Svetlana Wagner \| May 12, 2026 \| Raised by Andrea Ortega, OCI \| **Internal: contains figures for all three properties**

#### Summary

OCI’s pace dashboard showed 1,396 rooms, 20.2% ahead of last year. The correct position at the May 10 close is **1,420 rooms against 1,559, 8.9% behind**. Most of the faults are in the shared script, so **all three properties’ pace files are wrong**, mainly in the last-year column. OCI’s March and April month-end reports and the channel reviews are also affected.

The script has been run twice, top to bottom, on a copy of the mart, and has not been released. Column names and order are unchanged, so the workbooks paste as before.

##### Before you release

- **Release after cut-off.** I read “rooms still held … under their agreements” in v2.3 as stopping at the cut-off date. Only the Aldecoa-Byrne wedding (OCI-2601, cut-off May 1, 26 rooms, \$2,990) turns on it this year. I have not seen that agreement. If OCI extended it in writing, update blocks.cutoff_date and the rooms come back.

- **Archaeology block (OCI-2609) stays TEN.** Signed May 7 and 8, but the deposit line on the agreement is blank (due May 22). The update to run once OCI confirms posting is in the script, commented out.

- **SCL and MPI workbooks.** I only had OCI’s. If the others use the same template, check the two formula faults listed under fault 6.

- **Reissues.** See “Already sent out”. What gets reissued, and what SCL and MPI are told, is yours to decide.

#### What was wrong and what changed

| ** ** | **Fault**                                                                                                                                                                                                                          | **Change**                                                                                                                                                                    | **Moves**                     |
|-------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| 1     | **Unmapped rate codes.** OCI’s March 2 code list (T-0283) was filed but never loaded. The inner join dropped AZRES, SUMR26 and TNPP. CMP and HSE were also unmapped; they dropped out correctly, but by luck.                      | Five rows added to rate_code_map for property 1, segments from the OCI list. New v_check_rate_codes lists any unmapped code; it must be empty before files go out.            | OCI: pace, month-end, channel |
| 2     | **Last year used today’s status.** Bookings that stood at the year-ago close but later cancelled or no-showed were removed. This is why Frank’s last-year column kept falling (T-0279).                                            | Both years now use one test: row made by that close and not cancelled by it. A no-show counts until its arrival night closes.                                                 | All: pace                     |
| 3     | **Moved bookings.** orig_booked_on is blank on every TripNest booking carried over to Cimarron (250 OCI, 190 SCL). They looked as if made on cutover day, so they fell out of last year and shortened lead times.                  | Pace uses the Roomlink row up to the cutover and the Cimarron row after it, so each booking counts once. Elsewhere booked_on falls back to the Roomlink date through ext_ref. | OCI: pace. OCI, SCL: channel  |
| 4     | **Group blocks.** The full contracted block was added on top of its own pickup, at zero revenue. Last year’s blocks used today’s status, not the status at that date (Cholla Health missing, Pima Retired Educators in too early). | Contracted less booked, never below zero, at group_rate. Definite = signed, deposit posted and not cancelled at the position date. Released after cut-off.                    | OCI, SCL: pace                |
| 5     | **UTC.** Cimarron times were read as local, so bookings after 5 pm were dated the next day. Monday’s file missed Sunday evening.                                                                                                   | Minus 7 hours for Cimarron rows, fixed offset (no daylight saving in Arizona).                                                                                                | OCI, SCL: pace, channel       |
| 6     | **OCI workbook.** SUMIFS stopped at Data row 550; the extract ran to row 570 (26 rooms this year, 24 last year, all October). Total ADR averaged the five monthly ADRs.                                                            | Ranges read to row 2000. Total ADR = total revenue / total rooms. Notes tab steps updated.                                                                                    | OCI workbook                  |

#### Before and after, by property

##### v_pace_export (June–October 2026, as of May 10)

| ** **   | **Month** | **Rooms before** | **Rooms after** | **LY before** | **LY after** | **% before** | **% after** | **Rev. before** | **Rev. after** | **LY rev. before** | **LY rev. after** |
|---------|-----------|------------------|-----------------|---------------|--------------|--------------|-------------|-----------------|----------------|--------------------|-------------------|
| OCI     | 2026-06   | 354              | 326             | 365           | 394          | -3.0%        | -17.3%      | 33,988          | 37,403         | 36,920             | 45,042            |
|         | 2026-07   | 363              | 323             | 268           | 322          | +35.4%       | +0.3%       | 27,551          | 33,893         | 18,407             | 32,682            |
|         | 2026-08   | 167              | 208             | 122           | 185          | +36.9%       | +12.4%      | 17,717          | 21,702         | 12,966             | 19,676            |
|         | 2026-09   | 254              | 272             | 194           | 354          | +30.9%       | -23.2%      | 26,066          | 33,781         | 19,147             | 42,599            |
|         | 2026-10   | 284              | 291             | 236           | 304          | +20.3%       | -4.3%       | 33,643          | 45,145         | 23,703             | 45,436            |
| **OCI** | **Total** | **1,422**        | **1,420**       | **1,185**     | **1,559**    | **+20.0%**   | **-8.9%**   | **138,965**     | **171,924**    | **111,143**        | **185,435**       |
| SCL     | 2026-06   | 191              | 191             | 158           | 189          | +20.9%       | +1.1%       | 25,068          | 25,068         | 19,603             | 23,619            |
|         | 2026-07   | 182              | 182             | 125           | 148          | +45.6%       | +23.0%      | 22,323          | 22,323         | 15,040             | 17,676            |
|         | 2026-08   | 127              | 127             | 112           | 129          | +13.4%       | -1.6%       | 15,624          | 15,624         | 13,253             | 15,255            |
|         | 2026-09   | 176              | 168             | 99            | 116          | +77.8%       | +44.8%      | 22,040          | 24,184         | 9,827              | 15,388            |
|         | 2026-10   | 209              | 200             | 132           | 150          | +58.3%       | +33.3%      | 29,191          | 34,735         | 15,542             | 25,041            |
| **SCL** | **Total** | **885**          | **868**         | **626**       | **732**      | **+41.4%**   | **+18.6%**  | **114,246**     | **121,934**    | **73,265**         | **96,979**        |
| MPI     | 2026-06   | 121              | 121             | 79            | 96           | +53.2%       | +26.0%      | 12,700          | 12,700         | 7,908              | 9,633             |
|         | 2026-07   | 116              | 116             | 99            | 118          | +17.2%       | -1.7%       | 11,228          | 11,228         | 9,171              | 10,849            |
|         | 2026-08   | 89               | 89              | 73            | 89           | +21.9%       | +0.0%       | 8,316           | 8,316          | 6,842              | 8,405             |
|         | 2026-09   | 81               | 81              | 53            | 62           | +52.8%       | +30.6%      | 9,159           | 9,159          | 5,454              | 6,459             |
|         | 2026-10   | 75               | 75              | 73            | 76           | +2.7%        | -1.3%       | 10,530          | 10,530         | 9,751              | 10,115            |
| **MPI** | **Total** | **482**          | **482**         | **377**       | **441**      | **+27.9%**   | **+9.3%**   | **51,933**      | **51,933**     | **39,126**         | **45,461**        |

“Before” is the view. The OCI workbook showed 1,396 and 1,161 because of fault 6. MPI’s this-year figures do not move.

##### How OCI gets from the sent file to the corrected one

| **This year**                               | **Rooms** | **Revenue** |
|---------------------------------------------|-----------|-------------|
| Workbook as sent                            | 1,396     | 134,910     |
| Rows below 550                              | +26       | +4,055      |
| Pickup also counted in the block            | –120      |             |
| Wedding rooms past cut-off                  | –26       |             |
| New rate codes                              | +133      | +14,157     |
| Sunday evening bookings on mapped codes     | +11       | +1,585      |
| Held rooms valued at group rate (135 rooms) |           | +17,217     |
| **Corrected**                               | **1,420** | **171,924** |

| **Last year**                                            | **Rooms** | **Revenue** |
|----------------------------------------------------------|-----------|-------------|
| Workbook as sent                                         | 1,161     | 107,344     |
| Rows below 550                                           | +24       | +3,799      |
| TripNest bookings with no original date                  | +207      | +23,975     |
| Stood then, later cancelled or no-show (127 + 18)        | +145      | +18,330     |
| Pickup also counted in the block                         | –70       |             |
| Delgado-Whitmore rooms past cut-off (May 2, 2025)        | –11       |             |
| Pima Retired Educators, not definite until June 20, 2025 | –32       |             |
| Cholla Health, cancelled July 22, 2025                   | +135      |             |
| Held rooms valued at group rate (264 rooms)              |           | +31,987     |
| **Corrected**                                            | **1,559** | **185,435** |

##### v_monthly_actuals

| **Month**               | **Rooms before** | **after** | **change** | **Revenue before** | **after** | **change** | **ADR before** | **after** |
|-------------------------|------------------|-----------|------------|--------------------|-----------|------------|----------------|-----------|
| OCI 2026-03             | 1,120            | 1,233     | +113       | 219,742            | 240,226   | +20,484    | 196.20         | 194.83    |
| OCI 2026-04             | 864              | 979       | +115       | 159,650            | 179,221   | +19,571    | 184.78         | 183.07    |
| OCI 2026-05 (to May 10) | 246              | 293       | +47        | 36,445             | 42,642    | +6,197     | 148.15         | 145.54    |

All other OCI months, and every month for SCL and MPI, are unchanged.

##### v_channel_lead (average lead days)

The material movement is TripNest, plus OCI’s missing bookings from March. Everything else moves by 0.4 days or less. MPI is unchanged. SCL booking counts are unchanged.

| ** ** | **Arrival month** | **TripNest**           | **Direct**              | **Corporate** | **Lodgely**   | **Group**     |
|-------|-------------------|------------------------|-------------------------|---------------|---------------|---------------|
| OCI   | 2025-06           | 51.5 → 108.4           | 82.0                    | 68.4          | 66.9 → 67.0   | 68.2          |
| OCI   | 2025-07           | 23.1 → 95.4            | 65.3 → 65.5             | 65.1 → 65.2   | 90.4 → 90.6   | 65.2          |
| OCI   | 2025-08           | 35.1 → 76.3            | 78.1 → 78.3             | 50.1 → 50.3   | 78.1 → 78.3   | –             |
| OCI   | 2025-09           | 47.7 → 100.8           | 90.6 → 90.9             | 48.7 → 48.8   | 100.3 → 100.6 | 68.9 → 69.1   |
| OCI   | 2025-10           | 44.9 → 67.5            | 68.2 → 68.5             | 99.4 → 99.7   | 106.7 → 106.9 | 103.1 → 103.3 |
| OCI   | 2025-11           | 65.2 → 86.6            | 70.7 → 71.0             | 76.7 → 77.0   | 90.2 → 90.5   | –             |
| OCI   | 2025-12           | 61.5 → 81.8            | 72.3 → 72.7             | 120.0 → 120.1 | 101.8 → 101.9 | –             |
| OCI   | 2026-01           | 61.5 → 71.8            | 82.7 → 83.0             | 62.1 → 62.3   | 72.8 → 73.1   | –             |
| OCI   | 2026-02           | 78.1 → 89.5            | 65.8 → 66.1             | 75.8 → 76.0   | 93.9 → 94.2   | –             |
| OCI   | 2026-03           | 87.9 → 73.4 (86 → 113) | 76.4 → 72.3 (234 → 249) | 85.2 → 85.6   | 93.6 → 93.9   | 116.7 → 117.1 |
| OCI   | 2026-04           | 110.6 → 78.6 (62 → 95) | 94.1 → 90.1 (201 → 212) | 76.9 → 77.3   | 94.9 → 95.1   | –             |
| OCI   | 2026-05           | 117.4 → 89.6 (24 → 34) | 91.3 → 78.2 (54 → 65)   | 84.5 → 84.7   | 82.6 → 83.0   | –             |
| SCL   | 2026-02           | 27.0 → 81.4            | 82.2 → 82.3             | 87.2 → 87.3   | 62.4          | –             |
| SCL   | 2026-03           | 24.0 → 87.6            | 79.0 → 79.2             | 75.8 → 75.9   | 62.3 → 62.5   | –             |
| SCL   | 2026-04           | 35.9 → 78.5            | 90.6 → 90.8             | 72.5 → 72.7   | 71.5 → 71.8   | –             |
| SCL   | 2026-05           | 36.2 → 68.4            | 77.8 → 78.1             | 85.2 → 85.4   | 141.5 → 141.6 | –             |

Before → after. Booking counts in brackets where they changed. A single figure means no change. May 2026 is to May 10.

##### v_res_clean and v_pace_window

v_res_clean gains 210 OCI rows (6,479 to 6,689) and booked_on changes on 1,495 OCI and 408 SCL rows. MPI does not move. v_pace_window is unchanged.

#### How it was checked

- **This year, against Cimarron.** Adding back what Liam’s report includes (66 comp and house-use, 126 tentative, 26 past cut-off) reproduces it exactly on all 153 nights: rooms reserved, rooms held and revenue (1,351 + 287 = 1,638; \$154,707).

- **Last year, against a figure from the time.** In T-0187 Jason matched September 2025 to Liam’s Roomlink forecast at the May 10, 2025 close: 354 rooms, comps out, holds in. The new view returns 354. The old one returned 194.

- **Second calculation.** The position was rebuilt from the raw tables in separate code. It agrees by night and segment, rooms and revenue, for all three properties and both years, at the May 10 and April 12 closes.

- **Regression.** Month-end is unchanged outside OCI from March. v_check_rate_codes is empty. A second run gives the same result.

- **Workbook.** Recalculated: month table, segment table and v_pace_export all total 1,420 / 1,559 / \$171,924 / \$185,435. The month picker was tested on September.

**Not checked:** there is no outside figure for SCL’s or MPI’s last year. Frank’s printouts from May 2025 would be a good test: the May 12, 2025 file should show about 441 rooms for June–October.

#### Already sent out and wrong

| **Property** | **What**                                                                                                         | **From**                                                                                | **Why**                              |
|--------------|------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|--------------------------------------|
| All three    | Monday pace files: last-year column, change % and status                                                         | October 2025 files on, when the window first reached months with last-year data (March) | 2; also 3 for OCI, 4 for OCI and SCL |
| OCI, SCL     | Monday pace files: group rooms, revenue and ADR                                                                  | Monday September 22, 2025                                                               | 4                                    |
| OCI          | Monday pace files: missing rate codes                                                                            | Monday March 9, 2026                                                                    | 1                                    |
| OCI, SCL     | Monday pace files: Sunday evening bookings                                                                       | OCI June 2025, SCL February 2026. No effect on SCL this week                            | 5                                    |
| OCI          | Monday pace files: October rows cut off                                                                          | Whenever the extract passed row 550; probably since mid-April                           | 6                                    |
| OCI          | Month-end: March short 113 rooms and \$20,484; April short 115 rooms and \$19,571. Andrea queried March (T-0296) | Reports sent April and May 2026                                                         | 1                                    |
| OCI, SCL     | Channel review: TripNest lead times too short                                                                    | OCI Q2 2025 to Q1 2026; SCL Q1 2026                                                     | 3, 5; 1 for OCI Q1 2026              |

Dates come from the script log and tickets; I did not have the sent files. Andrea told her owner in April that OCI was about 20% ahead. On the corrected script OCI was 8.6% to 10.5% behind at each April Sunday close (May–September window).

#### Known limits

- res_nights is cut back when a guest changes dates, and amounts are overwritten, so a past position uses the latest nights and rates. Saving a copy of v_pace_export each Monday would remove that limit and settle questions like T-0279.

- Last year’s group position is only as good as the dates typed into blocks (definite_on, deposit_on, cutoff_date, cancelled_on).

- Casitas: no change. Inventory has them out of order July 6 to August 28, and occupancy still divides by all 46 rooms. Reasoning is in the note to OCI.

## for\_Svetlana/pace\_views.sql

[Open the file](output/for_Svetlana/pace_views.sql) · SQL code, 10 KB

```
-- =====================================================================
-- pace_views.sql            Rillito Lodging Partners  /  shared mart
-- One script for every property. Run top to bottom; it drops and rebuilds.
-- =====================================================================
-- 2025-03-04  JC   first version (v_res_clean, v_monthly_actuals)
-- 2025-03-11  JC   v_pace_export for the pace workbooks
-- 2025-06-19  JC   OCI moved to Cimarron. Use orig_booked_on where we have it
-- 2025-09-18  JC   group blocks added to pace from the blocks table (T-0231)
-- 2026-02-12  SW   SCL moved to Cimarron. No code change needed
-- 2026-05-12       Pace rebuilt to match Metric_Definitions_v2.3:
--                  (1) five OCI rate codes added to rate_code_map
--                  (2) last year = what stood at that close, not what
--                      survived. Same test now used for both years
--                  (3) blocks: only rooms still held, at the group rate;
--                      signed + deposit; released after cut-off
--                  (4) Cimarron UTC times turned into property time
--                  (5) booking date for moved reservations falls back to
--                      the old PMS row when orig_booked_on is blank
--                  New: v_res_base, v_pace_point, v_pace_res, v_pace_block,
--                  v_check_rate_codes. Columns of v_pace_export,
--                  v_monthly_actuals, v_channel_lead, v_res_clean and
--                  v_pace_window have not changed.
-- =====================================================================

BEGIN;

DROP VIEW IF EXISTS v_check_rate_codes;
DROP VIEW IF EXISTS v_pace_export;
DROP VIEW IF EXISTS v_pace_long;
DROP VIEW IF EXISTS v_pace_block;
DROP VIEW IF EXISTS v_pace_res;
DROP VIEW IF EXISTS v_pace_point;
DROP VIEW IF EXISTS v_pace_window;
DROP VIEW IF EXISTS v_monthly_actuals;
DROP VIEW IF EXISTS v_channel_lead;
DROP VIEW IF EXISTS v_res_clean;
DROP VIEW IF EXISTS v_res_base;

-- ---------------------------------------------------------------------
-- Rows added to our tables
-- ---------------------------------------------------------------------
-- OCI changed its Cimarron rate codes on 2026-03-02 (T-0283). Segments are
-- the market_group in OCI_rate_codes_2026-03.csv. Safe to run again.
INSERT OR IGNORE INTO rate_code_map (property_id, rate_code, segment) VALUES
  (1, 'AZRES',  'Discount'),
  (1, 'SUMR26', 'Discount'),
  (1, 'TNPP',   'OTA'),
  (1, 'CMP',    'NonRev'),
  (1, 'HSE',    'NonRev');

-- NOT RUN. Borderlands Archaeology (OCI-2609) is signed, but no deposit is
-- recorded (due 2026-05-22), so it stays TEN. When OCI confirms the deposit
-- is posted, put the posting date in both places and run:
--   UPDATE blocks SET status = 'DEF', definite_on = 'YYYY-MM-DD',
--          deposit_on = 'YYYY-MM-DD' WHERE block_id = 'OCI-2609';

-- ---------------------------------------------------------------------
-- Reservations
-- ---------------------------------------------------------------------
-- Every reservation, whatever its status, with its segment and with dates in
-- property time. Roomlink is already local. Cimarron is UTC; all three
-- properties are in Arizona, UTC-7 all year, no daylight saving.
-- booked_on = when the guest first booked: the date carried over, else the
-- date on the old PMS row (ext_ref), else this row's own date.
CREATE VIEW v_res_base AS
SELECT r.res_id, r.property_id, r.source_system, r.conf_no, r.status,
       CASE r.source_system WHEN 'CM' THEN date(r.created_ts,'-7 hours')
                            ELSE date(r.created_ts) END AS row_from,
       CASE r.source_system WHEN 'CM' THEN date(r.cancel_ts,'-7 hours')
                            ELSE date(r.cancel_ts) END  AS row_to,
       COALESCE(r.orig_booked_on,
                date(o.created_ts),
                CASE r.source_system WHEN 'CM' THEN date(r.created_ts,'-7 hours')
                                     ELSE date(r.created_ts) END) AS booked_on,
       r.arrive, r.depart, r.channel, r.rate_code, r.block_id, m.segment
FROM reservations r
JOIN rate_code_map m
  ON m.property_id = r.property_id AND m.rate_code = r.rate_code
LEFT JOIN reservations o
  ON r.source_system = 'CM' AND o.source_system = 'RL'
 AND o.property_id = r.property_id AND o.conf_no = r.ext_ref;

-- Live reservations as they stand today. For nights already stayed
-- (month-end, channel review). Do not use it for a past position: status is
-- overwritten at each load.
CREATE VIEW v_res_clean AS
SELECT res_id, property_id, source_system, conf_no, status, booked_on,
       arrive, depart, channel, rate_code, block_id, segment
FROM v_res_base
WHERE status NOT IN ('CXL','NS')
  AND segment <> 'NonRev';

-- Month-end report: rooms sold and room revenue for nights already stayed.
CREATE VIEW v_monthly_actuals AS
SELECT c.property_id, substr(n.stay_date,1,7) AS stay_month,
       COUNT(*) AS rooms_sold, SUM(n.room_amt) AS room_revenue,
       ROUND(1.0*SUM(n.room_amt)/COUNT(*),2) AS adr
FROM v_res_clean c
JOIN res_nights n ON n.res_id = c.res_id
WHERE n.stay_date <= (SELECT asof_date FROM run_control)
GROUP BY c.property_id, substr(n.stay_date,1,7);

-- Quarterly channel review: average days from booking to arrival.
CREATE VIEW v_channel_lead AS
SELECT property_id, substr(arrive,1,7) AS arrive_month, channel,
       COUNT(*) AS bookings,
       ROUND(AVG(julianday(arrive) - julianday(booked_on)),1) AS avg_lead_days
FROM v_res_clean
WHERE arrive <= (SELECT asof_date FROM run_control)
GROUP BY property_id, substr(arrive,1,7), channel;

-- ---------------------------------------------------------------------
-- Pace
-- ---------------------------------------------------------------------
-- The next five full months after the as-of date, and the year-ago date.
CREATE VIEW v_pace_window AS
SELECT asof_date,
       date(asof_date,'-1 year')                   AS stly_asof,
       date(asof_date,'start of month','+1 month') AS win_from,
       date(asof_date,'start of month','+6 months','-1 day') AS win_to
FROM run_control;

-- The two positions we compare, one row each. Everything below treats them
-- identically, so this year and last year cannot drift apart.
CREATE VIEW v_pace_point AS
SELECT 'TY' AS yr, asof_date AS pos_date, win_from AS stay_from,
       win_to AS stay_to, '+0 years' AS shift
FROM v_pace_window
UNION ALL
SELECT 'LY', stly_asof, date(win_from,'-1 year'), date(win_to,'-1 year'), '+1 year'
FROM v_pace_window;

-- Room nights standing at the close of each position date.
-- A row stood if it had been made by that close and had not been cancelled by
-- it. Today's status is not used, except that a no-show stops counting once
-- its arrival night has closed.
-- PMS changeover: the Roomlink row stands until it was closed (CONV) and the
-- Cimarron row from when it was made, so a moved booking counts once. That is
-- why this uses row_from and not booked_on.
-- NonRev is kept here only because a comp can use up a block room.
CREATE VIEW v_pace_res AS
SELECT p.yr, p.shift, b.property_id, n.stay_date, b.segment, b.block_id,
       n.room_amt
FROM v_pace_point p
JOIN v_res_base b
  ON b.row_from <= p.pos_date
 AND (b.row_to IS NULL OR b.row_to > p.pos_date)
 AND NOT (b.status = 'NS' AND b.arrive <= p.pos_date)
JOIN res_nights n ON n.res_id = b.res_id
WHERE n.stay_date BETWEEN p.stay_from AND p.stay_to;

-- Rooms still held for definite groups: contracted less already booked in.
-- Definite at the position date = signed and deposit posted by then, and not
-- cancelled by then. After the cut-off date unbooked rooms are released.
CREATE VIEW v_pace_block AS
SELECT p.yr, p.shift, b.property_id, b.block_id, bn.stay_date, b.group_rate,
       MAX(bn.rooms_contracted - COALESCE(k.booked,0), 0) AS rooms_held
FROM v_pace_point p
JOIN blocks b
  ON b.definite_on <= p.pos_date
 AND b.deposit_on  <= p.pos_date
 AND (b.cancelled_on IS NULL OR b.cancelled_on > p.pos_date)
 AND (b.cutoff_date  IS NULL OR b.cutoff_date >= p.pos_date)
JOIN block_nights bn
  ON bn.block_id = b.block_id
 AND bn.stay_date BETWEEN p.stay_from AND p.stay_to
LEFT JOIN (SELECT yr, block_id, stay_date, COUNT(*) AS booked
           FROM v_pace_res WHERE block_id IS NOT NULL
           GROUP BY yr, block_id, stay_date) k
  ON k.yr = p.yr AND k.block_id = bn.block_id AND k.stay_date = bn.stay_date;

-- One row per property / night / segment / source. LY nights are moved
-- forward a year so they line up with this year's calendar date.
CREATE VIEW v_pace_long AS
SELECT property_id, date(stay_date, shift) AS stay_date, segment,
       (yr = 'TY') AS ty_nights, (yr = 'TY') * room_amt AS ty_rev,
       (yr = 'LY') AS ly_nights, (yr = 'LY') * room_amt AS ly_rev
FROM v_pace_res
WHERE segment <> 'NonRev'
UNION ALL
SELECT property_id, date(stay_date, shift), 'Group',
       (yr = 'TY') * rooms_held, (yr = 'TY') * rooms_held * group_rate,
       (yr = 'LY') * rooms_held, (yr = 'LY') * rooms_held * group_rate
FROM v_pace_block
WHERE rooms_held > 0;

-- What gets pasted into the Data tab of each pace workbook.
CREATE VIEW v_pace_export AS
SELECT p.code AS property, l.stay_date, substr(l.stay_date,1,7) AS stay_month,
       l.segment,
       SUM(l.ty_nights) AS otb_nights, SUM(l.ty_rev) AS otb_rev,
       SUM(l.ly_nights) AS stly_nights, SUM(l.ly_rev) AS stly_rev
FROM v_pace_long l
JOIN properties p ON p.property_id = l.property_id
GROUP BY p.code, l.stay_date, l.segment
ORDER BY p.code, l.stay_date, l.segment;

-- ---------------------------------------------------------------------
-- Check before sending anything. Must come back empty.
-- A rate code missing from rate_code_map drops out of every view above.
-- ---------------------------------------------------------------------
CREATE VIEW v_check_rate_codes AS
SELECT p.code AS property, r.rate_code, COUNT(*) AS reservations,
       MIN(r.created_ts) AS first_created_raw
FROM reservations r
JOIN properties p ON p.property_id = r.property_id
LEFT JOIN rate_code_map m
  ON m.property_id = r.property_id AND m.rate_code = r.rate_code
WHERE m.rate_code IS NULL
GROUP BY p.code, r.rate_code;

COMMIT;
```

## OCI\_Pace\_Dashboard\_2026-05-10\_corrected.xlsx

[Open the file](output/OCI_Pace_Dashboard_2026-05-10_corrected.xlsx) · Excel workbook, 34 KB

**Sheet: Dashboard**

| Ocotillo Court Inn  \|  Pace Dashboard |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| On the books as of |   | 2026-05-10 |   | compared with |   | 2025-05-10 |   | Rooms are room nights. Revenue is room revenue before tax. |   |   |   |
| Rooms on the books |   | Rooms vs last year |   | Revenue on the books |   | Revenue vs last year |   | ADR on the books |   | Pace status |   |
| 1420 |   | -0.0892 |   | 171924 |   | -0.0729 |   | 121.073 |   | BEHIND |   |
| Month | Rooms | Rooms last yr | Change | Change % | Revenue | Revenue last yr | Change % | ADR | ADR last yr | Occ % on books | Occ % last yr |
| 2026-06-01 | 326 | 394 | -68 | -0.1726 | 37403 | 45042 | -0.1696 | 114.733 | 114.32 | 0.2362 | 0.2855 |
| 2026-07-01 | 323 | 322 | 1 | 0.0031 | 33893 | 32682 | 0.0371 | 104.932 | 101.497 | 0.2265 | 0.2258 |
| 2026-08-01 | 208 | 185 | 23 | 0.1243 | 21702 | 19676 | 0.103 | 104.337 | 106.357 | 0.1459 | 0.1297 |
| 2026-09-01 | 272 | 354 | -82 | -0.2316 | 33781 | 42599 | -0.207 | 124.195 | 120.336 | 0.1971 | 0.2565 |
| 2026-10-01 | 291 | 304 | -13 | -0.0428 | 45145 | 45436 | -0.0064 | 155.137 | 149.46 | 0.2041 | 0.2132 |
| Total | 1420 | 1559 | -139 | -0.0892 | 171924 | 185435 | -0.0729 | 121.073 | 118.945 | 0.2018 | 0.2215 |
| Segment detail |   | Pick a month: | All |   |   |   |   |   |   |   |   |
| Segment | Rooms | Rooms last yr | Change | Change % | Revenue | Revenue last yr | Change % | ADR | ADR last yr |   |   |
| Direct | 359 | 487 | -128 | -0.2628 | 46352 | 59721 | -0.2239 | 129.114 | 122.63 |   |   |
| Discount | 187 | 86 | 101 | 1.1744 | 19918 | 9410 | 1.1167 | 106.513 | 109.419 |   |   |
| OTA | 448 | 501 | -53 | -0.1058 | 57307 | 61233 | -0.0641 | 127.917 | 122.222 |   |   |
| Corporate | 171 | 151 | 20 | 0.1325 | 18103 | 15472 | 0.17 | 105.865 | 102.464 |   |   |
| Group | 255 | 334 | -79 | -0.2365 | 30244 | 39599 | -0.2362 | 118.604 | 118.56 |   |   |
| Total | 1420 | 1559 | -139 | -0.0892 | 171924 | 185435 | -0.0729 | 121.073 | 118.945 |   |   |
| Not in the figures above (tentative): Borderlands Archaeology Society, Oct 15-17, 96 room nights, \$14,304. Signed, deposit not yet recorded (due May 22). |   |   |   |   |   |   |   |   |   |   |   |
| Not in the figures above (tentative): Baja Arizona Randonneurs, Aug 14-15, 30 room nights, \$3,120. Not signed. |   |   |   |   |   |   |   |   |   |   |   |
| Occupancy is on all 46 rooms, including the four casitas closed July 6 to August 28. |   |   |   |   |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Data**

| property | stay\_date | stay\_month | segment | otb\_nights | otb\_rev | stly\_nights | stly\_rev |
|---|---|---|---|---|---|---|---|
| OCI | 2026-06-01 | 2026-06 | Corporate | 4 | 380 | 2 | 188 |
| OCI | 2026-06-01 | 2026-06 | Direct | 4 | 459 | 12 | 1379 |
| OCI | 2026-06-01 | 2026-06 | Discount | 3 | 303 | 2 | 199 |
| OCI | 2026-06-01 | 2026-06 | OTA | 6 | 680 | 6 | 667 |
| OCI | 2026-06-02 | 2026-06 | Corporate | 2 | 200 | 2 | 190 |
| OCI | 2026-06-02 | 2026-06 | Direct | 4 | 462 | 8 | 897 |
| OCI | 2026-06-02 | 2026-06 | Discount | 2 | 211 | 4 | 402 |
| OCI | 2026-06-02 | 2026-06 | OTA | 4 | 444 | 4 | 456 |
| OCI | 2026-06-03 | 2026-06 | Corporate | 1 | 101 | 2 | 199 |
| OCI | 2026-06-03 | 2026-06 | Direct | 4 | 465 | 11 | 1250 |
| OCI | 2026-06-03 | 2026-06 | Discount | 2 | 204 | 2 | 214 |
| OCI | 2026-06-03 | 2026-06 | OTA | 3 | 339 | 3 | 338 |
| OCI | 2026-06-04 | 2026-06 | Corporate | 0 | 0 | 2 | 203 |
| OCI | 2026-06-04 | 2026-06 | Direct | 4 | 465 | 9 | 1040 |
| OCI | 2026-06-04 | 2026-06 | Discount | 2 | 204 | 1 | 108 |
| OCI | 2026-06-04 | 2026-06 | OTA | 5 | 573 | 5 | 562 |
| OCI | 2026-06-05 | 2026-06 | Corporate | 1 | 101 | 1 | 92 |
| OCI | 2026-06-05 | 2026-06 | Direct | 4 | 531 | 7 | 807 |
| OCI | 2026-06-05 | 2026-06 | Discount | 2 | 239 | 0 | 0 |
| OCI | 2026-06-05 | 2026-06 | OTA | 4 | 502 | 3 | 351 |
| OCI | 2026-06-06 | 2026-06 | Corporate | 1 | 116 | 1 | 111 |
| OCI | 2026-06-06 | 2026-06 | Direct | 1 | 138 | 5 | 652 |
| OCI | 2026-06-06 | 2026-06 | Discount | 2 | 239 | 0 | 0 |
| OCI | 2026-06-06 | 2026-06 | Group | 0 | 0 | 11 | 1199 |
| OCI | 2026-06-06 | 2026-06 | OTA | 7 | 872 | 6 | 767 |
| OCI | 2026-06-07 | 2026-06 | Corporate | 2 | 204 | 1 | 103 |
| OCI | 2026-06-07 | 2026-06 | Direct | 2 | 247 | 4 | 527 |
| OCI | 2026-06-07 | 2026-06 | Group | 0 | 0 | 11 | 1199 |
| OCI | 2026-06-07 | 2026-06 | OTA | 5 | 556 | 7 | 895 |
| OCI | 2026-06-08 | 2026-06 | Corporate | 2 | 201 | 1 | 90 |
| OCI | 2026-06-08 | 2026-06 | Direct | 1 | 121 | 4 | 445 |
| OCI | 2026-06-08 | 2026-06 | Discount | 1 | 103 | 1 | 95 |
| OCI | 2026-06-08 | 2026-06 | Group | 0 | 0 | 9 | 981 |
| OCI | 2026-06-08 | 2026-06 | OTA | 5 | 554 | 5 | 564 |
| OCI | 2026-06-09 | 2026-06 | Corporate | 3 | 293 | 0 | 0 |
| OCI | 2026-06-09 | 2026-06 | Direct | 0 | 0 | 4 | 434 |
| OCI | 2026-06-09 | 2026-06 | Discount | 1 | 103 | 0 | 0 |
| OCI | 2026-06-09 | 2026-06 | OTA | 4 | 437 | 7 | 788 |
| OCI | 2026-06-10 | 2026-06 | Corporate | 1 | 92 | 0 | 0 |
| OCI | 2026-06-10 | 2026-06 | Direct | 2 | 228 | 4 | 445 |
| OCI | 2026-06-10 | 2026-06 | Discount | 1 | 103 | 0 | 0 |
| OCI | 2026-06-10 | 2026-06 | OTA | 2 | 223 | 10 | 1119 |
| OCI | 2026-06-11 | 2026-06 | Corporate | 2 | 184 | 0 | 0 |
| OCI | 2026-06-11 | 2026-06 | Direct | 2 | 228 | 4 | 450 |
| OCI | 2026-06-11 | 2026-06 | Discount | 1 | 113 | 0 | 0 |
| OCI | 2026-06-11 | 2026-06 | OTA | 4 | 459 | 9 | 1008 |
| OCI | 2026-06-12 | 2026-06 | Corporate | 1 | 104 | 0 | 0 |
| OCI | 2026-06-12 | 2026-06 | Direct | 4 | 504 | 6 | 680 |
| OCI | 2026-06-12 | 2026-06 | Discount | 3 | 355 | 1 | 102 |
| OCI | 2026-06-12 | 2026-06 | Group | 12 | 1380 | 0 | 0 |
| OCI | 2026-06-12 | 2026-06 | OTA | 4 | 524 | 8 | 884 |
| OCI | 2026-06-13 | 2026-06 | Corporate | 1 | 107 | 1 | 97 |
| OCI | 2026-06-13 | 2026-06 | Direct | 7 | 883 | 3 | 381 |
| OCI | 2026-06-13 | 2026-06 | Discount | 6 | 711 | 0 | 0 |
| OCI | 2026-06-13 | 2026-06 | Group | 12 | 1380 | 0 | 0 |
| OCI | 2026-06-13 | 2026-06 | OTA | 3 | 399 | 5 | 637 |
| OCI | 2026-06-14 | 2026-06 | Corporate | 0 | 0 | 1 | 97 |
| OCI | 2026-06-14 | 2026-06 | Direct | 5 | 575 | 10 | 1264 |
| OCI | 2026-06-14 | 2026-06 | Discount | 5 | 515 | 1 | 110 |

… (532 more rows in the original file)

**Sheet: Inventory**

| stay\_month | days | room\_nights\_available | room\_nights\_out\_of\_order |
|---|---|---|---|
| 2026-06 | 30 | 1380 | 0 |
| 2026-07 | 31 | 1426 | 104 |
| 2026-08 | 31 | 1426 | 112 |
| 2026-09 | 30 | 1380 | 0 |
| 2026-10 | 31 | 1426 | 0 |

**Sheet: Notes**

- How this workbook is refreshed
- 1. Load the mart (Monday morning, Sunday night close).
- 2. Run:  SELECT \* FROM v\_check\_rate\_codes   It must come back empty. If not, a rate code is missing and its rooms will not show.
- 3. Run:  SELECT \* FROM v\_pace\_export WHERE property = 'OCI'
- 4. Clear the Data tab, then paste, headers included. Change the as-of date in Dashboard!D3.
- 5. Roll the five months in Dashboard!B11:B15 forward when the month turns. Update Inventory and the month list in Dashboard!E33 to match.
- 6. Update the commentary lines in Dashboard!B42:B44.
- 7. Email to Andrea, copy Svetlana.
- Metric wording is in Metric\_Definitions\_v2.3.
- Last refreshed 2026-05-12, from the Sunday 2026-05-10 close. Replaces the file sent Monday 2026-05-11.
- What changed from the file sent Monday
- Data tab: new extract from the corrected pace\_views.sql. Same columns.
- Dashboard formulas: the month and segment sums stopped at Data row 550 and missed the last rows of October. They now read to row 2000.
- Dashboard!J16 and K16: total ADR was the plain average of the five monthly ADRs. It is now total revenue divided by total rooms, as in the definitions.
- Dashboard!B42:B44: three commentary lines added under the segment table. Nothing else on the page has moved.
- Check to the front desk report (OCI\_PMS\_Rooms\_On\_Books\_2026-05-10)
- 1,638 rooms on that report, less 66 complimentary and house-use, less 126 tentative groups, less 26 wedding rooms past their May 1 cut-off = 1,420 on this dashboard.

## OCI\_Pace\_Note\_2026-05-12.docx

[Open the file](output/OCI_Pace_Note_2026-05-12.docx) · Word document, 40 KB

Ocotillo Court Inn \| For Jeffrey Garza and John Lane \| May 12, 2026  
On the books at close of business Sunday, May 10, 2026, against the same date last year. “Rooms” means room nights; revenue is room revenue before tax.

#### The short answer

**We are behind last year, not ahead.** We have 1,420 rooms on the books against 1,559 a year ago: 139 fewer, or **8.9% behind**. Revenue is \$171,924 against \$185,435, **7.3% behind**. Average rate is up slightly, \$121.07 against \$118.94.

**The “20% ahead” figure was wrong.** It came from errors in the dashboard, mostly a last-year column that was far too low. With those errors fixed, we were also behind at every Sunday close in April, by roughly 9% to 10% (May to September, the months the dashboard covered then).

| **Month** | **Rooms** | **Last yr** | **Change** | **%**     | **Revenue**   | **Last yr**   | **%**     | **Avg rate** | **Occ.**  |
|-----------|-----------|-------------|------------|-----------|---------------|---------------|-----------|--------------|-----------|
| June      | 326       | 394         | -68        | -17.3%    | \$37,403      | \$45,042      | -17.0%    | \$114.73     | 23.6%     |
| July      | 323       | 322         | +1         | +0.3%     | \$33,893      | \$32,682      | +3.7%     | \$104.93     | 22.7%     |
| August    | 208       | 185         | +23        | +12.4%    | \$21,702      | \$19,676      | +10.3%    | \$104.34     | 14.6%     |
| September | 272       | 354         | -82        | -23.2%    | \$33,781      | \$42,599      | -20.7%    | \$124.19     | 19.7%     |
| October   | 291       | 304         | -13        | -4.3%     | \$45,145      | \$45,436      | -0.6%     | \$155.14     | 20.4%     |
| **Total** | **1,420** | **1,559**   | **-139**   | **-8.9%** | **\$171,924** | **\$185,435** | **-7.3%** | **\$121.07** | **20.2%** |

**One cancelled group explains most of the gap.** This time last year we were holding 135 rooms (\$16,740) in September for Cholla Health’s training. They cancelled on July 22. It belongs in the comparison because it was on the books that day, but without it we are about level: 1,420 rooms against 1,424, with revenue 1.9% ahead.

**June is the real soft spot:** 68 rooms (17%) behind, and it starts in under three weeks. August is ahead by 23 rooms and July is level.

#### What was wrong with the dashboard

**Last year was understated (1,161 shown, 1,559 correct).** It left out bookings that were on the books last May but later cancelled or never arrived, including Cholla Health. It also lost TripNest bookings that were moved over when we changed front desk systems last June.

**This year had five errors that partly hid each other (1,396 shown, 1,420 correct):**

| **This year’s rooms**                                                                         | **Rooms** |
|-----------------------------------------------------------------------------------------------|-----------|
| Monday’s dashboard                                                                            | 1,396     |
| Group rooms counted twice, once in the block and again when the guest booked                  | –120      |
| Wedding rooms (June 12–14) not booked by the May 1 cut-off, so no longer held                 | –26       |
| Rate codes new in March (Arizona resident, summer saver, TripNest prepaid) that were left out | +133      |
| Late-October rooms missed because a spreadsheet formula stopped short                         | +26       |
| Bookings taken Sunday evening, which were being dated Monday                                  | +11       |
| **Corrected dashboard**                                                                       | **1,420** |

The missing rate codes also made two month-end reports low. March should read 1,233 rooms and \$240,226 (it said 1,120 and \$219,742). April should read 979 rooms and \$179,221 (it said 864 and \$159,650).

#### Answers to the questions raised

**Why does the front desk report say 1,638? Should the cancelled filter come off?** No, leave it on. Taking it off would add 84 room nights that guests have already cancelled. The front desk report is right for what it shows, but it includes rooms we do not count as sold. Allowing for those, the two agree on every night from June through October:

| **Front desk report to dashboard**                                            | **Rooms** |
|-------------------------------------------------------------------------------|-----------|
| Front desk report, Sunday’s close                                             | 1,638     |
| Complimentary and house-use rooms                                             | –66       |
| Tentative groups: archaeology 96, cyclists 30                                 | –126      |
| Wedding rooms past the May 1 cut-off, still showing as held at the front desk | –26       |
| **Corrected dashboard**                                                       | **1,420** |

**July’s average rate of \$75.90.** Andrea was right to question it. The correct figure is **\$104.93**. Group blocks were counted as rooms with no revenue against them, which dragged the average down. The lowest rate on any paying room booked for July is \$80.

**The archaeology group (October 15–17, 96 rooms, \$14,304).** It is signed, but the \$3,576 deposit is due May 22 and we have no record of it yet. A group counts only once it is signed and the deposit is posted, so for now it is **tentative** and outside the totals. If it had been in on Sunday, we would be at 1,516 rooms, 2.8% behind, with revenue 0.4% ahead. The August cyclists (30 rooms, \$3,120) are also tentative and have not signed.

**The four casitas (July 6 to August 28).** We have left them in the room count. Market reports normally keep rooms in unless they are closed for six months or more, and these are closed for under eight weeks. Taking them out would raise our percentage without one more guest, and it would no longer compare fairly with the Tucson report. John can confirm how his report treats short closures. For reference:

| **Occupancy on the books** | **July** | **August** | **June–October** |
|----------------------------|----------|------------|------------------|
| All 46 rooms (dashboard)   | 22.7%    | 14.6%      | 20.2%            |
| Without the four casitas   | 24.4%    | 15.8%      | 20.8%            |

These percentages are bookings so far, not final occupancy, so they will sit well below a market report of months already finished. For that comparison, use our month-end figures.
