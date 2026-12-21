# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Austin\_Johnston\_settlement\_and\_reports.eml

[Open the file](inputs/Austin_Johnston_settlement_and_reports.eml) · email, 2 KB

```
From: Linda Austin <l.austin@skerrypacific.com>
To: Emeka Peters <e.peters@skerrypacific.com>
Cc: Janice Johnston <j.johnston@skerrypacific.com>
Date: Thu, 05 Mar 2026 09:47:10 -0800
Subject: RE: RE: Longline 3 - what matters to you

Hi Emeka,

From the settlement side:

- The interim run is Wednesday 25 March, 7 in the morning, for everything delivered 20 January to 22 March. We take R-114 as it stands, net it against the adjustments, and the money goes out the next day. About 150 boats.
- What we pay per boat is gross by pay_to. If a boat has an assignment to a lender the payee on the vessel record is the lender and that's where the check goes. If it's blank it goes to the owner.
- Late price agreements are the reason I've been asking for this since last spring. Every one that lands after its date I have to work out by hand, boat by boat. It's two days for Richard each settlement. We can do it again on the 25th, we'd just rather not.
- When you report, please give it to me in dollars. Row counts don't tell me who I have to call.

If it has to slip, tell me by the 13th so I can book Richard.

Linda Austin
Settlement Accounting

-----Original Message-----
From: Janice Johnston
Sent: Wednesday, March 4, 2026 3:12 PM
To: Emeka Peters
Cc: Linda Austin
Subject: RE: Longline 3 - what matters to you

R-102, R-114 and R-115 are plain views in the warehouse, the definitions are in the snapshot. The workbooks on top only read them. I have no work planned for this release, as I understood it nothing changes on our side. Shout if I've got that wrong. I can turn a view change round in a day but it has to go in with the change, not after.

Janice
BI and Reporting
```

## Longline\_3.0\_Cutover\_Plan.xlsx

[Open the file](inputs/Longline_3.0_Cutover_Plan.xlsx) · Excel workbook, 9 KB

**Sheet: Options**

| Longline 3.0 cutover: options for Change Board, Thu 12 March 2026, 14:00 |   |   |   |   |
|---|---|---|---|---|
| Option | What happens | For | Against | Raised by |
| A | All six feeds go to 3.0 on Sat 14 March. | Late agreements load themselves before the 25 March settlement. Off LL-APP02 with two weeks to spare. | One weekend between sign-off and go-live. | Dmitri Novak |
| B | Staged. Migrate on 14 March and run only settlement\_adj and pallet\_move on 3.0 from that night. The other four feeds stay on 2.6.4 against the same warehouse until a later window. | Small first step. Clears the pallet locking. Ticket and price loads are not touched before settlement. | Two releases in the schedule for some weeks. LL-APP02 may still be needed. | Arthur Greene |
| C | All six feeds in a later window. Date to be named. | More time. | LL-APP02 goes on 31 March. Settlement keys late agreements by hand on 25 March, as now. | Janice Johnston |

**Sheet: Calendar**

| Release calendar, March and April 2026 |   |   |   |
|---|---|---|---|
| Date | What | Open for cutover? | Note |
| 2026-03-11 | Test report due, 10:00 |   |   |
| 2026-03-12 | Change Board, 14:00 |   |   |
| 2026-03-13 | Last day to extend LL-APP02, 12:00 noon |   | See Hosts |
| 2026-03-14 | Cutover window, Sat 18:00 to Sun 06:00 | Yes | Held for Longline |
| 2026-03-21 | Cutover window, Sat 18:00 to Sun 06:00 | Yes | Provisional. Shared with the Inventory patch, which can move |
| 2026-03-25 | A season interim settlement run | No | Reads R-114 and R-115 at 07:00 |
| 2026-03-27 | Quarter-end freeze starts | No | No production changes 27 March to 3 April |
| 2026-03-31 | LL-APP02 switched off | No | Unless extended |
| 2026-04-04 | Easter weekend | No | No cover |
| 2026-04-11 | Cutover window, Sat 18:00 to Sun 06:00 | Yes | Free |
| 2026-04-18 | Cutover window, Sat 18:00 to Sun 06:00 | Yes | Free, but final settlement data locks on the 20th |
| 2026-04-22 | A season final settlement run | No | Reads R-114 and R-115 at 07:00 |

**Sheet: Runbook**

| Cutover runbook, draft 2 |   |   |   |
|---|---|---|---|
| Step | Time (Sat) | Action | Who |
| 1 | 17:30 | Confirm Saturday 02:05 load finished on 2.6.4, all six feeds OK | Operations |
| 2 | 18:00 | Pause the scheduler on LL-APP02 | Operations |
| 3 | 18:10 | Copy feeds.json and longline 3.0 to LL-APP07 | D. Novak |
| 4 | 18:30 | Run migrate against production | D. Novak |
| 5 | 18:40 | longline status: schema 3, six watermarks | D. Novak |
| 6 | 18:50 | Point the scheduler at LL-APP07 | Operations |
| 7 | 02:05 Sun | First night on 3.0 | Scheduler |
| 8 | 02:45 Sun | Check six feeds OK and control BALANCED on each | Operations |
| 9 | 03:15 Sun | If step 8 fails: pause the scheduler, point it back at LL-APP02 and rerun the night on 2.6.4 | Operations |
| 10 | 05:30 Sun | Tell Settlement, Inventory and BI. Close the change | A. Greene |

**Sheet: Hosts**

| Hosts and storage |   |   |   |
|---|---|---|---|
| Host | Runs | Position | Contact |
| LL-APP02 | Longline 2.6.4 | Operating system out of support. Rack space given up from Tue 31 March. Can be kept to 30 April for \$11,400, if the request reaches Jonathan by noon on Fri 13 March. After that the space is let. | Jonathan Sims |
| LL-APP07 | Longline 3.0 | Built and patched. Security cleared it for Longline 3.x only, so 2.6.4 cannot be installed here. | Jonathan Sims |
| DW-PROD1 | Warehouse | Backed up every night at 00:30. Backups kept 14 days. A full restore takes about 50 minutes. | Jonathan Sims |
| NAS-LAND | Landing files | Kept 7 days, then purged. | Jonathan Sims |

## Longline\_3.0\_Release\_Notes.docx

[Open the file](inputs/Longline_3.0_Release_Notes.docx) · Word document, 38 KB

**Longline 3.0 release notes**

3.0.0rc2, built 3 March 2026. Dmitri Novak, Data Platform Engineering. Replaces rc1 (12 February). Production is 2.6.4.

#### What is new

- **Late agreements.** Price agreements and vessel changes that arrive after the fact now slot into history where they belong. Ticket lines already loaded are re-pointed and repriced. No more LATE_EFFECTIVE rejects for Settlement to key.

- **Plant time.** business_date follows the plant's own time zone, from dim_plant.tz_name. Expect deliveries between 23:00 and midnight Alaska time to move back a day compared with 2.6.4, and Adak and Atka deliveries from 22:00.

- **Hash change detection.** Dimension rows are compared by a single SHA-256 digest of the tracked attributes and not column by column. The digest is kept in row_hash.

- **Chunked commits.** Files load in chunks of chunk_size rows (5,000), each with its own commit. The watermark moves with the chunk, so a restart picks up where the last one stopped. 2.6.4 held one transaction for the whole file, and the long pallet nights were locking Inventory out.

- **Vessel placeholders.** Tickets for a vessel we have not been sent yet get a placeholder that is filled in later.

- **Control line.** Every run prints a control result, BALANCED or OUT, next to the counts.

#### What changes in the warehouse

Run migrate once per warehouse before the first 3.0 load. It takes about four minutes on production and runs in one transaction. It covers every dimension and every watermark.

| **Item**                      | **2.6.4**                                    | **3.0**                                                                          |
|-------------------------------|----------------------------------------------|----------------------------------------------------------------------------------|
| dim\_\*.eff_to                | Last day the version is in force (inclusive) | First day it is no longer in force (exclusive). Open versions stay at 9999-12-31 |
| dim\_\*.row_hash, is_inferred | Not there                                    | Added and filled                                                                 |
| ctl_watermark.watermark       | 2026-03-05 10:02                             | 2026-03-05T10:02Z                                                                |
| ctl_schema.version            | 2                                            | 3                                                                                |

Fact tables, ctl_run and ctl_reject keep their layout. feeds.json is shared; 2.6.4 ignores the settings it does not know.

#### Settings

| **Setting**     | **Default**     | **Use**                                                                      |
|-----------------|-----------------|------------------------------------------------------------------------------|
| chunk_size      | 5000            | Rows per commit.                                                             |
| max_reject_pct  | 2.0 (price 100) | Stops the feed when rejects pass this share of the rows handled so far.      |
| overlap_minutes | 0               | Reads this many minutes back from the watermark. For sources that post late. |

#### Commands

python longline_3.0.0rc2.py --db WAREHOUSE --config feeds.json migrate

python longline_3.0.0rc2.py --db WAREHOUSE --config feeds.json night LANDING_DIR YYYY-MM-DD

python longline_3.0.0rc2.py --db WAREHOUSE --config feeds.json run FEED FILE YYYY-MM-DD

python longline_3.0.0rc2.py --db WAREHOUSE --config feeds.json status

The same commands work for 2.6.4, less migrate. Python 3.9 or later, standard library only (on Windows add the tzdata package). Exit code is 0 when every feed is OK, 1 when one is not, 2 when the command could not run.

#### Changes since rc1

- LL-412 Reject rows no longer lost when the chunk rolls back.

- LL-415 Adak and Atka use America/Adak, not America/Anchorage.

- LL-419 migrate refuses to run a second time.

- LL-423 Zone lookups were most of the run time on pallet nights. Now about a third quicker.

- LL-426 Placeholder vessels keep their key when the real row arrives.

#### Known issues

- LL-430 status prints feeds in alphabetical order and not load order. Cosmetic.

- LL-431 A file with no rows still writes a ctl_run line. Same as 2.6.4.

## Longline\_3\_Requirements\_v1.4.docx

[Open the file](inputs/Longline_3_Requirements_v1.4.docx) · Word document, 39 KB

**Longline 3 requirements**

Skerry Pacific Seafoods, Data Platform. Version 1.4, 22 January 2026. Owner: Ruth Hughes.

Longline loads the corporate warehouse every night from six extracts. Settlement Accounting, Inventory and Sales all read what it leaves behind. These are the rules release 3.0 has to meet. Rules marked "new" are the reason for the release; the others already applied to 2.x and still do.

#### 1. What it loads

