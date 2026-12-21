# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WDS-07\_published\_sqlite\_files.docx

[Open the file](inputs/WDS-07_published_sqlite_files.docx) · Word document, 37 KB

#### Web Database Standard: Published SQLite Files

*WDS-07, revision 4. Effective 14 September 2026. Owner: Abebe Cunningham, Data Services.*

Applies to any SQLite file that is built from source data and shipped to the public web servers of Tolliver Markets, Inc. (store locator, recall lookup, weekly ad archive).

##### 1. Tables

- Names are lower-case snake_case. Table names are singular.

- Every table is STRICT and has a declared primary key.

- One fact in one place. No repeating columns (mon_open, tue_open) and no lists packed into one column.

- Foreign keys are declared for every relationship, and the build runs with foreign_keys on.

- Columns are NOT NULL unless a missing value means something. If it does, a comment in the DDL says what.

- Rules the data must obey go in the schema as CHECK, UNIQUE and foreign key constraints wherever SQLite can express them, not only in the load script.

- Each table has a one-line comment above it saying what one row is.

##### 2. Dates, times and codes

- Dates are ISO 8601 text. Timestamps are UTC and end in Z.

- Days of the week are 0 to 6 with 0 = Sunday, the same as strftime('%w').

- Recurring hours are stored by day of the week, and dated changes separately. Do not generate a row per calendar day for normal hours.

- ZIP codes, phone numbers and other codes that are not quantities are text. Store numbers are the exception: they are integers.

##### 3. What may be published

- These files sit on public servers. Load only what the query contract needs. Lease, square footage, district, manager extension, internal reason codes, internal site IDs and traffic counts stay out.

##### 4. Build

- The file is built from nothing by one command. Running it again on the same sources gives the same contents, apart from load times.

- Build scripts are Python 3.11 or later, standard library plus openpyxl. DDL lives in schema.sql, not inside the script.

- Source files may arrive with a new date in the name. Match on the fixed part of the name. Sheet and column headings do not change.

- If a value cannot be read, the build stops with a non-zero exit code and a message giving the file, the row and the value. It does not skip the row, and it does not leave a partial file behind.

- Table build_source has one row per file or sheet loaded: file name, sheet name (NULL for CSV), SHA-256 of the file, number of data rows read, and load time.

##### 5. Access

- A query that takes one store, slug or path reaches every large table through a key or an index. Confirm with EXPLAIN QUERY PLAN.

- No index that duplicates a primary key or that no query uses.

- Queries must run on a read-only connection. They may not need extensions or functions registered by the application.

##### 6. The finished file

- PRAGMA user_version holds the schema version, starting at 1.

- foreign_key_check returns nothing and integrity_check returns ok.

- journal_mode is DELETE. ANALYZE, then VACUUM, are the last steps. No -wal or -journal file is shipped.

## holiday\_hours\_2026-27.xlsx

[Open the file](inputs/holiday_hours_2026-27.xlsx) · Excel workbook, 7 KB

**Sheet: Chain Schedule**

| Tolliver Markets - Holiday Hours, Christmas 2026 / New Year 2027 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Store Operations, E. Gibson. Final 12/03/2026. |   |   |   |   |   |   |   |
| Date | Day | Holiday | STORE | DELI | CURB | RX | FUEL |
| 2026-12-24 | Thu | Christmas Eve | Close 6p | Close 5p | Close 4p | Close 4p | Close 8p |
| 2026-12-25 | Fri | Christmas Day | CLOSED | CLOSED | CLOSED | CLOSED | CLOSED |
| 2026-12-31 | Thu | New Year's Eve | Close 9p | Close 7p | Close 6p | Close 6p | Close 11p |
| 2027-01-01 | Fri | New Year's Day | 8a-8p | 9a-6p | 10a-4p | CLOSED | 7a-9p |
| Notes |   |   |   |   |   |   |   |
| 1. "Close 6p" = open at the usual time and close at 6p. A department that already closes earlier than that keeps its usual close. |   |   |   |   |   |   |   |
| 2. Hours such as "8a-8p" replace the usual hours for that day. |   |   |   |   |   |   |   |
| 3. The pharmacy lunch closure still applies on "Close" days. Where pharmacy hours are written out (Store Exceptions), the counter works straight through. |   |   |   |   |   |   |   |
| 4. A line on Store Exceptions replaces the chain line for that store, department and date. Everything else follows this tab. |   |   |   |   |   |   |   |
| 5. Dates not listed are normal hours. |   |   |   |   |   |   |   |

