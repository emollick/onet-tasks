# Store locator: query contract

Owner: Thuy Hussain, Web Front End
Version 1.2, 2026-12-07. Agreed with Store Operations (E. Gibson), Pharmacy (N. Coleman) and Real Estate (L. Watson).

The store pages on tollivermarkets.com read from one SQLite file, `locator.db`, opened read-only on each web server. The app loads `queries.sql`, splits it on lines that read `-- name: <query_name>`, and binds named parameters (`:slug`). One SELECT per name. The query names, parameters and column names below are fixed because the page templates already use them. Table design is up to whoever builds the database.

Web servers run SQLite 3.50 with the math functions compiled in.

## Values

| Item | Format |
|---|---|
| Codes | Store master codes in lower case: `store`, `deli`, `curb`, `rx`, `fuel`; `prop`, `coin`, `mo` and so on. Public names are on the Codes tab. |
| `status` | `open`, `temp_closed`, `coming_soon`. Permanently closed stores never appear in results. They exist only so old links can be redirected. |
| `slug` | city, state, store number: lower case, hyphens for spaces. Store 11 is `brevard-nc-11`. |
| Phones | `(828) 555-0100`. NULL if there is none yet. |
| Dates | `YYYY-MM-DD` |
| Times | 24-hour `HH:MM`, local. Every store is on Eastern time. |
| Closing time | Midnight is `24:00`. After midnight is the clock time on the next day, so 1 AM is `01:00`. A 24-hour day is `00:00` to `24:00`. |
| Flags | 1 or 0 |

## Queries

### store_by_slug (:slug)
Head of the store page. One row, or none if the slug is unknown.
`store_number, slug, name, status, status_note, address, city, state, zip, phone, lat, lng, opened_on`
`opened_on` is the planned date for a store that is coming soon.

### store_departments (:store_number)
Departments at the store, in the order store, deli, curb, rx, fuel.
`dept_code, dept_name, phone, drive_thru`
`phone` is the department's own line if it has one, otherwise the store's. `drive_thru` is for the pharmacy and NULL for the rest.

### store_services (:store_number)
`service_code, service_name`, by name.

### week_hours (:store_number, :from_date)
Hours for seven days starting at `:from_date`, holiday schedule applied.
`service_date, dept_code, opens, closes, is_closed, note`
- One row for each open period. A pharmacy that shuts for lunch has two rows that day.
- A department that is shut all day has one row: `is_closed` 1, `opens` and `closes` NULL.
- `note` is the holiday name from the holiday workbook whenever that day is on the schedule for that department, even if the times come out the same as usual. Otherwise NULL.
- A `temp_closed` store returns every department as shut. Keep its real hours in the database, so that reopening it is a status change and nothing more.
- A `coming_soon` store returns no rows.
- Order: date, department order as above, opening time.

### stores_near (:lat, :lng, :miles, :dept, :service)
"Find a store." Open stores within `:miles`, nearest first. `:dept` and `:service` are codes. Either can be NULL, meaning no filter.
`store_number, slug, name, address, city, state, zip, phone, lat, lng, distance_mi`
Great-circle distance, earth radius 3,958.8 miles. Compare the unrounded figure with `:miles`; return it rounded to one decimal.

### open_at (:local_date, :local_time, :dept)
Drives the "Open now" filter. Every open store where the department is open at that minute, holidays and lunch closures included. A department is open from its opening minute up to, not including, its closing minute. At 00:30 a fuel center that runs to 1 AM is still open on the previous day's hours.
`store_number, slug, closes`, by store number.

### store_index ()
The /stores page. All stores except permanently closed ones.
`state, city, store_number, name, slug, status, status_note`, by state, city, store number.

### redirect (:old_path)
Old site address, as requested, to new path. The old site ran on IIS and ignored upper and lower case, so this has to as well. The list has a few paths twice, differing only in case; both lines point to the same store.
`new_path`
- `/stores/<slug>` for the store.
- For a permanently closed store, the page of the store that replaced it, or `/stores` if none did.
- No row if the path is not in the list. The app then returns a 404.

## Sample results

`week_hours`, store 11, `:from_date` 2026-12-23 (Dec 24 and 26 only)

```
service_date | dept_code | opens | closes | is_closed | note
-------------|-----------|-------|--------|-----------|--------------
2026-12-24   | store     | 06:00 | 18:00  | 0         | Christmas Eve
2026-12-24   | deli      | 07:00 | 17:00  | 0         | Christmas Eve
2026-12-24   | curb      | 08:00 | 16:00  | 0         | Christmas Eve
2026-12-24   | rx        | 08:00 | 13:30  | 0         | Christmas Eve
2026-12-24   | rx        | 14:00 | 16:00  | 0         | Christmas Eve
2026-12-24   | fuel      | 05:00 | 20:00  | 0         | Christmas Eve
2026-12-26   | store     | 06:00 | 23:00  | 0         | NULL
2026-12-26   | deli      | 07:00 | 20:00  | 0         | NULL
2026-12-26   | curb      | 08:00 | 19:00  | 0         | NULL
2026-12-26   | rx        | 09:00 | 13:30  | 0         | NULL
2026-12-26   | rx        | 14:00 | 18:00  | 0         | NULL
2026-12-26   | fuel      | 05:00 | 24:00  | 0         | NULL
```

`stores_near`, 36.3134, -82.3535, 15 miles, no filters (three of the columns)

```
store_number | slug                | distance_mi
-------------|---------------------|------------
116          | johnson-city-tn-116 | 2.3
93           | elizabethton-tn-93  | 7.0
75           | jonesborough-tn-75  | 7.4
57           | erwin-tn-57         | 11.5
```

`redirect`, `/store-details.aspx?id=11`

```
new_path
-----------------------
/stores/brevard-nc-11
```