| **Feed**       | **Kind**               | **Goes to**         | **Key**                         |
|----------------|------------------------|---------------------|---------------------------------|
| plant          | Dimension with history | dim_plant           | plant_code                      |
| vessel         | Dimension with history | dim_vessel          | vessel_id (ADF&G number)        |
| price          | Dimension with history | dim_price           | plant_code, species_code, grade |
| fish_ticket    | Fact, insert or amend  | fact_fish_ticket    | ticket_no, line_no              |
| settlement_adj | Fact, insert only      | fact_settlement_adj | none                            |
| pallet_move    | Fact, insert only      | fact_pallet_move    | none                            |

#### 2. The extracts

| **No.** | **Rule**                                                                                                                                                                                     |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LR-01   | Extracts are UTF-8 CSV with a header row. updated_at, delivered_at and moved_at are UTC, to the minute. effective_date and posted_date are plain dates.                                      |
| LR-02   | Each extract starts on the minute the one before it ended on, and sends that whole minute again. Rows stamped in that minute after the earlier extract was cut appear only in the later one. |
| LR-03   | Rows in a file are in no promised order.                                                                                                                                                     |
| LR-04   | The settlement ledger and the pallet system do not send a line key. Two identical lines in one file are two separate charges or two separate moves.                                          |
| LR-05   | Every source row ends up in the warehouse once, or is rejected with a reason.                                                                                                                |
| LR-06   | Blank and NULL mean the same thing. Leading and trailing spaces are dropped.                                                                                                                 |

#### 3. Loading

| **No.** | **Rule**                                                                                                                                                                                                                                                                                | **New** |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| LR-07   | A change to any tracked attribute of a plant, vessel or price opens a new version from its effective date and closes the one before. A row that changes nothing leaves the history alone. A second change with the same effective date overwrites the first.                            |         |
| LR-08   | For any key there is at most one version in force on any day.                                                                                                                                                                                                                           |         |
| LR-09   | A dimension row can arrive late, with an effective date earlier than versions already held. It takes its proper place in the history, and is in force from its effective date until the next version starts. 2.x rejects these rows as LATE_EFFECTIVE and Settlement keys them by hand. | new     |
| LR-10   | business_date is the calendar date at the plant when the delivery or move finished, by the plant's own clock on that day. 2.x uses Seattle time for every plant. History is not restated.                                                                                               | new     |
| LR-11   | A row with op = D closes the record from its effective date. Lines loaded before the delete keep their keys. If the record is sent again later it is opened again from the new effective date.                                                                                          |         |
| LR-12   | When a new version covers dates for which ticket lines are already loaded, those lines take the new version's key and, for price, its value.                                                                                                                                            | new     |
| LR-13   | Weight is held in whole pounds, halves rounded up. Adak and Atka weigh in kilograms; 1 kg = 2.20462262 lb, and the rounding comes after the conversion.                                                                                                                                 |         |
| LR-14   | gross_value is weight_lb times price_per_lb, to the cent, halves rounded up.                                                                                                                                                                                                            |         |
| LR-15   | Bad rows go to ctl_reject and the load carries on, unless rejects pass max_reject_pct. The percentage is of the rows handled so far and is checked at every commit. Past the limit the feed stops and is marked ABORTED.                                                                |         |
| LR-16   | After a feed stops for any reason, running the corrected file leaves the warehouse as it would have been had the first attempt never happened. Running a completed file again changes nothing.                                                                                          |         |
| LR-17   | A ticket or adjustment for a vessel the warehouse has never heard of is loaded against a placeholder vessel, which is filled in when the vessel row arrives. 2.x loads these against the UNKNOWN vessel and leaves them there.                                                          | new     |
| LR-18   | Every run reports rows read, inserted, updated, unchanged and rejected. "Unchanged" means the row was compared with what is held and matched it. If any row read is not accounted for the run is marked UNBALANCED.                                                                     |         |

#### 4. Living with it

| **No.** | **Rule**                                                                                                                                                                              |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LR-19   | The published views (R-102, R-114, R-115 and the two current-record views) give the same answers the day after an upgrade as the day before, apart from changes these rules call for. |
| LR-20   | Production can be put back on the previous release inside the cutover window, and the next night loads in full.                                                                       |
| LR-21   | A pallet_move file of 20,000 rows loads in under five minutes. A whole night finishes in under forty.                                                                                 |

#### 5. Severity and the release rule

| **Severity** | **Meaning**                                                                                      |
|--------------|--------------------------------------------------------------------------------------------------|
| S1           | Money, weight, or who gets paid comes out wrong or goes missing, and nothing tells the operator. |
| S2           | A rule is broken, but the operator is told, or the effect stays out of money, weight and payee.  |
| S3           | Untidy. Wording, layout, documentation.                                                          |

A release does not go to production with an open S1 unless there is a workaround, and the workaround has been run against that release and seen to work. Open S2s need an owner and a date. A fault that production already has is logged at its proper severity, but does not hold up a release that makes it no worse.

## Novak\_re\_rc2\_handover.eml

[Open the file](inputs/Novak_re_rc2_handover.eml) · email, 2 KB

```
From: Dmitri Novak <d.novak@skerrypacific.com>
To: Emeka Peters <e.peters@skerrypacific.com>
Cc: Ruth Hughes <r.hughes@skerrypacific.com>
Date: Wed, 04 Mar 2026 16:22:41 -0800
Subject: RE: rc2 - questions before I start

Emeka,

rc2 is the one. All 36 unit tests are green, output is in the folder. Answers to yours:

1. Yes, feeds.json is the production file. Nothing needs changing for cutover.

2. overlap_minutes is there if you see a source posting late around the watermark. Set it to 5 and the rows get picked up on the next night. I left it at 0 because none of our six should need it.

3. migrate is all or nothing. I looked at doing it per feed and dropped it, the dimensions are shared.

4. Turnaround, if you find something. Wording, report lines or a setting: 2 working days. Anything in the load or commit path: 5 working days from the day we agree the list, and then the regression pack has to be run again end to end, which is 3 working days with Pedro and the two environments. I can't squeeze the second part. I said that for rc1 and we did it anyway and it cost us a week.

5. I haven't run it at production volume. Our dev box has the same thinned pallet files as you.

I would like the 14th. Pallet nights are locking Inventory out about twice a week now.

Dmitri

-----Original Message-----
From: Emeka Peters
Sent: Wednesday, March 4, 2026 11:05 AM
To: Dmitri Novak
Subject: rc2 - questions before I start

Hi Dmitri, a few things. Is rc2 final or is there an rc3 coming? Is the feeds.json the real one? What is overlap_minutes for? Can migrate be run for one feed at a time, Arthur is asking? And how fast can you turn something round if we need it?
Thanks, E
```

## feeds.json

[Open the file](inputs/feeds.json) · JSON data, 2 KB

```
{
  "config_version": "2026-02-27",
  "feeds": {
    "plant": {
      "order": 1, "type": "scd2", "handler": "dimension",
      "target": "dim_plant", "sk": "plant_sk",
      "key": ["plant_code"],
      "attrs": ["plant_name", "region", "tz_name", "weight_uom"],
      "carried": [],
      "max_reject_pct": 2.0, "chunk_size": 5000, "overlap_minutes": 0
    },
    "vessel": {
      "order": 2, "type": "scd2", "handler": "dimension",
      "target": "dim_vessel", "sk": "vessel_sk",
      "key": ["vessel_id"],
      "attrs": ["vessel_name", "owner_code", "payee_vendor", "lien_vendor", "home_port", "loa_ft"],
      "carried": [],
      "max_reject_pct": 2.0, "chunk_size": 5000, "overlap_minutes": 0
    },
    "price": {
      "order": 3, "type": "scd2", "handler": "dimension",
      "target": "dim_price", "sk": "price_sk",
      "key": ["plant_code", "species_code", "grade"],
      "attrs": ["price_per_lb"],
      "carried": ["agreement_ref"],
      "max_reject_pct": 100.0, "chunk_size": 5000, "overlap_minutes": 0
    },
    "fish_ticket": {
      "order": 4, "type": "merge", "handler": "fish_ticket",
      "target": "fact_fish_ticket",
      "max_reject_pct": 2.0, "chunk_size": 5000, "overlap_minutes": 0
    },
    "settlement_adj": {
      "order": 5, "type": "insert", "handler": "settlement_adj",
      "target": "fact_settlement_adj",
      "max_reject_pct": 2.0, "chunk_size": 5000, "overlap_minutes": 0
    },
    "pallet_move": {
      "order": 6, "type": "insert", "handler": "pallet_move",
      "target": "fact_pallet_move",
      "max_reject_pct": 2.0, "chunk_size": 5000, "overlap_minutes": 0
    }
  }
}
```

## landing\_2026-02-23\_to\_2026-03-05.zip

[Open the file](inputs/landing_2026-02-23_to_2026-03-05.zip) · ZIP archive, 275 KB