**Sheet: Store Exceptions**

| Date | Str # | Dept | Hours | Holiday | Reason (internal) |
|---|---|---|---|---|---|
| 2026-12-24 | 78 | STORE | Close 4p | Christmas Eve | Early close, mountain roads |
| 2026-12-24 | 78 | DELI | Close 3p | Christmas Eve | Early close, mountain roads |
| 2026-12-24 | 78 | CURB | Close 2p | Christmas Eve | Early close, mountain roads |
| 2026-12-24 | 78 | FUEL | Close 4p | Christmas Eve | Early close, mountain roads |
| 2026-12-24 | 78 | RX | Close 3p | Christmas Eve | Early close, mountain roads |
| 2026-12-24 | 131 | STORE | Close 4p | Christmas Eve | Early close, mountain roads |
| 2026-12-24 | 131 | DELI | Close 3p | Christmas Eve | Early close, mountain roads |
| 2026-12-24 | 131 | FUEL | Close 4p | Christmas Eve | Early close, mountain roads |
| 2026-12-24 | 131 | RX | Close 3p | Christmas Eve | Early close, mountain roads |
| 2026-12-26 | 31 | STORE | 6a-12a | Reopening after Christmas | 24-hr store, reopens 6a |
| 2026-12-26 | 116 | STORE | 6a-12a | Reopening after Christmas | 24-hr store, reopens 6a |
| 2026-12-26 | 134 | STORE | 6a-12a | Reopening after Christmas | 24-hr store, reopens 6a |
| 2027-01-01 | 125 | STORE | CLOSED | New Year's Day | Per district |
| 2027-01-01 | 125 | DELI | CLOSED | New Year's Day | Per district |
| 2027-01-01 | 8 | RX | 10a-4p | New Year's Day | Regional on-call pharmacy |
| 2027-01-01 | 31 | RX | 10a-4p | New Year's Day | Regional on-call pharmacy |
| 2027-01-01 | 55 | RX | 10a-4p | New Year's Day | Regional on-call pharmacy |
| 2027-01-01 | 116 | RX | 10a-4p | New Year's Day | Regional on-call pharmacy |
| 2027-01-01 | 134 | RX | 10a-4p | New Year's Day | Regional on-call pharmacy |
| 2027-01-01 | 170 | RX | 10a-4p | New Year's Day | Regional on-call pharmacy |
| 2027-01-01 | 176 | RX | 10a-4p | New Year's Day | Regional on-call pharmacy |
| 2027-01-02 | 31 | STORE | 6a-12a | Reopening after New Year's | 24-hr store, reopens 6a |
| 2027-01-02 | 116 | STORE | 6a-12a | Reopening after New Year's | 24-hr store, reopens 6a |
| 2027-01-02 | 134 | STORE | 6a-12a | Reopening after New Year's | 24-hr store, reopens 6a |

## legacy\_store\_urls.csv

[Open the file](inputs/legacy_store_urls.csv) · CSV table, 10 KB

