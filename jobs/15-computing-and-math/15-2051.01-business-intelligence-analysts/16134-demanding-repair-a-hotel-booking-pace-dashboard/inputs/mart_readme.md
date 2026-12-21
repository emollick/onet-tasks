# Lodging mart: working notes

Rillito Lodging Partners. Kept by Svetlana Wagner. Last edited 2026-05-11.
Jason Carroll built most of this and left in March, so if something looks odd it may just be how he did it.

`lodging_mart.db` is SQLite. One file, all three properties on the pace service. Stays from March 2025 on.
The copy in this folder was taken after the load on Monday 2026-05-11, 00:15. The night audit had already closed Sunday.

| id | code | property | PMS |
|---|---|---|---|
| 1 | OCI | Ocotillo Court Inn, Tucson | Roomlink, then Cimarron from 2025-06-16 |
| 2 | SCL | Sonoita Creek Lodge, Patagonia | Roomlink, then Cimarron from 2026-02-10 |
| 3 | MPI | Mule Pass Inn, Bisbee | Roomlink |

## Tables

**run_control**: the as-of date. The views read it.

**reservations**: one row per reservation per PMS.
- `source_system`: RL is Roomlink, CM is Cimarron
- `conf_no`: confirmation number in that system
- `ext_ref`: the other system's number, if there is one
- `status`: RL uses RES, INH, OUT, CXL, NS. CM uses RESERVED, INHOUSE, DEPARTED, CXL, NS. This is the status at the last load. We overwrite, we don't keep history
- `created_ts`: when the row was made in that PMS. Roomlink sends property local time. Cimarron's API sends UTC
- `orig_booked_on`: booking date carried over from the previous PMS, where supplied
- `cancel_ts`: same clock as created_ts
- `cancel_reason`: GUEST or CONV
- `channel`, `rate_code`, `block_id`

**res_nights**: one row per reservation per night, with the room amount before tax. Whole dollars. Cut back to the final stay if a guest changes dates.

**rate_code_map**: our table. Rate code to segment, by property.

**blocks**, **block_nights**: our tables, typed in from group agreements the properties send. `rooms_contracted` is the size of the block, not what is left of it. People booking into a block show up in reservations with the `block_id`.

**inventory**: rooms in the building and rooms out of order, by night.

## Views

All in `pace_views.sql`. `v_res_clean` feeds everything else.
- `v_pace_export` goes to the Data tab of each pace workbook, Mondays
- `v_monthly_actuals` goes into the month-end report each property gets around the 3rd
- `v_channel_lead` goes into the quarterly channel review

## Changing a view

There is one script and it goes live for every property at the next load. So with any change I need:
1. the whole script, ready to run top to bottom on a copy of the mart, including any rows you add to our tables
2. a change note: what was wrong, what you changed, how you checked it, the before and after by property for each view that moves, and anything already sent out that was wrong

I do the release and I talk to the properties.