```
README.txt  (512 bytes)
landing/plant_2026-02-23.csv  (78 bytes)
landing/vessel_2026-02-23.csv  (105 bytes)
landing/price_2026-02-23.csv  (146 bytes)
landing/fish_ticket_2026-02-23.csv  (12,276 bytes)
landing/settlement_adj_2026-02-23.csv  (2,810 bytes)
landing/pallet_move_2026-02-23.csv  (85,109 bytes)
landing/plant_2026-02-24.csv  (78 bytes)
landing/vessel_2026-02-24.csv  (269 bytes)
landing/price_2026-02-24.csv  (323 bytes)
landing/fish_ticket_2026-02-24.csv  (9,689 bytes)
landing/settlement_adj_2026-02-24.csv  (2,483 bytes)
landing/pallet_move_2026-02-24.csv  (96,617 bytes)
landing/plant_2026-02-25.csv  (78 bytes)
landing/vessel_2026-02-25.csv  (276 bytes)
landing/price_2026-02-25.csv  (205 bytes)
landing/fish_ticket_2026-02-25.csv  (12,463 bytes)
landing/settlement_adj_2026-02-25.csv  (2,387 bytes)
landing/pallet_move_2026-02-25.csv  (100,528 bytes)
landing/plant_2026-02-26.csv  (178 bytes)
landing/vessel_2026-02-26.csv  (428 bytes)
landing/price_2026-02-26.csv  (87 bytes)
landing/fish_ticket_2026-02-26.csv  (13,999 bytes)
landing/settlement_adj_2026-02-26.csv  (2,495 bytes)
landing/pallet_move_2026-02-26.csv  (100,524 bytes)
landing/plant_2026-02-27.csv  (78 bytes)
landing/vessel_2026-02-27.csv  (436 bytes)
landing/price_2026-02-27.csv  (500 bytes)
landing/fish_ticket_2026-02-27.csv  (11,200 bytes)
landing/settlement_adj_2026-02-27.csv  (2,719 bytes)
landing/pallet_move_2026-02-27.csv  (84,117 bytes)
landing/plant_2026-02-28.csv  (78 bytes)
landing/vessel_2026-02-28.csv  (272 bytes)
landing/price_2026-02-28.csv  (264 bytes)
landing/fish_ticket_2026-02-28.csv  (12,266 bytes)
landing/settlement_adj_2026-02-28.csv  (3,138 bytes)
landing/pallet_move_2026-02-28.csv  (105,279 bytes)
landing/plant_2026-03-01.csv  (78 bytes)
landing/vessel_2026-03-01.csv  (183 bytes)
landing/price_2026-03-01.csv  (323 bytes)
landing/fish_ticket_2026-03-01.csv  (10,545 bytes)
landing/settlement_adj_2026-03-01.csv  (2,262 bytes)
landing/pallet_move_2026-03-01.csv  (96,547 bytes)
landing/plant_2026-03-02.csv  (78 bytes)
landing/vessel_2026-03-02.csv  (189 bytes)
landing/price_2026-03-02.csv  (382 bytes)
landing/fish_ticket_2026-03-02.csv  (10,473 bytes)
landing/settlement_adj_2026-03-02.csv  (2,729 bytes)
landing/pallet_move_2026-03-02.csv  (97,466 bytes)
landing/plant_2026-03-03.csv  (78 bytes)
landing/vessel_2026-03-03.csv  (264 bytes)
landing/price_2026-03-03.csv  (146 bytes)
landing/fish_ticket_2026-03-03.csv  (10,574 bytes)
landing/settlement_adj_2026-03-03.csv  (2,432 bytes)
landing/pallet_move_2026-03-03.csv  (87,525 bytes)
landing/plant_2026-03-04.csv  (78 bytes)
landing/vessel_2026-03-04.csv  (433 bytes)
landing/price_2026-03-04.csv  (205 bytes)
landing/fish_ticket_2026-03-04.csv  (10,549 bytes)
landing/settlement_adj_2026-03-04.csv  (2,686 bytes)
landing/pallet_move_2026-03-04.csv  (89,938 bytes)
landing/plant_2026-03-05.csv  (78 bytes)
landing/vessel_2026-03-05.csv  (190 bytes)
landing/price_2026-03-05.csv  (87 bytes)
landing/fish_ticket_2026-03-05.csv  (12,529 bytes)
landing/settlement_adj_2026-03-05.csv  (2,628 bytes)
landing/pallet_move_2026-03-05.csv  (85,542 bytes)
```

## longline\_2.6.4.py

[Open the file](inputs/longline_2.6.4.py) · Python code, 12 KB