| old\_path | store\_no | hits\_90d | last\_hit |
|---|---|---|---|
| /store-details.aspx?id=197 | 197 | 3970 | 2026-12-06 |
| /store-details.aspx?id=16 | 16 | 3955 | 2026-12-06 |
| /store-details.aspx?id=93 | 93 | 3917 | 2026-12-06 |
| /store-details.aspx?id=21 | 21 | 3802 | 2026-12-06 |
| /store-details.aspx?id=140 | 140 | 3797 | 2026-12-06 |
| /store-details.aspx?id=36 | 36 | 3791 | 2026-12-06 |
| /store-details.aspx?id=34 | 34 | 3637 | 2026-12-06 |
| /store-details.aspx?id=161 | 161 | 3632 | 2026-12-06 |
| /store-details.aspx?id=182 | 182 | 3627 | 2026-12-06 |
| /store-details.aspx?id=164 | 164 | 3587 | 2026-12-06 |
| /store-details.aspx?id=96 | 96 | 3512 | 2026-12-06 |
| /store-details.aspx?id=170 | 170 | 3262 | 2026-12-06 |
| /store-details.aspx?id=78 | 78 | 3187 | 2026-12-06 |
| /store-details.aspx?id=155 | 155 | 3142 | 2026-12-06 |
| /store-details.aspx?id=70 | 70 | 3132 | 2026-12-06 |
| /store-details.aspx?id=179 | 179 | 3074 | 2026-12-06 |
| /store-details.aspx?id=5 | 5 | 3042 | 2026-12-06 |
| /store-details.aspx?id=8 | 8 | 3027 | 2026-12-06 |
| /store-details.aspx?id=67 | 67 | 2984 | 2026-12-06 |
| /store-details.aspx?id=26 | 26 | 2896 | 2026-12-06 |
| /store-details.aspx?id=41 | 41 | 2872 | 2026-12-06 |
| /store-details.aspx?id=128 | 128 | 2838 | 2026-12-06 |
| /store-details.aspx?id=134 | 134 | 2786 | 2026-12-06 |
| /store-details.aspx?id=57 | 57 | 2720 | 2026-12-06 |
| /store-details.aspx?id=3 | 3 | 2489 | 2026-12-06 |
| /store-details.aspx?id=194 | 194 | 2452 | 2026-12-06 |
| /store-details.aspx?id=99 | 99 | 2441 | 2026-12-06 |
| /store-details.aspx?id=72 | 72 | 2399 | 2026-12-06 |
| /store-details.aspx?id=91 | 91 | 2390 | 2026-12-06 |
| /store-details.aspx?id=185 | 185 | 2315 | 2026-12-06 |
| /store-details.aspx?id=146 | 146 | 2297 | 2026-12-06 |
| /store-details.aspx?id=38 | 38 | 2242 | 2026-12-06 |
| /store-details.aspx?id=85 | 85 | 2188 | 2026-12-06 |
| /store-details.aspx?id=65 | 65 | 2159 | 2026-12-06 |
| /store-details.aspx?id=143 | 143 | 2028 | 2026-12-06 |
| /store-details.aspx?id=110 | 110 | 1964 | 2026-12-06 |
| /store-details.aspx?id=152 | 152 | 1939 | 2026-12-06 |
| /store-details.aspx?id=116 | 116 | 1936 | 2026-12-06 |
| /store-details.aspx?id=50 | 50 | 1833 | 2026-12-06 |
| /store-details.aspx?id=188 | 188 | 1772 | 2026-12-06 |
| /store-details.aspx?id=137 | 137 | 1769 | 2026-12-06 |
| /store-details.aspx?id=88 | 88 | 1665 | 2026-12-06 |
| /store-details.aspx?id=176 | 176 | 1603 | 2026-12-06 |
| /store-details.aspx?id=47 | 47 | 1545 | 2026-12-06 |
| /store-details.aspx?id=167 | 167 | 1503 | 2026-12-06 |
| /store-details.aspx?id=75 | 75 | 1497 | 2026-12-06 |
| /store-details.aspx?id=42 | 42 | 1387 | 2026-12-06 |
| /Locations/Wytheville.aspx | 197 | 1323 | 2026-12-06 |
| /Locations/Marion-NC.aspx | 16 | 1318 | 2026-12-06 |
| /Locations/Elizabethton.aspx | 93 | 1305 | 2026-12-06 |
| /store-details.aspx?id=29 | 29 | 1292 | 2026-12-06 |
| /store-details.aspx?id=125 | 125 | 1285 | 2026-12-06 |
| /Locations/Spruce-Pine.aspx | 21 | 1267 | 2026-12-06 |
| /Locations/Cornelia.aspx | 140 | 1265 | 2026-12-06 |
| /Locations/Murphy.aspx | 36 | 1263 | 2026-12-06 |
| /Locations/Rutherfordton.aspx | 34 | 1212 | 2026-12-06 |
| /Locations/Rogersville.aspx | 161 | 1210 | 2026-12-06 |
| /Locations/Mars-Hill.aspx | 182 | 1209 | 2026-12-06 |
| /Locations/Simpsonville.aspx | 164 | 1195 | 2026-12-06 |

… (150 more rows in the original file)

## locator\_query\_contract.md

[Open the file](inputs/locator_query_contract.md) · text, 6 KB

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

## pharmacy\_hours\_export.csv

[Open the file](inputs/pharmacy_hours_export.csv) · CSV table, 5 KB

| store\_no | rx\_site | rx\_phone | drive\_thru | hours\_mon\_fri | hours\_sat | hours\_sun | lunch\_closure | lunch\_days |
|---|---|---|---|---|---|---|---|---|
| 0003 | RX-101 | 8285550123 | N | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0005 | RX-104 | 8285550107 | N | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0008 | RX-107 | 8285550191 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0011 | RX-110 | 8285550186 | Y | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0016 | RX-113 | 8285550130 | N | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0026 | RX-116 | 4235550109 | N | 9:00 AM - 6:00 PM | CLOSED | CLOSED | 1:30 PM - 2:00 PM | M-F |
| 0029 | RX-119 | 8285550148 | N | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0031 | RX-122 | 8285550157 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0034 | RX-125 | 8285550199 | Y | 9:00 AM - 6:00 PM | 9:00 AM - 1:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-F |
| 0038 | RX-128 | 4235550161 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0041 | RX-131 | 8645550133 | Y | 9:00 AM - 6:00 PM | 9:00 AM - 1:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-F |
| 0042 | RX-134 | 8285550103 | Y | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0047 | RX-137 | 7065550182 | Y | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0050 | RX-140 | 8285550101 | N | 9:00 AM - 6:00 PM | 9:00 AM - 1:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-F |
| 0055 | RX-143 | 8285550133 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0067 | RX-146 | 8285550163 | N | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0070 | RX-149 | 8645550176 | N | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0072 | RX-152 | 8285550181 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0075 | RX-155 | 4235550168 | N | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0078 | RX-158 | 8285550154 | Y | 9:00 AM - 6:00 PM | 9:00 AM - 1:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-F |
| 0083 | RX-161 | 8285550172 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0085 | RX-164 | 8285550135 | N | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0091 | RX-167 | 8645550168 | N | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0099 | RX-170 | 8645550122 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0104 | RX-173 | 8285550114 | N | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0110 | RX-176 | 8285550190 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0113 | RX-179 | 7065550168 | N | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0116 | RX-182 | 4235550197 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0122 | RX-185 | 8645550170 | Y | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0131 | RX-188 | 8285550117 | Y | 9:00 AM - 6:00 PM | 9:00 AM - 1:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-F |
| 0134 | RX-191 | 8285550128 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0137 | RX-194 | 2765550140 | Y | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0140 | RX-197 | 7065550179 | N | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0143 | RX-200 | 8645550157 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0146 | RX-203 | 7045550145 | N | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0155 | RX-206 | 8285550132 | N | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0158 | RX-209 | 8285550127 | N | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0164 | RX-212 | 8645550169 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0170 | RX-215 | 8285550192 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0173 | RX-218 | 7065550154 | Y | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0176 | RX-221 | 8655550192 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0179 | RX-224 | 2765550131 | N | 9:00 AM - 6:00 PM | CLOSED | CLOSED | 1:30 PM - 2:00 PM | M-F |
| 0182 | RX-227 | 8285550138 | Y | 9:00 AM - 6:00 PM | CLOSED | CLOSED | 1:30 PM - 2:00 PM | M-F |
| 0185 | RX-230 | 8645550166 | Y | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0188 | RX-233 | 8285550102 | Y | 8:00 AM - 9:00 PM | 9:00 AM - 7:00 PM | 10:00 AM - 6:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0191 | RX-236 | 7065550150 | N | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |
| 0194 | RX-239 | 8285550188 | Y | 8:30 AM - 7:00 PM | 9:00 AM - 6:00 PM | CLOSED | 1:30 PM - 2:00 PM | M-Sa |
| 0201 | RX-242 | 8285550143 | Y | 8:00 AM - 8:00 PM | 9:00 AM - 6:00 PM | 11:00 AM - 5:00 PM | 1:30 PM - 2:00 PM | M-Sa |

## store\_master\_2026-12-04.xlsx

[Open the file](inputs/store_master_2026-12-04.xlsx) · Excel workbook, 23 KB

**Sheet: Stores**