```
#!/usr/bin/env python3
"""
Longline 2.6.4  -  nightly warehouse load utility
Skerry Pacific Seafoods, Data Platform Engineering

  longline_2.6.4.py --db warehouse.db --config feeds.json run FEED FILE BATCH
  longline_2.6.4.py --db warehouse.db --config feeds.json night LANDING_DIR BATCH
  longline_2.6.4.py --db warehouse.db --config feeds.json status

Production release since 2024-09-17.
"""
import argparse
import csv
import json
import os
import sqlite3
import sys
from datetime import date, datetime, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal
from zoneinfo import ZoneInfo

VERSION = "2.6.4"
OPEN_END = "9999-12-31"
KG_TO_LB = 2.2046
PACIFIC = ZoneInfo("America/Los_Angeles")


class Reject(Exception):
    pass


class Abort(Exception):
    pass


def clean(v):
    v = (v or "").strip()
    return v or None


def day_before(iso):
    return (date.fromisoformat(iso) - timedelta(days=1)).isoformat()


def check_date(v):
    try:
        return date.fromisoformat((v or "").strip()).isoformat()
    except ValueError:
        raise Reject("BAD_DATE")


def check_ts(v):
    try:
        return datetime.strptime((v or "").strip(), "%Y-%m-%d %H:%M")
    except ValueError:
        raise Reject("BAD_TIMESTAMP")


def business_date(ts):
    return ts.replace(tzinfo=timezone.utc).astimezone(PACIFIC).date().isoformat()


def to_lb(raw, uom):
    try:
        w = float(raw)
    except (TypeError, ValueError):
        raise Reject("BAD_WEIGHT")
    if w < 0:
        raise Reject("NEGATIVE_WEIGHT")
    if uom == "KG":
        w = w * KG_TO_LB
    return int(round(w))


def money(lb, price):
    if price is None:
        return None
    return float((Decimal(lb) * Decimal(price)).quantize(Decimal("0.01"), ROUND_HALF_UP))


class Loader:
    def __init__(self, db, config):
        self.con = sqlite3.connect(db, isolation_level=None)
        self.con.row_factory = sqlite3.Row
        with open(config) as fh:
            self.cfg = json.load(fh)
        self.species = {r[0] for r in self.con.execute("SELECT species_code FROM ref_species")}

    # ------------------------------------------------------------------ run
    def run(self, feed, path, batch):
        f = self.cfg["feeds"][feed]
        self.f, self.batch = f, batch
        self.n = dict(read=0, ins=0, upd=0, unch=0, rej=0)
        row = self.con.execute("SELECT watermark FROM ctl_watermark WHERE feed=?", (feed,)).fetchone()
        wm = row["watermark"] if row else ""
        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        self.n["read"] = len(rows)
        fresh = [r for r in rows if (r["updated_at"] or "").strip() >= wm]
        self.n["unch"] = len(rows) - len(fresh)
        rejects, status = [], "OK"
        self.con.execute("BEGIN")
        try:
            if f["type"] == "insert":
                # boundary minute is sent again in full, so take it out and put it back
                self.con.execute("DELETE FROM %s WHERE updated_at >= ?" % f["target"], (wm,))
            if f["type"] == "scd2":
                fresh.sort(key=lambda r: (r["effective_date"], r["updated_at"]))
            handler = getattr(self, "load_" + f["handler"])
            for r in fresh:
                try:
                    self.n[handler(r)] += 1
                except Reject as e:
                    self.n["rej"] += 1
                    rejects.append((str(e), json.dumps(r)))
            if fresh and 100.0 * self.n["rej"] / len(fresh) > f["max_reject_pct"]:
                raise Abort("reject limit exceeded")
            stamps = [r["updated_at"].strip() for r in fresh if clean(r["updated_at"])]
            if stamps:
                self.con.execute(
                    "INSERT INTO ctl_watermark(feed, watermark, batch) VALUES (?,?,?) "
                    "ON CONFLICT(feed) DO UPDATE SET watermark=excluded.watermark, batch=excluded.batch",
                    (feed, max(stamps), batch))
            self.con.execute("COMMIT")
        except Abort:
            self.con.execute("ROLLBACK")
            status = "ABORTED"
        self.finish(feed, path, rejects, status)
        return status

    def finish(self, feed, path, rejects, status):
        n = self.n
        cur = self.con.execute(
            "INSERT INTO ctl_run(feed, batch, file_name, version, rows_read, inserted, updated, unchanged,"
            " rejected, status, started_at) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (feed, self.batch, os.path.basename(path), VERSION, n["read"], n["ins"], n["upd"], n["unch"],
             n["rej"], status, datetime.now().isoformat(" ", "seconds")))
        for reason, raw in rejects:
            self.con.execute("INSERT INTO ctl_reject(run_id, feed, reason, raw_row) VALUES (?,?,?,?)",
                             (cur.lastrowid, feed, reason, raw))
        print("%-16s %s read=%d ins=%d upd=%d unch=%d rej=%d  %s" % (
            feed, self.batch, n["read"], n["ins"], n["upd"], n["unch"], n["rej"], status))

    # ----------------------------------------------------------- dimensions
    def load_dimension(self, r):
        f = self.f
        t, sk = f["target"], f["sk"]
        key = [clean(r[k]) for k in f["key"]]
        if None in key:
            raise Reject("MISSING_KEY")
        eff = check_date(r["effective_date"])
        where = " AND ".join("%s=?" % k for k in f["key"])
        cur = self.con.execute("SELECT * FROM %s WHERE %s AND is_current=1" % (t, where), key).fetchone()
        if clean(r["op"]) == "D":
            if cur is None:
                return "unch"
            self.con.execute("UPDATE %s SET eff_to=?, is_current=0, is_deleted=1, batch=? WHERE %s=?" % (t, sk),
                             (day_before(eff), self.batch, cur[sk]))
            return "upd"
        vals = [clean(r[a]) for a in f["attrs"]]
        carried = [clean(r[c]) for c in f["carried"]]
        cols = f["attrs"] + f["carried"]
        if cur is not None:
            if eff < cur["eff_from"]:
                raise Reject("LATE_EFFECTIVE")
            if all(cur[a] == v for a, v in zip(f["attrs"], vals)):
                return "unch"
            if eff == cur["eff_from"]:
                self.con.execute("UPDATE %s SET %s, batch=? WHERE %s=?" % (
                    t, ", ".join("%s=?" % c for c in cols), sk), vals + carried + [self.batch, cur[sk]])
                return "upd"
            self.con.execute("UPDATE %s SET eff_to=?, is_current=0 WHERE %s=?" % (t, sk),
                             (day_before(eff), cur[sk]))
        names = f["key"] + cols + ["eff_from", "eff_to", "is_current", "is_deleted", "batch"]
        self.con.execute("INSERT INTO %s(%s) VALUES (%s)" % (t, ",".join(names), ",".join("?" * len(names))),
                         key + vals + carried + [eff, OPEN_END, 1, 0, self.batch])
        return "upd" if cur is not None else "ins"

    # ---------------------------------------------------------------- facts
    def as_of(self, table, keys, on):
        where = " AND ".join("%s=?" % k for k in keys)
        return self.con.execute(
            "SELECT * FROM %s WHERE %s AND ? BETWEEN eff_from AND eff_to ORDER BY eff_from" % (table, where),
            list(keys.values()) + [on]).fetchone()

    def plant(self, r, on):
        p = self.as_of("dim_plant", {"plant_code": clean(r["plant_code"])}, on)
        if p is None:
            raise Reject("UNKNOWN_PLANT")
        return p

    def load_fish_ticket(self, r):
        ticket, line = clean(r["ticket_no"]), clean(r["line_no"])
        if not ticket or not line:
            raise Reject("MISSING_KEY")
        delivered, stamp = check_ts(r["delivered_at"]), check_ts(r["updated_at"])
        sp, grade = clean(r["species_code"]), clean(r["grade"])
        if sp not in self.species:
            raise Reject("UNKNOWN_SPECIES")
        on = business_date(delivered)
        p = self.plant(r, on)
        lb = to_lb(r["weight"], p["weight_uom"])
        v = self.as_of("dim_vessel", {"vessel_id": clean(r["vessel_id"])}, on)
        pr = self.as_of("dim_price", {"plant_code": p["plant_code"], "species_code": sp, "grade": grade}, on)
        rec = dict(vessel_id=clean(r["vessel_id"]), plant_code=p["plant_code"],
                   vessel_sk=v["vessel_sk"] if v else -1, plant_sk=p["plant_sk"],
                   price_sk=pr["price_sk"] if pr else -1,
                   delivered_at=delivered.strftime("%Y-%m-%d %H:%M"), business_date=on, species_code=sp,
                   grade=grade, weight_lb=lb, gross_value=money(lb, pr["price_per_lb"] if pr else None))
        old = self.con.execute("SELECT * FROM fact_fish_ticket WHERE ticket_no=? AND line_no=?",
                               (ticket, line)).fetchone()
        ts = stamp.strftime("%Y-%m-%d %H:%M")
        if old is None:
            cols = ["ticket_no", "line_no"] + list(rec) + ["updated_at", "batch"]
            self.con.execute("INSERT INTO fact_fish_ticket(%s) VALUES (%s)" % (
                ",".join(cols), ",".join("?" * len(cols))), [ticket, line] + list(rec.values()) + [ts, self.batch])
            return "ins"
        if ts < old["updated_at"] or all(old[k] == rec[k] for k in rec):
            return "unch"
        self.con.execute("UPDATE fact_fish_ticket SET %s, updated_at=?, batch=? WHERE ticket_no=? AND line_no=?" %
                         ", ".join("%s=?" % k for k in rec), list(rec.values()) + [ts, self.batch, ticket, line])
        return "upd"

    def load_settlement_adj(self, r):
        posted, stamp = check_date(r["posted_date"]), check_ts(r["updated_at"])
        try:
            amt = float(Decimal(r["amount"]))
        except Exception:
            raise Reject("BAD_AMOUNT")
        v = self.as_of("dim_vessel", {"vessel_id": clean(r["vessel_id"])}, posted)
        self.con.execute("INSERT INTO fact_settlement_adj(vessel_id, vessel_sk, adj_type, amount, memo, posted_date,"
                         " updated_at, batch) VALUES (?,?,?,?,?,?,?,?)",
                         (clean(r["vessel_id"]), v["vessel_sk"] if v else -1, clean(r["adj_type"]), amt,
                          clean(r["memo"]), posted, stamp.strftime("%Y-%m-%d %H:%M"), self.batch))
        return "ins"

    def load_pallet_move(self, r):
        if not clean(r["pallet_id"]):
            raise Reject("MISSING_KEY")
        moved, stamp = check_ts(r["moved_at"]), check_ts(r["updated_at"])
        on = business_date(moved)
        p = self.plant(r, on)
        self.con.execute("INSERT INTO fact_pallet_move(pallet_id, plant_sk, from_loc, to_loc, weight_lb, moved_at,"
                         " business_date, updated_at, batch) VALUES (?,?,?,?,?,?,?,?,?)",
                         (clean(r["pallet_id"]), p["plant_sk"], clean(r["from_loc"]), clean(r["to_loc"]),
                          to_lb(r["weight"], p["weight_uom"]), moved.strftime("%Y-%m-%d %H:%M"), on,
                          stamp.strftime("%Y-%m-%d %H:%M"), self.batch))
        return "ins"

    # ---------------------------------------------------------------- night
    def night(self, landing, batch):
        worst = 0
        for feed in sorted(self.cfg["feeds"], key=lambda k: self.cfg["feeds"][k]["order"]):
            path = os.path.join(landing, "%s_%s.csv" % (feed, batch))
            if not os.path.exists(path):
                print("%-16s %s no file" % (feed, batch))
                continue
            if self.run(feed, path, batch) != "OK":
                worst = 1
        return worst

    def status(self):
        for r in self.con.execute("SELECT * FROM ctl_watermark ORDER BY feed"):
            print("%-16s %-20s %s" % (r["feed"], r["watermark"], r["batch"]))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="longline", description="Longline " + VERSION)
    ap.add_argument("--db", required=True)
    ap.add_argument("--config", required=True)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run")
    p.add_argument("feed"), p.add_argument("file"), p.add_argument("batch")
    p = sub.add_parser("night")
    p.add_argument("landing"), p.add_argument("batch")
    sub.add_parser("status")
    a = ap.parse_args(argv)
    ll = Loader(a.db, a.config)
    if a.cmd == "run":
        return 0 if ll.run(a.feed, a.file, a.batch) == "OK" else 1
    if a.cmd == "night":
        return ll.night(a.landing, a.batch)
    ll.status()
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## longline\_3.0.0rc2.py

[Open the file](inputs/longline_3.0.0rc2.py) · Python code, 20 KB

```
#!/usr/bin/env python3
"""
Longline 3.0.0rc2  -  nightly warehouse load utility
Skerry Pacific Seafoods, Data Platform Engineering

  longline_3.0.0rc2.py --db warehouse.db --config feeds.json migrate
  longline_3.0.0rc2.py --db warehouse.db --config feeds.json run FEED FILE BATCH
  longline_3.0.0rc2.py --db warehouse.db --config feeds.json night LANDING_DIR BATCH
  longline_3.0.0rc2.py --db warehouse.db --config feeds.json status

Release candidate 2, built 2026-03-03. See Longline_3.0_Release_Notes.docx.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sqlite3
import sys
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from zoneinfo import ZoneInfo

VERSION = "3.0.0rc2"
SCHEMA = 3
OPEN_END = "9999-12-31"
INFERRED_FROM = "1900-01-01"
KG_TO_LB = Decimal("2.2046")
CENT = Decimal("0.01")


class LonglineError(Exception):
    """Stops the command with a message."""


class RowReject(Exception):
    """Sends one row to ctl_reject and carries on."""


class ChunkAbort(Exception):
    """Rolls back the chunk in hand and stops the feed."""


# --------------------------------------------------------------------------- values
def clean(v):
    """Trim, and treat a blank as NULL (LR-06)."""
    if v is None:
        return None
    v = str(v).strip()
    return v or None


def parse_date(v):
    try:
        return date.fromisoformat((v or "").strip()).isoformat()
    except ValueError:
        raise RowReject("BAD_DATE")


def parse_utc(v):
    try:
        return datetime.strptime((v or "").strip(), "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
    except ValueError:
        raise RowReject("BAD_TIMESTAMP")


def stamp(ts):
    """Watermark form: 2026-02-23T10:00Z."""
    return ts.strftime("%Y-%m-%dT%H:%MZ")


def unstamp(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc)


def raw(ts):
    return ts.strftime("%Y-%m-%d %H:%M")


def pounds(value, uom):
    try:
        w = Decimal((value or "").strip())
    except InvalidOperation:
        raise RowReject("BAD_WEIGHT")
    if w < 0:
        raise RowReject("NEGATIVE_WEIGHT")
    if uom == "KG":
        w *= KG_TO_LB
    return int(w.quantize(Decimal(1), ROUND_HALF_UP))


def extend(lb, price):
    if price is None:
        return None
    return float((Decimal(lb) * Decimal(price)).quantize(CENT, ROUND_HALF_UP))


def row_hash(values):
    """One digest over the tracked attributes, in config order."""
    parts = [v for v in (clean(x) for x in values) if v is not None]
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------- run counts
@dataclass
class Counts:
    read: int = 0
    inserted: int = 0
    updated: int = 0
    unchanged: int = 0
    rejected: int = 0

    def close(self):
        self.unchanged = self.read - self.inserted - self.updated - self.rejected

    @property
    def balanced(self):
        return self.read == self.inserted + self.updated + self.unchanged + self.rejected


# --------------------------------------------------------------------------- loader
class Loader:
    def __init__(self, db, config):
        if not os.path.exists(db):
            raise LonglineError("no such warehouse: %s" % db)
        self.con = sqlite3.connect(db, isolation_level=None)
        self.con.row_factory = sqlite3.Row
        with open(config, encoding="utf-8") as fh:
            self.cfg = json.load(fh)["feeds"]
        self.species = {r[0] for r in self.con.execute("SELECT species_code FROM ref_species")}

    def schema_version(self):
        return self.con.execute("SELECT version FROM ctl_schema").fetchone()[0]

    # ---- migrate ----------------------------------------------------------
    def migrate(self):
        """2.x warehouse to 3.0. Runs once per warehouse, in a single transaction."""
        if self.schema_version() >= SCHEMA:
            raise LonglineError("warehouse is already at schema %d" % self.schema_version())
        c = self.con
        c.execute("BEGIN")
        for feed in self.cfg.values():
            if feed["type"] != "scd2":
                continue
            t, sk = feed["target"], feed["sk"]
            c.execute("ALTER TABLE %s ADD COLUMN row_hash TEXT" % t)
            c.execute("ALTER TABLE %s ADD COLUMN is_inferred INTEGER NOT NULL DEFAULT 0" % t)
            for r in c.execute("SELECT * FROM %s" % t).fetchall():
                eff_to = r["eff_to"]
                if eff_to != OPEN_END:
                    eff_to = (date.fromisoformat(eff_to) + timedelta(days=1)).isoformat()
                c.execute("UPDATE %s SET row_hash=?, eff_to=? WHERE %s=?" % (t, sk),
                          (row_hash(r[a] for a in feed["attrs"]), eff_to, r[sk]))
        for r in c.execute("SELECT feed, watermark FROM ctl_watermark").fetchall():
            c.execute("UPDATE ctl_watermark SET watermark=? WHERE feed=?",
                      (stamp(parse_utc(r["watermark"])), r["feed"]))
        c.execute("UPDATE ctl_schema SET version=?", (SCHEMA,))
        c.execute("COMMIT")
        print("warehouse migrated to schema %d" % SCHEMA)

    # ---- run one feed -----------------------------------------------------
    def run(self, feed, path, batch):
        if self.schema_version() != SCHEMA:
            raise LonglineError("warehouse is at schema %d, run migrate first" % self.schema_version())
        self.name, self.feed, self.batch = feed, self.cfg[feed], batch
        self.counts = Counts()
        self._utc_offset = {}
        f = self.feed

        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        self.counts.read = len(rows)

        mark = self.watermark()
        since = unstamp(mark) - timedelta(minutes=f["overlap_minutes"]) if mark else None
        fresh = [r for r in rows if self.is_fresh(r, since)]
        if f["type"] == "scd2":
            fresh.sort(key=lambda r: (r["effective_date"], r["updated_at"]))

        status, rejects, done = "OK", [], 0
        size = f["chunk_size"]
        for start in range(0, len(fresh), size):
            chunk = fresh[start:start + size]
            before = Counts(**vars(self.counts))
            self.con.execute("BEGIN")
            try:
                self.load_chunk(chunk, rejects)
                done += len(chunk)
                if 100.0 * self.counts.rejected / done > f["max_reject_pct"]:
                    raise ChunkAbort()
                self.advance(chunk)
                self.con.execute("COMMIT")
            except ChunkAbort:
                self.con.execute("ROLLBACK")
                before.rejected = self.counts.rejected
                self.counts, status = before, "ABORTED"
                break
        self.report(path, rejects, status)
        return status

    def is_fresh(self, r, since):
        if since is None:
            return True
        try:
            return parse_utc(r["updated_at"]) > since
        except RowReject:
            return True         # let the row handler reject it properly

    def load_chunk(self, chunk, rejects):
        handler = getattr(self, "load_" + self.feed["handler"])
        for r in chunk:
            self.con.execute("SAVEPOINT r")
            try:
                outcome = handler(r)
                setattr(self.counts, outcome, getattr(self.counts, outcome) + 1)
            except RowReject as e:
                self.con.execute("ROLLBACK TO r")
                self.counts.rejected += 1
                rejects.append((str(e), json.dumps(r)))
            self.con.execute("RELEASE r")

    def watermark(self):
        r = self.con.execute("SELECT watermark FROM ctl_watermark WHERE feed=?", (self.name,)).fetchone()
        return r["watermark"] if r else None

    def advance(self, chunk):
        """Move the watermark with the chunk so a restart does not load it twice (LR-16)."""
        marks = [self.watermark()] if self.watermark() else []
        for r in chunk:
            try:
                marks.append(stamp(parse_utc(r["updated_at"])))
            except RowReject:
                pass
        if marks:
            self.con.execute(
                "INSERT INTO ctl_watermark(feed, watermark, batch) VALUES (?,?,?) "
                "ON CONFLICT(feed) DO UPDATE SET watermark=excluded.watermark, batch=excluded.batch",
                (self.name, max(marks), self.batch))

    def report(self, path, rejects, status):
        n = self.counts
        n.close()
        if status == "OK" and not n.balanced:
            status = "UNBALANCED"
        cur = self.con.execute(
            "INSERT INTO ctl_run(feed, batch, file_name, version, rows_read, inserted, updated, unchanged,"
            " rejected, status, started_at) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (self.name, self.batch, os.path.basename(path), VERSION, n.read, n.inserted, n.updated, n.unchanged,
             n.rejected, status, datetime.now().isoformat(" ", "seconds")))
        for reason, row in rejects:
            self.con.execute("INSERT INTO ctl_reject(run_id, feed, reason, raw_row) VALUES (?,?,?,?)",
                             (cur.lastrowid, self.name, reason, row))
        print("%-16s %s read=%d inserted=%d updated=%d unchanged=%d rejected=%d  %s  control: %s" % (
            self.name, self.batch, n.read, n.inserted, n.updated, n.unchanged, n.rejected, status,
            "BALANCED" if n.balanced else "OUT"))

    # ---- dimensions -------------------------------------------------------
    def load_dimension(self, r):
        f, c = self.feed, self.con
        t, sk = f["target"], f["sk"]
        key = [clean(r[k]) for k in f["key"]]
        if None in key:
            raise RowReject("MISSING_KEY")
        eff = parse_date(r["effective_date"])
        where = " AND ".join("%s=?" % k for k in f["key"])
        versions = c.execute("SELECT * FROM %s WHERE %s ORDER BY eff_from" % (t, where), key).fetchall()
        latest = versions[-1] if versions else None

        if clean(r["op"]) == "D":
            if latest is None or not latest["is_current"]:
                return "unchanged"
            c.execute("UPDATE %s SET eff_to=?, is_current=0, is_deleted=1, batch=? WHERE %s=?" % (t, sk),
                      (eff, self.batch, latest[sk]))
            return "updated"

        cols = f["attrs"] + f["carried"]
        vals = [clean(r[a]) for a in cols]
        digest = row_hash(r[a] for a in f["attrs"])

        if latest is not None:
            if latest["is_inferred"]:
                self.overwrite(latest[sk], cols, vals, digest)
                return "updated"
            # most rows in a resend carry no change at all, so get those out of the way first
            if latest["row_hash"] == digest:
                return "unchanged"

        cover = next((v for v in versions if v["eff_from"] <= eff < v["eff_to"]), None)
        if cover is not None and cover["row_hash"] == digest:
            return "unchanged"
        if cover is not None and cover["eff_from"] == eff:
            self.overwrite(cover[sk], cols, vals, digest)
            self.repoint(key, cover[sk], eff, cover["eff_to"])
            return "updated"

        if cover is not None:
            eff_to, current, deleted = cover["eff_to"], cover["is_current"], cover["is_deleted"]
            c.execute("UPDATE %s SET eff_to=?, is_current=0, is_deleted=0 WHERE %s=?" % (t, sk), (eff, cover[sk]))
        else:
            later = [v["eff_from"] for v in versions if v["eff_from"] > eff]
            eff_to, current, deleted = (later[0], 0, 0) if later else (OPEN_END, 1, 0)
        names = f["key"] + cols + ["eff_from", "eff_to", "is_current", "is_deleted", "is_inferred", "row_hash",
                                   "batch"]
        cur = c.execute("INSERT INTO %s(%s) VALUES (%s)" % (t, ",".join(names), ",".join("?" * len(names))),
                        key + vals + [eff, eff_to, current, deleted, 0, digest, self.batch])
        self.repoint(key, cur.lastrowid, eff, eff_to)
        return "inserted" if latest is None else "updated"

    def overwrite(self, sk, cols, vals, digest):
        f = self.feed
        self.con.execute("UPDATE %s SET %s, row_hash=?, is_inferred=0, batch=? WHERE %s=?" % (
            f["target"], ", ".join("%s=?" % c for c in cols), f["sk"]), vals + [digest, self.batch, sk])

    def repoint(self, key, sk, eff_from, eff_to):
        """Ticket lines already loaded in this version's date range take its key, and its price (LR-12)."""
        c = self.con
        if self.name == "vessel":
            c.execute("UPDATE fact_fish_ticket SET vessel_sk=? WHERE vessel_id=? AND business_date>=? AND "
                      "business_date<?", (sk, key[0], eff_from, eff_to))
        elif self.name == "price":
            price = c.execute("SELECT price_per_lb FROM dim_price WHERE price_sk=?", (sk,)).fetchone()[0]
            for r in c.execute("SELECT rowid, weight_lb FROM fact_fish_ticket WHERE plant_code=? AND species_code=?"
                               " AND grade=? AND business_date>=? AND business_date<?",
                               key + [eff_from, eff_to]).fetchall():
                c.execute("UPDATE fact_fish_ticket SET price_sk=?, gross_value=? WHERE rowid=?",
                          (sk, extend(r["weight_lb"], price), r["rowid"]))

    # ---- facts ------------------------------------------------------------
    def as_of(self, table, keys, on):
        """The version in force on a date; intervals are [eff_from, eff_to)."""
        where = " AND ".join("%s=?" % k for k in keys)
        return self.con.execute("SELECT * FROM %s WHERE %s AND eff_from<=? AND ?<eff_to" % (table, where),
                                list(keys.values()) + [on, on]).fetchone()

    def plant_day(self, r, ts):
        """Plant row and business date by the plant's own clock (LR-10)."""
        code = clean(r["plant_code"])
        p = self.con.execute("SELECT * FROM dim_plant WHERE plant_code=? AND is_current=1", (code,)).fetchone()
        if p is None:
            raise RowReject("UNKNOWN_PLANT")
        if code not in self._utc_offset:        # zone lookups are slow, one per plant is plenty
            self._utc_offset[code] = ts.astimezone(ZoneInfo(p["tz_name"])).utcoffset()
        return p, (ts + self._utc_offset[code]).date().isoformat()

    def vessel_key(self, vessel_id, on):
        if vessel_id is None:
            raise RowReject("MISSING_KEY")
        v = self.as_of("dim_vessel", {"vessel_id": vessel_id}, on)
        if v is not None:
            return v["vessel_sk"]
        if self.con.execute("SELECT 1 FROM dim_vessel WHERE vessel_id=?", (vessel_id,)).fetchone():
            return -1
        return self.con.execute(
            "INSERT INTO dim_vessel(vessel_id, vessel_name, eff_from, eff_to, is_current, is_deleted, is_inferred,"
            " batch) VALUES (?,?,?,?,1,0,1,?)",
            (vessel_id, "(not yet received)", INFERRED_FROM, OPEN_END, self.batch)).lastrowid

    def load_fish_ticket(self, r):
        ticket, line = clean(r["ticket_no"]), clean(r["line_no"])
        if ticket is None or line is None:
            raise RowReject("MISSING_KEY")
        delivered, updated = parse_utc(r["delivered_at"]), parse_utc(r["updated_at"])
        sp, grade = clean(r["species_code"]), clean(r["grade"])
        if sp not in self.species:
            raise RowReject("UNKNOWN_SPECIES")
        p, on = self.plant_day(r, delivered)
        lb = pounds(r["weight"], p["weight_uom"])
        pr = self.as_of("dim_price", {"plant_code": p["plant_code"], "species_code": sp, "grade": grade}, on)
        rec = {
            "vessel_id": clean(r["vessel_id"]), "plant_code": p["plant_code"],
            "vessel_sk": self.vessel_key(clean(r["vessel_id"]), on), "plant_sk": p["plant_sk"],
            "price_sk": pr["price_sk"] if pr else -1,
            "delivered_at": raw(delivered), "business_date": on, "species_code": sp, "grade": grade,
            "weight_lb": lb, "gross_value": extend(lb, pr["price_per_lb"] if pr else None),
        }
        old = self.con.execute("SELECT * FROM fact_fish_ticket WHERE ticket_no=? AND line_no=?",
                               (ticket, line)).fetchone()
        if old is None:
            cols = ["ticket_no", "line_no", *rec, "updated_at", "batch"]
            self.con.execute("INSERT INTO fact_fish_ticket(%s) VALUES (%s)" % (
                ",".join(cols), ",".join("?" * len(cols))), [ticket, line, *rec.values(), raw(updated), self.batch])
            return "inserted"
        if raw(updated) < old["updated_at"] or all(old[k] == rec[k] for k in rec):
            return "unchanged"
        self.con.execute("UPDATE fact_fish_ticket SET %s, updated_at=?, batch=? WHERE ticket_no=? AND line_no=?" %
                         ", ".join("%s=?" % k for k in rec),
                         [*rec.values(), raw(updated), self.batch, ticket, line])
        return "updated"

    def load_settlement_adj(self, r):
        posted, updated = parse_date(r["posted_date"]), parse_utc(r["updated_at"])
        try:
            amount = float(Decimal((r["amount"] or "").strip()))
        except InvalidOperation:
            raise RowReject("BAD_AMOUNT")
        vessel = clean(r["vessel_id"])
        self.con.execute(
            "INSERT INTO fact_settlement_adj(vessel_id, vessel_sk, adj_type, amount, memo, posted_date, updated_at,"
            " batch) VALUES (?,?,?,?,?,?,?,?)",
            (vessel, self.vessel_key(vessel, posted), clean(r["adj_type"]), amount, clean(r["memo"]), posted,
             raw(updated), self.batch))
        return "inserted"

    def load_pallet_move(self, r):
        if clean(r["pallet_id"]) is None:
            raise RowReject("MISSING_KEY")
        moved, updated = parse_utc(r["moved_at"]), parse_utc(r["updated_at"])
        p, on = self.plant_day(r, moved)
        self.con.execute(
            "INSERT INTO fact_pallet_move(pallet_id, plant_sk, from_loc, to_loc, weight_lb, moved_at, business_date,"
            " updated_at, batch) VALUES (?,?,?,?,?,?,?,?,?)",
            (clean(r["pallet_id"]), p["plant_sk"], clean(r["from_loc"]), clean(r["to_loc"]),
             pounds(r["weight"], p["weight_uom"]), raw(moved), on, raw(updated), self.batch))
        return "inserted"

    # ---- night, status ----------------------------------------------------
    def night(self, landing, batch):
        worst = 0
        for feed in sorted(self.cfg, key=lambda k: self.cfg[k]["order"]):
            path = os.path.join(landing, "%s_%s.csv" % (feed, batch))
            if not os.path.exists(path):
                print("%-16s %s no file" % (feed, batch))
                continue
            if self.run(feed, path, batch) != "OK":
                worst = 1
        return worst

    def status(self):
        print("schema %d" % self.schema_version())
        for r in self.con.execute("SELECT * FROM ctl_watermark ORDER BY feed"):
            print("%-16s %-20s %s" % (r["feed"], r["watermark"], r["batch"]))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="longline", description="Longline " + VERSION)
    ap.add_argument("--db", required=True)
    ap.add_argument("--config", required=True)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("migrate")
    p = sub.add_parser("run")
    p.add_argument("feed")
    p.add_argument("file")
    p.add_argument("batch")
    p = sub.add_parser("night")
    p.add_argument("landing")
    p.add_argument("batch")
    sub.add_parser("status")
    a = ap.parse_args(argv)
    try:
        ll = Loader(a.db, a.config)
        if a.cmd == "migrate":
            ll.migrate()
        elif a.cmd == "run":
            return 0 if ll.run(a.feed, a.file, a.batch) == "OK" else 1
        elif a.cmd == "night":
            return ll.night(a.landing, a.batch)

… (the rest is in the original file)
```

## prod\_run\_log\_2026-01-05\_to\_2026-03-05.csv

[Open the file](inputs/prod_run_log_2026-01-05_to_2026-03-05.csv) · CSV table, 38 KB

| batch | feed | host | version | attempt | started | finished | rows\_read | inserted | updated | unchanged | rejected | status | operator | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-05 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-05 02:05:06 | 2026-01-05 02:05:11 | 9 | 9 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-05 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-05 02:05:13 | 2026-01-05 02:05:20 | 174 | 174 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-05 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-05 02:05:22 | 2026-01-05 02:05:27 | 38 | 38 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-05 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-05 02:05:29 | 2026-01-05 02:05:34 | 56 | 56 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-05 | settlement\_adj | LL-APP02 | 2.6.4 | 1 | 2026-01-05 02:05:36 | 2026-01-05 02:05:41 | 34 | 34 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-05 | pallet\_move | LL-APP02 | 2.6.4 | 1 | 2026-01-05 02:05:43 | 2026-01-05 02:17:17 | 12412 | 12412 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-06 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-06 02:05:02 | 2026-01-06 02:05:07 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-06 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-06 02:05:09 | 2026-01-06 02:05:16 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-06 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-06 02:05:18 | 2026-01-06 02:05:24 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-06 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-06 02:05:26 | 2026-01-06 02:05:32 | 82 | 81 | 1 | 0 | 0 | OK | scheduler |   |
| 2026-01-06 | settlement\_adj | LL-APP02 | 2.6.4 | 1 | 2026-01-06 02:05:34 | 2026-01-06 02:05:39 | 38 | 38 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-06 | pallet\_move | LL-APP02 | 2.6.4 | 1 | 2026-01-06 02:05:41 | 2026-01-06 02:21:07 | 16768 | 16765 | 0 | 0 | 3 | OK | scheduler |   |
| 2026-01-07 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-07 02:05:07 | 2026-01-07 02:05:11 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-07 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-07 02:05:13 | 2026-01-07 02:05:20 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-07 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-07 02:05:22 | 2026-01-07 02:05:29 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-07 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-07 02:05:31 | 2026-01-07 02:05:39 | 86 | 86 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-07 | settlement\_adj | LL-APP02 | 2.6.4 | 1 | 2026-01-07 02:05:41 | 2026-01-07 02:05:48 | 33 | 33 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-07 | pallet\_move | LL-APP02 | 2.6.4 | 1 | 2026-01-07 02:05:50 | 2026-01-07 02:18:14 | 13511 | 13511 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-08 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-08 02:05:03 | 2026-01-08 02:05:07 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-08 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-08 02:05:09 | 2026-01-08 02:05:18 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-08 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-08 02:05:20 | 2026-01-08 02:05:27 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-08 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-08 02:05:29 | 2026-01-08 02:05:37 | 89 | 86 | 3 | 0 | 0 | OK | scheduler |   |
| 2026-01-08 | settlement\_adj | LL-APP02 | 2.6.4 | 1 | 2026-01-08 02:05:39 | 2026-01-08 02:05:46 | 41 | 41 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-08 | pallet\_move | LL-APP02 | 2.6.4 | 1 | 2026-01-08 02:05:48 | 2026-01-08 02:19:58 | 14966 | 14966 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-09 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-09 02:05:05 | 2026-01-09 02:05:11 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-09 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-09 02:05:13 | 2026-01-09 02:05:21 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-09 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-09 02:05:23 | 2026-01-09 02:05:28 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-09 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-09 02:05:30 | 2026-01-09 02:05:38 | 102 | 98 | 2 | 2 | 0 | OK | scheduler |   |
| 2026-01-09 | settlement\_adj | LL-APP02 | 2.6.4 | 1 | 2026-01-09 02:05:40 | 2026-01-09 02:05:47 | 44 | 44 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-09 | pallet\_move | LL-APP02 | 2.6.4 | 1 | 2026-01-09 02:05:49 | 2026-01-09 02:17:58 | 16419 | 16419 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-10 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-10 02:05:03 | 2026-01-10 02:05:08 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-10 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-10 02:05:10 | 2026-01-10 02:05:18 | 2 | 0 | 2 | 0 | 0 | OK | scheduler |   |
| 2026-01-10 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-10 02:05:20 | 2026-01-10 02:05:27 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-10 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-10 02:05:29 | 2026-01-10 02:05:37 | 83 | 81 | 2 | 0 | 0 | OK | scheduler |   |
| 2026-01-10 | settlement\_adj | LL-APP02 | 2.6.4 | 1 | 2026-01-10 02:05:39 | 2026-01-10 02:05:44 | 28 | 28 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-10 | pallet\_move | LL-APP02 | 2.6.4 | 1 | 2026-01-10 02:05:46 | 2026-01-10 02:15:27 | 12778 | 12778 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-11 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-11 02:05:08 | 2026-01-11 02:05:14 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-11 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-11 02:05:16 | 2026-01-11 02:05:25 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-11 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-11 02:05:27 | 2026-01-11 02:05:34 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-11 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-11 02:05:36 | 2026-01-11 02:05:44 | 103 | 98 | 5 | 0 | 0 | OK | scheduler |   |
| 2026-01-11 | settlement\_adj | LL-APP02 | 2.6.4 | 1 | 2026-01-11 02:05:46 | 2026-01-11 02:05:51 | 27 | 27 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-11 | pallet\_move | LL-APP02 | 2.6.4 | 1 | 2026-01-11 02:05:53 | 2026-01-11 02:16:53 | 14150 | 14147 | 0 | 0 | 3 | OK | scheduler |   |
| 2026-01-12 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-12 02:05:08 | 2026-01-12 02:05:12 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-12 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-12 02:05:14 | 2026-01-12 02:05:21 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-12 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-12 02:05:23 | 2026-01-12 02:05:28 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-12 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-12 02:05:30 | 2026-01-12 02:05:37 | 75 | 71 | 4 | 0 | 0 | OK | scheduler |   |
| 2026-01-12 | settlement\_adj | LL-APP02 | 2.6.4 | 1 | 2026-01-12 02:05:39 | 2026-01-12 02:05:46 | 31 | 31 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-12 | pallet\_move | LL-APP02 | 2.6.4 | 1 | 2026-01-12 02:05:48 | 2026-01-12 02:14:10 | 10844 | 10842 | 0 | 0 | 2 | OK | scheduler |   |
| 2026-01-13 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-13 02:05:08 | 2026-01-13 02:05:12 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-13 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-13 02:05:14 | 2026-01-13 02:05:22 | 1 | 0 | 1 | 0 | 0 | OK | scheduler |   |
| 2026-01-13 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-13 02:05:24 | 2026-01-13 02:05:31 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-13 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-13 02:05:33 | 2026-01-13 02:05:42 | 95 | 89 | 3 | 3 | 0 | OK | scheduler |   |
| 2026-01-13 | settlement\_adj | LL-APP02 | 2.6.4 | 1 | 2026-01-13 02:05:44 | 2026-01-13 02:05:51 | 46 | 46 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-13 | pallet\_move | LL-APP02 | 2.6.4 | 1 | 2026-01-13 02:05:53 | 2026-01-13 02:18:31 | 16629 | 0 | 0 | 0 | 1014 | ABORTED | scheduler | plant\_code blank on Kodiak rows, inventory re-cut the file |
| 2026-01-13 | pallet\_move | LL-APP02 | 2.6.4 | 2 | 2026-01-13 03:37:33 | 2026-01-13 03:53:02 | 16629 | 16629 | 0 | 0 | 0 | OK | p.smith | rerun, corrected file |
| 2026-01-14 | plant | LL-APP02 | 2.6.4 | 1 | 2026-01-14 02:05:03 | 2026-01-14 02:05:07 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-14 | vessel | LL-APP02 | 2.6.4 | 1 | 2026-01-14 02:05:09 | 2026-01-14 02:05:17 | 1 | 0 | 1 | 0 | 0 | OK | scheduler |   |
| 2026-01-14 | price | LL-APP02 | 2.6.4 | 1 | 2026-01-14 02:05:19 | 2026-01-14 02:05:25 | 0 | 0 | 0 | 0 | 0 | OK | scheduler |   |
| 2026-01-14 | fish\_ticket | LL-APP02 | 2.6.4 | 1 | 2026-01-14 02:05:27 | 2026-01-14 02:05:36 | 110 | 104 | 2 | 3 | 1 | OK | scheduler |   |

… (306 more rows in the original file)

## rc2\_unit\_tests.txt

[Open the file](inputs/rc2_unit_tests.txt) · text, 3 KB

```
$ git describe
v3.0.0rc2
$ python -m pytest -v tests/
============================= test session starts ==============================
platform linux -- Python 3.11.9, pytest-8.3.4, pluggy-1.5.0 -- /opt/longline/venv/bin/python
rootdir: /home/dnovak/longline/3.0.0rc2/tests
collecting ... collected 36 items