| Str # | Site Name | Address | City | ST | ZIP | County | Phone | Lat | Long | Status | Status Note (public) | Repl By | Open Date | Close Date | Sq Ft |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | Merrimon Avenue | 863 Merrimon Ave | Asheville | NC | 28804 | Buncombe | (828) 555-0162 | 35.6262 | -82.5547 | Open |   |   | 1964-05-12 |   | 50200 |
| 5 | Black Mountain | 205 NC Hwy 9 | Black Mountain | NC | 28711 | Buncombe | 828-555-0179 | 35.6119 | -82.3207 | Open |   |   | 1966-09-20 |   | 52400 |
| 8 | Waynesville | 1640 Russ Ave | Waynesville | NC | 28786 | Haywood | 828-555-0145 | 35.5062 | -82.9871 | Open |   |   | 1968-03-05 |   | 68700 |
| 11 | Brevard | 410 Asheville Hwy | Brevard | NC | 28712 | Transylvania | (828) 555-0121 | 35.2461 | -82.7223 | Open |   |   | 1969-10-14 |   | 45300 |
| 12 | Swannanoa | 2291 US Hwy 70 | Swannanoa | NC | 28778 | Buncombe | disc. | 35.599 | -82.4011 | Closed |   | 5 | 1970-06-02 | 2024-09-27 | 23900 |
| 16 | Marion | 1180 Rutherford Rd | Marion | NC | 28752 | McDowell | 828.555.0106 | 35.6689 | -82.0021 | Open |   |   | 1971-04-27 |   | 51200 |
| 17 | Canton | 540 Champion Dr | Canton | NC | 28716 | Haywood | 828.555.0131 | 35.5391 | -82.8391 | Open |   |   | 1972-08-15 |   | 29600 |
| 21 | Spruce Pine | 12910 S 226 Hwy | Spruce Pine | NC | 28777 | Mitchell | 828-555-0197 | 35.9012 | -82.0667 | Open |   |   | 1973-11-06 |   | 28300 |
| 23 | Sylva | 388 E Main St | Sylva | NC | 28779 | Jackson | 828-555-0125 | 35.3771 | -83.2133 | Open |   |   | 1974-05-21 |   | 48500 |
| 26 | Newport | 1035 Cosby Hwy | Newport | TN | 37821 | Cocke | 423-555-0132 | 35.9571 | -83.1932 | Temp Closed | Closed for remodeling. We plan to reopen in February 2027. |   | 1975-09-16 |   | 33000 |
| 29 | Franklin | 220 Holly Springs Plz | Franklin | NC | 28734 | Macon | 828-555-0110 | 35.1851 | -83.3612 | Open |   |   | 1976-07-13 |   | 44700 |
| 31 | Tunnel Road | 244 Tunnel Rd | Asheville | NC | 28805 | Buncombe | 828-555-0134 | 35.5902 | -82.5243 | Open |   |   | 1977-03-22 |   | 73900 |
| 34 | Rutherfordton | 619 S Main St | Rutherfordton | NC | 28139 | Rutherford | 828-555-0116 | 35.3581 | -81.9582 | Open |   |   | 1977-10-18 |   | 30400 |
| 36 | Murphy | 1425 Andrews Rd | Murphy | NC | 28906 | Cherokee | 828.555.0113 | 35.0993 | -84.0201 | Open |   |   | 1978-06-06 |   | 53300 |
| 38 | Greeneville | 2415 E Andrew Johnson Hwy | Greeneville | TN | 37743 | Greene | 423-555-0151 | 36.1752 | -82.7931 | Open |   |   | 1979-04-10 |   | 73200 |
| 41 | Landrum | 1308 E Rutherford St | Landrum | SC | 29356 | Spartanburg | (864) 555-0124 | 35.1762 | -82.1764 | Open |   |   | 1980-02-26 |   | 35700 |
| 42 | Hendersonville South | 1705 Greenville Hwy | Hendersonville | NC | 28792 | Henderson | 828.555.0160 | 35.2967 | -82.4448 | Open |   |   | 1980-09-09 |   | 49000 |
| 45 | Pickens | 527 Ann St | Pickens | SC | 29671 | Pickens | 864-555-0171 | 34.8849 | -82.6986 | Open |   |   | 1981-05-19 |   | 30500 |
| 47 | Clayton | 96 US Hwy 441 S | Clayton | GA | 30525 | Rabun | 706-555-0169 | 34.8712 | -83.4021 | Open |   |   | 1982-03-30 |   | 52400 |
| 50 | Burnsville | 735 W Main St | Burnsville | NC | 28714 | Yancey | 828-555-0193 | 35.9163 | -82.3119 | Open |   |   | 1982-11-09 |   | 32000 |
| 52 | Old Haywood Road | 780 Haywood Rd | Asheville | NC | 28806 | Buncombe | disc. | 35.5782 | -82.5842 | Closed |   | 158 | 1983-06-14 | 2012-05-12 | 29500 |
| 55 | Morganton | 1249 Burkemont Ave | Morganton | NC | 28655 | Burke | (828) 555-0144 | 35.7271 | -81.7003 | Open |   |   | 1984-04-03 |   | 65800 |
| 57 | Erwin | 912 N Main Ave | Erwin | TN | 37650 | Unicoi | 423-555-0116 | 36.1532 | -82.4101 | Open |   |   | 1985-02-19 |   | 35600 |
| 60 | Seneca | 1610 E North First St | Seneca | SC | 29678 | Oconee | 864-555-0185 | 34.6903 | -82.933 | Open |   |   | 1985-10-22 |   | 42300 |
| 62 | Blairsville | 154 Pat Haralson Dr | Blairsville | GA | 30512 | Union | 706-555-0122 | 34.8741 | -83.9639 | Open |   |   | 1986-07-08 |   | 54700 |
| 64 | Andrews | 1120 Main St | Andrews | NC | 28901 | Cherokee | disc. | 35.2011 | -83.8321 | Closed |   |   | 1986-11-18 | 2021-12-31 | 29000 |
| 65 | Bryson City | 345 Slope St | Bryson City | NC | 28713 | Swain | 828-555-0168 | 35.4281 | -83.4431 | Open |   |   | 1987-03-17 |   | 37400 |
| 67 | Forest City | 2280 US Hwy 74A Bus | Forest City | NC | 28043 | Rutherford | 828.555.0182 | 35.3321 | -81.8832 | Open |   |   | 1987-11-03 |   | 49300 |
| 70 | Travelers Rest | 21 Roe Ford Rd | Travelers Rest | SC | 29690 | Greenville | (864) 555-0191 | 34.9581 | -82.441 | Open |   |   | 1988-08-16 |   | 47800 |
| 72 | Weaverville | 168 Weaver Blvd | Weaverville | NC | 28787 | Buncombe | 828-555-0112 | 35.6947 | -82.5712 | Open |   |   | 1989-05-09 |   | 60300 |
| 75 | Jonesborough | 402 W Jackson Blvd | Jonesborough | TN | 37659 | Washington | (423) 555-0177 | 36.2921 | -82.4842 | Open |   |   | 1990-02-13 |   | 47300 |
| 78 | Robbinsville | 189 Rodney Orr Byp | Robbinsville | NC | 28771 | Graham | 828-555-0142 | 35.3244 | -83.804 | Open |   |   | 1990-10-23 |   | 35300 |
| 80 | Walhalla | 505 E Main St | Walhalla | SC | 29691 | Oconee | (864) 555-0199 | 34.7661 | -83.0567 | Open |   |   | 1991-06-25 |   | 35900 |
| 83 | Boone | 1870 Blowing Rock Rd | Boone | NC | 28607 | Watauga | 828-555-0159 | 36.1989 | -81.6561 | Open |   |   | 1992-04-07 |   | 66600 |
| 85 | Candler | 1322 Smokey Park Hwy | Candler | NC | 28715 | Buncombe | 828-555-0173 | 35.5378 | -82.6789 | Open |   |   | 1993-01-26 |   | 49900 |
| 88 | Mills River | 4225 Haywood Rd | Mills River | NC | 28759 | Henderson | 828-555-0187 | 35.3861 | -82.5649 | Open |   |   | 1993-09-14 |   | 48100 |
| 91 | Gaffney | 1524 W Floyd Baker Blvd | Gaffney | SC | 29340 | Cherokee | 864-555-0128 | 35.0821 | -81.6772 | Open |   |   | 1994-05-24 |   | 51100 |
| 93 | Elizabethton | 770 W Elk Ave | Elizabethton | TN | 37643 | Carter | 423-555-0156 | 36.3459 | -82.2335 | Open |   |   | 1995-02-28 |   | 49700 |
| 96 | Hayesville | 63 NC Hwy 69 | Hayesville | NC | 28904 | Clay | 828-555-0194 | 35.0371 | -83.8221 | Open |   |   | 1995-11-14 |   | 27500 |
| 99 | Easley | 5140 Calhoun Memorial Hwy | Easley | SC | 29640 | Pickens | 864-555-0167 | 34.8204 | -82.5751 | Open |   |   | 1996-08-20 |   | 62300 |
| 102 | Marshall | 1385 NC Hwy 213 | Marshall | NC | 28753 | Madison | (828) 555-0119 | 35.8121 | -82.6512 | Open |   |   | 1997-04-15 |   | 28700 |
| 104 | Fletcher | 3475 Hendersonville Rd | Fletcher | NC | 28732 | Henderson | 828-555-0149 | 35.4381 | -82.5062 | Open |   |   | 1998-01-27 |   | 48600 |
| 107 | Hiawassee | 212 N Main St | Hiawassee | GA | 30546 | Towns | (706) 555-0153 | 34.9522 | -83.7541 | Open |   |   | 1998-10-06 |   | 34800 |
| 110 | Smoky Park | 150 Smokey Park Hwy | Asheville | NC | 28806 | Buncombe | 828.555.0111 | 35.5681 | -82.6243 | Open |   |   | 1999-06-15 |   | 59400 |
| 113 | Toccoa | 1095 Big A Rd | Toccoa | GA | 30577 | Stephens | 706.555.0129 | 34.5721 | -83.3079 | Open |   |   | 2000-03-07 |   | 43600 |
| 116 | Johnson City | 2610 N Roan St | Johnson City | TN | 37601 | Washington | 423-555-0127 | 36.3441 | -82.3712 | Open |   |   | 2000-10-24 |   | 62300 |
| 119 | Lenoir | 924 Blowing Rock Blvd | Lenoir | NC | 28645 | Caldwell | (828) 555-0166 | 35.9241 | -81.5291 | Open |   |   | 2001-07-17 |   | 44700 |
| 122 | Boiling Springs | 3990 SC Hwy 9 | Boiling Springs | SC | 29316 | Spartanburg | (864) 555-0181 | 35.0511 | -81.9795 | Open |   |   | 2002-03-26 |   | 43300 |
| 125 | Newland | 345 Linville St | Newland | NC | 28657 | Avery | 828-555-0170 | 36.0881 | -81.9301 | Open |   |   | 2002-11-12 |   | 35200 |
| 128 | Morristown | 2540 W Andrew Johnson Hwy | Morristown | TN | 37814 | Hamblen | 423-555-0106 | 36.2112 | -83.3221 | Open |   |   | 2003-08-05 |   | 50900 |
| 131 | Cashiers | 94 US Hwy 64 E | Cashiers | NC | 28717 | Jackson | 828-555-0198 | 35.1124 | -83.0961 | Open |   |   | 2004-05-18 |   | 32000 |
| 134 | Four Seasons | 1826 Four Seasons Blvd | Hendersonville | NC | 28792 | Henderson | 828-555-0185 | 35.3389 | -82.4352 | Open |   |   | 2005-02-08 |   | 71700 |
| 137 | Abingdon | 438 Cummings St | Abingdon | VA | 24210 | Washington | 276-555-0125 | 36.7041 | -81.9842 | Open |   |   | 2005-10-25 |   | 54200 |
| 140 | Cornelia | 275 Level Grove Rd | Cornelia | GA | 30531 | Habersham | 706-555-0123 | 34.5202 | -83.5351 | Open |   |   | 2006-07-11 |   | 46300 |
| 143 | Greer | 1405 W Poinsett St | Greer | SC | 29650 | Greenville | 864-555-0178 | 34.9402 | -82.2431 | Open |   |   | 2007-04-17 |   | 59300 |
| 146 | Shelby | 1230 E Dixon Blvd | Shelby | NC | 28152 | Cleveland | (704) 555-0114 | 35.2731 | -81.5181 | Open |   |   | 2008-02-05 |   | 42100 |
| 149 | Dandridge | 825 E Hwy 25-70 | Dandridge | TN | 37725 | Jefferson | 865-555-0147 | 36.0192 | -83.4022 | Open |   |   | 2009-09-22 |   | 34700 |
| 152 | Columbus | 155 W Mills St | Columbus | NC | 28722 | Polk | 828-555-0105 | 35.2541 | -82.205 | Open |   |   | 2010-06-08 |   | 37300 |
| 155 | Hickory | 2755 US Hwy 70 SE | Hickory | NC | 28602 | Catawba | 828-555-0139 | 35.7112 | -81.2961 | Open |   |   | 2011-10-18 |   | 50500 |