test_longline.py::TestValues::test_blank_is_null PASSED                  [  2%]
test_longline.py::TestValues::test_pounds_half_up PASSED                 [  5%]
test_longline.py::TestValues::test_pounds_from_kg PASSED                 [  8%]
test_longline.py::TestValues::test_pounds_negative_rejected PASSED       [ 11%]
test_longline.py::TestValues::test_extend_half_up PASSED                 [ 13%]
test_longline.py::TestValues::test_bad_date_rejected PASSED              [ 16%]
test_longline.py::TestHash::test_same_values_same_hash PASSED            [ 19%]
test_longline.py::TestHash::test_changed_value_changes_hash PASSED       [ 22%]
test_longline.py::TestHash::test_null_and_blank_hash_alike PASSED        [ 25%]
test_longline.py::TestHash::test_value_to_null_changes_hash PASSED       [ 27%]
test_longline.py::TestHash::test_delimiter_separates_values PASSED       [ 30%]
test_longline.py::TestDimensions::test_first_version_open_ended PASSED   [ 33%]
test_longline.py::TestDimensions::test_change_closes_and_opens PASSED    [ 36%]
test_longline.py::TestDimensions::test_no_change_no_version PASSED       [ 38%]
test_longline.py::TestDimensions::test_same_day_overwrites PASSED        [ 41%]
test_longline.py::TestDimensions::test_delete_closes_version PASSED      [ 44%]
test_longline.py::TestLateAgreements::test_late_slots_between_versions PASSED [ 47%]
test_longline.py::TestLateAgreements::test_late_before_first_version PASSED [ 50%]
test_longline.py::TestLateAgreements::test_late_leaves_current_flag PASSED [ 52%]
test_longline.py::TestLateAgreements::test_late_reprices_loaded_tickets PASSED [ 55%]
test_longline.py::TestFacts::test_insert_then_amend PASSED               [ 58%]
test_longline.py::TestFacts::test_older_amendment_ignored PASSED         [ 61%]
test_longline.py::TestFacts::test_unknown_vessel_placeholder PASSED      [ 63%]
test_longline.py::TestFacts::test_unknown_species_rejected PASSED        [ 66%]
test_longline.py::TestFacts::test_price_as_of_boundary_day PASSED        [ 69%]
test_longline.py::TestBusinessDate::test_plant_local_standard_time PASSED [ 72%]
test_longline.py::TestBusinessDate::test_plant_local_daylight_time PASSED [ 75%]
test_longline.py::TestBusinessDate::test_adak_zone PASSED                [ 77%]
test_longline.py::TestRestart::test_rerun_same_file_no_duplicates PASSED [ 80%]
test_longline.py::TestRestart::test_abort_then_restart PASSED            [ 83%]
test_longline.py::TestRestart::test_watermark_moves_with_chunk PASSED    [ 86%]
test_longline.py::TestMigrate::test_refuses_second_migrate PASSED        [ 88%]
test_longline.py::TestMigrate::test_run_refused_before_migrate PASSED    [ 91%]
test_longline.py::TestMigrate::test_closed_rows_become_exclusive PASSED  [ 94%]
test_longline.py::TestReport::test_counts_balance PASSED                 [ 97%]
test_longline.py::TestReport::test_rejects_listed PASSED                 [100%]