… (17 more rows and more columns in the original file)

**Sheet: Dept Hours**

| Str # | Dept | Mon-Fri | Sat | Sun |
|---|---|---|---|---|
| 3 | DELI | 7:30a-8p | 7:30a-8p | 8a-7p |
| 3 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 3 | FUEL | 5a-12a | 5a-12a | 6a-11p |
| 5 | DELI | 7a-8p | 7a-8p | 8a-7p |
| 5 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 8 | DELI | 7a-9p | 7a-9p | 8a-8p |
| 8 | CURB | 8a-8p | 8a-8p | 9a-7p |
| 8 | FUEL | 5a-1a | 5a-1a | 5a-12a |
| 11 | DELI | 7a-8p | 7a-8p | 8a-7p |
| 11 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 11 | FUEL | 5a-12a | 5a-12a | 6a-11p |
| 16 | DELI | 7a-8p | 7a-8p | 8a-7p |
| 16 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 17 | DELI | 8a-7p | 8a-7p | 9a-6p |
| 17 | FUEL | 6a-10p | 6a-10p | 7a-9p |
| 21 | DELI | 8a-7p | 8a-7p | 9a-6p |
| 23 | DELI | 7a-8p | 7a-8p | 8a-7p |
| 23 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 26 | DELI | 8a-7p | 8a-7p | 9a-6p |
| 26 | CURB | 9a-5p | 9a-3p | CLOSED |
| 26 | FUEL | 6a-10p | 6a-10p | 7a-9p |
| 29 | DELI | 7:30a-8p | 7:30a-8p | 8a-7p |
| 29 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 31 | DELI | 7a-9p | 7a-9p | 8a-8p |
| 31 | CURB | 8a-8p | 8a-8p | 9a-7p |
| 31 | FUEL | 5a-12a | 5a-12a | 6a-12a |
| 34 | DELI | 8a-7p | 8a-7p | 9a-6p |
| 34 | CURB | 9a-5p | 9a-3p | CLOSED |
| 34 | FUEL | 6a-10p | 6a-10p | 7a-9p |
| 36 | DELI | 7:30a-8p | 7:30a-8p | 8a-7p |
| 36 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 36 | FUEL | 5:30a-11p | 5:30a-11p | 6a-11p |
| 38 | DELI | 7a-9p | 7a-9p | 8a-8p |
| 38 | CURB | 8a-8p | 8a-8p | 9a-7p |
| 41 | DELI | 8a-7p | 8a-7p | 9a-6p |
| 42 | DELI | 7:30a-8p | 7:30a-8p | 8a-7p |
| 42 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 42 | FUEL | 5a-12a | 5a-12a | 6a-11p |
| 45 | DELI | 8a-7p | 8a-7p | 9a-6p |
| 47 | DELI | 7:30a-8p | 7:30a-8p | 8a-7p |
| 47 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 47 | FUEL | 5a-12a | 5a-12a | 6a-11p |
| 50 | DELI | 8a-7p | 8a-7p | 9a-6p |
| 50 | CURB | 9a-5p | 9a-3p | CLOSED |
| 50 | FUEL | 6a-10p | 6a-10p | 7a-9p |
| 55 | DELI | 7a-9p | 7a-9p | 8a-8p |
| 55 | CURB | 8a-8p | 8a-8p | 9a-7p |
| 55 | FUEL | 5a-12a | 5a-12a | 6a-12a |
| 60 | DELI | 7:30a-8p | 7:30a-8p | 8a-7p |
| 60 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 62 | DELI | 7a-8p | 7a-8p | 8a-7p |
| 62 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 62 | FUEL | 5a-12a | 5a-12a | 6a-11p |
| 65 | DELI | 8a-7p | 8a-7p | 9a-6p |
| 65 | CURB | 9a-5p | 9a-3p | CLOSED |
| 67 | DELI | 7a-8p | 7a-8p | 8a-7p |
| 67 | CURB | 8a-7p | 8a-7p | 10a-6p |
| 70 | DELI | 7:30a-8p | 7:30a-8p | 8a-7p |
| 70 | CURB | 8a-7p | 8a-7p | 10a-6p |

… (111 more rows in the original file)

**Sheet: Codes**

| Type | Code | Public name | Note |
|---|---|---|---|
| Dept | STORE | Store | Hours are on the Stores tab |
| Dept | DELI | Deli &amp; Hot Bar |   |
| Dept | CURB | Curbside Pickup | Hours are pickup hours |
| Dept | FUEL | Fuel Center | A close of 1a is 1 AM the next day |
| Dept | RX | Pharmacy | Hours come from Pharmacy, not this workbook |
| Service | PROP | Propane Exchange |   |
| Service | COIN | Coin Counter |   |
| Service | MO | Money Orders |   |
| Service | LOT | Lottery |   |
| Service | FLO | Floral Shop |   |
| Service | SEA | Seafood Counter |   |
| Service | COF | Coffee Bar |   |
| Service | EV | EV Charging |   |
| Status | Open |   | Trading |
| Status | Temp Closed |   | Building shut, coming back. Hours shown are the ones it will reopen with. |
| Status | Coming Soon |   | Not open yet. Hours, phone and services TBD until 30 days before opening. |
| Status | Closed |   | Permanently closed. Repl By = store that took over the trade area, if any. |
| Hours | 6a-12a |   | 12a as a close = midnight at the end of that day |
| Hours | 24 hrs |   | Never closes, except on the holiday schedule |