============================== 36 passed in 2.84s ==============================
```

## warehouse\_uat\_2026-02-22.db

[Open the file](inputs/warehouse_uat_2026-02-22.db) · SQLite database, 1.4 MB

**Table: ctl\_schema** (1 rows)

- version
- 2

**Table: ctl\_watermark** (6 rows)

| feed | watermark | batch |
|---|---|---|
| plant | 2026-01-04 20:15 | 2026-01-05 |
| vessel | 2026-02-21 16:05 | 2026-02-22 |
| price | 2026-02-20 17:43 | 2026-02-21 |
| fish\_ticket | 2026-02-22 10:00 | 2026-02-22 |
| settlement\_adj | 2026-02-22 10:00 | 2026-02-22 |
| pallet\_move | 2026-02-22 10:00 | 2026-02-22 |

**Table: ctl\_run** (0 rows)

| run\_id | feed | batch | file\_name | version | rows\_read | inserted | updated | unchanged | rejected | status | started\_at |
|---|---|---|---|---|---|---|---|---|---|---|---|

**Table: ctl\_reject** (0 rows)

| reject\_id | run\_id | feed | reason | raw\_row |
|---|---|---|---|---|

**Table: ref\_species** (6 rows)

| species\_code | species\_name |
|---|---|
| 110 | Pacific cod |
| 270 | Walleye pollock |
| 931 | Tanner crab, bairdi |
| 932 | Snow crab, opilio |
| 710 | Sablefish |
| 200 | Pacific halibut |

**Table: dim\_plant** (9 rows)

| plant\_sk | plant\_code | plant\_name | region | tz\_name | weight\_uom | eff\_from | eff\_to | is\_current | is\_deleted | batch |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ADK | Adak Sweeper Cove | Aleutians West | America/Adak | KG | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 2 | AKU | Akutan Bay | Aleutians East | America/Anchorage | LB | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 3 | ATK | Atka Nazan Bay | Aleutians West | America/Adak | KG | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 4 | DUT | Dutch Harbor Shoreside | Aleutians East | America/Anchorage | LB | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 5 | KCO | King Cove | Alaska Peninsula | America/Anchorage | LB | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 6 | KOD | Kodiak Marine Way | Gulf | America/Anchorage | LB | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 7 | SDP | Sand Point | Alaska Peninsula | America/Anchorage | LB | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 8 | SEA | Seattle Cold Storage 2 | Puget Sound | America/Los\_Angeles | LB | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 9 | SNP | St. Paul Harbor | Pribilofs | America/Anchorage | LB | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |

**Table: dim\_vessel** (209 rows)

| vessel\_sk | vessel\_id | vessel\_name | owner\_code | payee\_vendor | lien\_vendor | home\_port | loa\_ft | eff\_from | eff\_to | is\_current | is\_deleted | batch |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -1 |   | UNKNOWN |   |   |   |   |   | 1900-01-01 | 9999-12-31 | 0 | 0 |   |
| 1001 | 21004 | Stormy Pride | OW-1648 | AP22517 |   | Sand Point AK | 61 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1002 | 21179 | Golden Queen | OW-1478 | AP29798 | AP29098 | Seattle WA | 158 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1003 | 21282 | Pacific Venture | OW-1458 |   | AP23837 | Newport OR | 101 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1004 | 22626 | Silver Hunter | OW-1707 | AP22638 |   | Bellingham WA | 163 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1005 | 23304 | Bering Explorer | OW-1125 |   |   | King Cove AK | 115 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1006 | 23334 | Kodiak Venture | OW-1137 |   |   | Kodiak AK | 112 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1007 | 23424 | Island Hope | OW-1841 |   | AP25128 | Petersburg AK | 130 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1008 | 23660 | Norse Hope | OW-1886 |   |   | Seattle WA | 64 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1009 | 23672 | Western Explorer | OW-1587 |   |   | Bellingham WA | 183 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1010 | 23807 | Kodiak Trader | OW-1586 |   |   | King Cove AK | 174 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1011 | 24096 | Gulf Challenger | OW-1023 |   |   | Anacortes WA | 92 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1012 | 24272 | Golden Rover | OW-1568 |   | AP23950 | Anacortes WA | 186 | 2025-12-01 | 2026-01-13 | 0 | 0 | 2026-01-05 |
| 1013 | 24834 | Northern Viking | OW-1186 |   |   | Anacortes WA | 147 | 2025-12-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1014 | 25234 | Unimak Fury | OW-1401 |   |   | Petersburg AK | 99 | 2025-12-01 | 2026-02-10 | 0 | 0 | 2026-01-05 |

… (194 more rows in the original file)

**Table: dim\_price** (100 rows)

| price\_sk | plant\_code | species\_code | grade | price\_per\_lb | agreement\_ref | eff\_from | eff\_to | is\_current | is\_deleted | batch |
|---|---|---|---|---|---|---|---|---|---|---|
| -1 |   |   |   |   |   | 1900-01-01 | 9999-12-31 | 0 | 0 |   |
| 1001 | ADK | 110 | 1 | 0.4150 | PA-26-0176 | 2026-01-01 | 2026-01-19 | 0 | 0 | 2026-01-05 |
| 1002 | ADK | 110 | 2 | 0.3702 | PA-26-0179 | 2026-01-01 | 2026-01-19 | 0 | 0 | 2026-01-05 |
| 1003 | AKU | 110 | 1 | 0.4150 | PA-26-0126 | 2026-01-01 | 2026-01-19 | 0 | 0 | 2026-01-05 |
| 1004 | AKU | 110 | 2 | 0.3702 | PA-26-0127 | 2026-01-01 | 9999-12-31 | 1 | 0 | 2026-01-05 |
| 1005 | AKU | 270 | 1 | 0.1700 | PA-26-0121 | 2026-01-01 | 2026-02-15 | 0 | 0 | 2026-01-05 |
| 1006 | AKU | 270 | 2 | 0.1521 | PA-26-0124 | 2026-01-01 | 2026-01-19 | 0 | 0 | 2026-01-05 |
| 1007 | AKU | 932 | 1 | 3.6000 | PA-26-0129 | 2026-01-01 | 2026-01-19 | 0 | 0 | 2026-01-05 |
| 1008 | AKU | 932 | 2 | 3.1180 | PA-26-0130 | 2026-01-01 | 2026-01-19 | 0 | 0 | 2026-01-05 |
| 1009 | ATK | 110 | 1 | 0.4100 | PA-26-0182 | 2026-01-01 | 2026-01-31 | 0 | 0 | 2026-01-05 |
| 1010 | ATK | 110 | 2 | 0.3677 | PA-26-0185 | 2026-01-01 | 2026-01-31 | 0 | 0 | 2026-01-05 |
| 1011 | DUT | 110 | 1 | 0.4200 | PA-26-0108 | 2026-01-01 | 2026-02-15 | 0 | 0 | 2026-01-05 |
| 1012 | DUT | 110 | 2 | 0.3702 | PA-26-0109 | 2026-01-01 | 2026-01-19 | 0 | 0 | 2026-01-05 |
| 1013 | DUT | 270 | 1 | 0.1750 | PA-26-0102 | 2026-01-01 | 2026-01-19 | 0 | 0 | 2026-01-05 |
| 1014 | DUT | 270 | 2 | 0.1496 | PA-26-0105 | 2026-01-01 | 2026-01-31 | 0 | 0 | 2026-01-05 |

… (85 more rows in the original file)

**Table: fact\_fish\_ticket** (6,198 rows)

| ticket\_no | line\_no | vessel\_id | plant\_code | vessel\_sk | plant\_sk | price\_sk | delivered\_at | business\_date | species\_code | grade | weight\_lb | gross\_value | updated\_at | batch |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26010043 | 2 | 62851 | ATK | 1138 | 3 | 1009 | 2026-01-05 01:30 | 2026-01-04 | 110 | 1 | 2250 | 922.5 | 2026-01-05 03:47 | 2026-01-05 |
| E26010046 | 1 | 44075 | KOD | 1081 | 6 | 1027 | 2026-01-04 15:01 | 2026-01-04 | 270 | 1 | 22284 | 3676.86 | 2026-01-05 04:18 | 2026-01-05 |
| E26010046 | 2 | 44075 | KOD | 1081 | 6 | 1027 | 2026-01-04 15:01 | 2026-01-04 | 270 | 1 | 6742 | 1112.43 | 2026-01-05 09:49 | 2026-01-05 |
| E26010046 | 3 | 44075 | KOD | 1081 | 6 | 1025 | 2026-01-04 15:01 | 2026-01-04 | 110 | 1 | 5482 | 2302.44 | 2026-01-05 06:23 | 2026-01-05 |
| E26010050 | 1 | 28833 | KOD | 1021 | 6 | 1027 | 2026-01-04 19:19 | 2026-01-04 | 270 | 1 | 89103 | 14702 | 2026-01-04 20:49 | 2026-01-05 |
| E26010054 | 1 | 69509 | KCO | 1160 | 5 | 1021 | 2026-01-04 11:44 | 2026-01-04 | 270 | 1 | 99986 | 16497.7 | 2026-01-04 20:28 | 2026-01-05 |
| E26010062 | 1 | 27361 | DUT | 1016 | 4 | 1012 | 2026-01-04 19:09 | 2026-01-04 | 110 | 2 | 44576 | 16502 | 2026-01-05 03:02 | 2026-01-05 |
| E26010062 | 2 | 27361 | DUT | 1016 | 4 | 1011 | 2026-01-04 19:09 | 2026-01-04 | 110 | 1 | 8627 | 3623.34 | 2026-01-05 07:06 | 2026-01-05 |
| E26010062 | 3 | 27361 | DUT | 1016 | 4 | 1013 | 2026-01-04 19:09 | 2026-01-04 | 270 | 1 | 24948 | 4365.9 | 2026-01-05 03:38 | 2026-01-05 |
| E26010063 | 1 | 66944 | AKU | 1151 | 2 | 1005 | 2026-01-04 11:03 | 2026-01-04 | 270 | 1 | 34754 | 5908.18 | 2026-01-05 07:00 | 2026-01-05 |
| E26010063 | 2 | 66944 | AKU | 1151 | 2 | 1005 | 2026-01-04 11:03 | 2026-01-04 | 270 | 1 | 9676 | 1644.92 | 2026-01-04 22:47 | 2026-01-05 |
| E26010063 | 3 | 66944 | AKU | 1151 | 2 | 1003 | 2026-01-04 11:03 | 2026-01-04 | 110 | 1 | 1930 | 800.95 | 2026-01-05 05:10 | 2026-01-05 |
| E26010064 | 1 | 24272 | SDP | 1012 | 7 | 1031 | 2026-01-04 20:40 | 2026-01-04 | 110 | 1 | 41866 | 17583.7 | 2026-01-06 09:30 | 2026-01-06 |
| E26010065 | 1 | 56924 | DUT | 1120 | 4 | 1011 | 2026-01-04 18:45 | 2026-01-04 | 110 | 1 | 17752 | 7455.84 | 2026-01-08 15:24 | 2026-01-09 |
| E26010065 | 2 | 56924 | DUT | 1120 | 4 | 1014 | 2026-01-04 18:45 | 2026-01-04 | 270 | 2 | 9202 | 1376.62 | 2026-01-05 09:50 | 2026-01-05 |

… (6,183 more rows in the original file)

**Table: fact\_settlement\_adj** (1,731 rows)

| vessel\_id | vessel\_sk | adj\_type | amount | memo | posted\_date | updated\_at | batch |
|---|---|---|---|---|---|---|---|
| 21004 | 1001 | QUALITY | 689.11 | quality adj 17146 | 2026-01-05 | 2026-01-04 16:53 | 2026-01-05 |
| 21282 | 1003 | ADVANCE | -12498.2 | cash advance 36926 | 2026-01-05 | 2026-01-05 00:38 | 2026-01-05 |
| 23424 | 1007 | FUEL | -15926.5 | fuel dock 92516 | 2026-01-05 | 2026-01-05 01:51 | 2026-01-05 |
| 30353 | 1027 | DOCK | -447.07 | moorage 16885 | 2026-01-05 | 2026-01-04 20:17 | 2026-01-05 |
| 34153 | 1034 | FUEL | -6454.52 | fuel dock 97734 | 2026-01-05 | 2026-01-04 13:27 | 2026-01-05 |
| 35164 | 1039 | FUEL | -4416.01 | fuel dock 72174 | 2026-01-05 | 2026-01-04 12:44 | 2026-01-05 |
| 35164 | 1039 | GEAR | -5815.92 | gear store 94712 | 2026-01-05 | 2026-01-05 08:50 | 2026-01-05 |
| 35210 | 1040 | ADVANCE | -21063.8 | cash advance 60133 | 2026-01-05 | 2026-01-04 23:52 | 2026-01-05 |
| 36338 | 1045 | ADVANCE | -38758.1 | cash advance 50619 | 2026-01-05 | 2026-01-04 21:24 | 2026-01-05 |
| 37817 | 1051 | ADVANCE | -20829 | cash advance 16009 | 2026-01-05 | 2026-01-04 23:20 | 2026-01-05 |
| 38033 | 1053 | ADVANCE | -36446.4 | cash advance 74908 | 2026-01-05 | 2026-01-05 02:13 | 2026-01-05 |
| 41195 | 1065 | DOCK | -215.09 | moorage 92596 | 2026-01-05 | 2026-01-05 09:14 | 2026-01-05 |
| 41195 | 1065 | ICE | -802.86 | ice 66877 | 2026-01-05 | 2026-01-04 23:57 | 2026-01-05 |
| 41332 | 1067 | FUEL | -12280.6 | fuel dock 57174 | 2026-01-05 | 2026-01-05 05:19 | 2026-01-05 |
| 41719 | 1071 | DOCK | -435.49 | moorage 74964 | 2026-01-05 | 2026-01-05 02:42 | 2026-01-05 |

… (1,716 more rows in the original file)

**Table: fact\_pallet\_move** (2,714 rows)

| pallet\_id | plant\_sk | from\_loc | to\_loc | weight\_lb | moved\_at | business\_date | updated\_at | batch |
|---|---|---|---|---|---|---|---|---|
| SP04400262 | 1 | RCV-D36 | STG-E21 | 2205 | 2026-02-20 21:35 | 2026-02-20 | 2026-02-20 22:01 | 2026-02-21 |
| SP04400451 | 1 | BLK-F39 | SHP-E36 | 2016 | 2026-02-20 14:08 | 2026-02-20 | 2026-02-20 14:42 | 2026-02-21 |
| SP04400501 | 1 | RCV-D14 | STG-D25 | 1984 | 2026-02-21 09:18 | 2026-02-21 | 2026-02-21 09:28 | 2026-02-21 |
| SP04400523 | 1 | FRZ-D04 | SHP-F38 | 2016 | 2026-02-20 21:40 | 2026-02-20 | 2026-02-20 22:05 | 2026-02-21 |
| SP04400599 | 1 | RCV-C39 | STG-A08 | 2205 | 2026-02-20 12:00 | 2026-02-20 | 2026-02-20 12:40 | 2026-02-21 |
| SP04400831 | 1 | RCV-B13 | STG-A11 | 1984 | 2026-02-21 03:32 | 2026-02-20 | 2026-02-21 04:14 | 2026-02-21 |
| SP04400942 | 1 | BLK-C17 | SHP-D40 | 1984 | 2026-02-20 17:35 | 2026-02-20 | 2026-02-20 17:58 | 2026-02-21 |
| SP04401152 | 1 | RCV-C24 | BLK-A36 | 2205 | 2026-02-20 12:16 | 2026-02-20 | 2026-02-20 13:00 | 2026-02-21 |
| SP04401616 | 1 | FRZ-A05 | BLK-C09 | 1984 | 2026-02-21 00:52 | 2026-02-20 | 2026-02-21 01:38 | 2026-02-21 |
| SP04401821 | 1 | RCV-C09 | STG-C40 | 1764 | 2026-02-21 03:01 | 2026-02-20 | 2026-02-21 03:22 | 2026-02-21 |
| SP04401883 | 1 | RCV-E29 | BLK-B10 | 2016 | 2026-02-20 15:26 | 2026-02-20 | 2026-02-20 15:40 | 2026-02-21 |
| SP04402071 | 1 | BLK-F03 | SHP-B24 | 2016 | 2026-02-20 19:51 | 2026-02-20 | 2026-02-20 20:01 | 2026-02-21 |
| SP04402102 | 1 | RCV-B21 | BLK-A37 | 2016 | 2026-02-21 05:19 | 2026-02-20 | 2026-02-21 06:01 | 2026-02-21 |
| SP04402131 | 1 | BLK-D30 | SHP-E40 | 1984 | 2026-02-20 12:52 | 2026-02-20 | 2026-02-20 13:26 | 2026-02-21 |
| SP04402304 | 1 | RCV-B34 | SHP-E30 | 1984 | 2026-02-20 11:57 | 2026-02-20 | 2026-02-20 12:35 | 2026-02-21 |

… (2,699 more rows in the original file)
