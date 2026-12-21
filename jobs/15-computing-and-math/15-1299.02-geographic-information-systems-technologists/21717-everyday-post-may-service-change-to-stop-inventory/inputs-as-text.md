# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GIS-STD-07\_StopInventory\_Rev4.pdf

[Open the file](inputs/GIS-STD-07_StopInventory_Rev4.pdf) · PDF, 56 KB

```
--- page 1 of 3 ---
Western Inland Transit District
GIS-STD-07, Rev. 4
Stop Inventory Database: Maintenance Standard
1. Release copies
1.1  The stop inventory is kept in one GeoPackage per sector and service change. The release copy is edited 
so that every record reads as it will stand on the effective date of the service change, including work 
scheduled between now and then.
1.2  Edits are made in place. Table names, field names, field types, layer coordinate system and existing fids 
do not change.
1.3  Records in bus_stop, stop_amenity and route_pattern are never deleted. Rows in pattern_stop may be 
deleted and rewritten.
1.4  Any record touched, including one touched only by a recalculation, gets edit_by (network user name) 
and edit_date (date of the edit). pattern_stop has no edit fields.
Tables
Table
Holds
Key and joins
bus_stop
One point per pole
stop_id
route_pattern
One line per pattern
pattern_id
pattern_stop
Ordered stops on each active 
pattern
pattern_id, seq; stop_id to 
bus_stop
stop_amenity
Tagged assets
asset_tag; stop_id to bus_stop
street_centerline
Reference streets
seg_id
dom_code
Coded values
domain, code
edit_log
Edit history
record_id to the table named
release_info
One row per release
release
2. bus_stop
2.1 Stop IDs.  Four digits, Sector 2 uses 2000 to 2999. A new pole takes the next number above the highest in 
the table, whatever that record's status. When a change list has several, numbers are issued in item order. 
Numbers are never reused.
2.2 Moved poles.  A pole that moves 300 ft or less, measured straight from the old point to the new one, 
keeps its stop ID. Move the point and update position, pad_surface, ada_status and any other field that 
changed. A pole that moves more than 300 ft is a new stop: retire the old record, add a new one, and carry 
the old pole's installed assets and its place in each pattern over to the new ID, with the effective date as the 
assets' placed_date. Put "Replaced by" and the new ID in the old record's remarks.
2.3 Names.  stop_name is on_street @ cross_street, spelled as in street_centerline. A midblock stop uses the 
nearest cross street.
2.4 New stops.  date_in_service is the effective date of the service change. legacy_id stays blank.
Enterprise GIS. Approved L. Fontenot, 9/22/2025. Replaces Rev. 3 (2/2023).

--- page 2 of 3 ---
Western Inland Transit District
GIS-STD-07, Rev. 4
2.5 Retired stops.  status R, date_retired is the effective date, remarks give the service change and item. 
routes is blank, has_shelter and has_bench are N. The point, name and other fields stay as they were.
2.6 Temporary closures.  status T, with the reason and dates in remarks. The stop stays in its patterns and 
keeps its routes value. On reopening, status goes back to A and the closure remark is cleared.
2.7 Location.  Points are stored in NAD83 State Plane California Zone VI, US survey feet (EPSG 2230). lat and 
lon are NAD83 decimal degrees to six places and match the point. District field receivers report NAD83, so no 
datum shift is applied.
2.8 ADA landing.  ada_status is Y when the landing is at least 96 in. perpendicular to the curb and 60 in. 
parallel to it, and slopes no more than 2.1 percent (1:48) perpendicular to the roadway. Otherwise N. U is for 
stops not yet measured.
2.9 Carried fields.  routes lists every route with an active pattern serving the stop, ascending, commas and no 
spaces (10,14). has_shelter and has_bench are Y when stop_amenity shows an installed SHL or BEN at the 
stop. Scheduling reads these fields directly, so recalculate them whenever patterns or assets change.
3. stop_amenity
3.1  Moved asset: change stop_id, placed_date and, if given, condition. Stored asset: status S, stop_id blank, 
placed_date is the date it went to the yard. Disposed asset: status D, stop_id blank, placed_date is the date it 
was removed. Put yard location or reason in remarks.
3.2  A new asset type is added to dom_code before any record uses it.
3.3  No asset stays installed at a retired stop.
4. Patterns
4.1  route_pattern lines follow street_centerline vertex for vertex, in the direction of travel, from terminal 
intersection to terminal intersection. Turnaround loops are not drawn. length_mi is the grid length of the line 
in miles, two decimals.
4.2  pattern_stop.seq runs 1, 2, 3 with no gaps, in order of travel. stop_count equals the number of rows. 
timepoint is 1 or 0.
4.3  eff_date is the effective date of the last change to a pattern's line, stop list or timepoints. A pole that 
moves and keeps its ID is not a change to the stop list.
4.4  Ended pattern: status R, end_date is the effective date, rows come out of pattern_stop, stop_count is 0. 
The line, eff_date and header stay.
5. Street name changes
A renamed street is updated everywhere it appears in street_centerline (street_name, from_street, 
to_street) and in on_street, cross_street and stop_name for active and temporarily closed stops. Retired 
stops keep the name they carried when they were retired.
6. edit_log
One row per stop or asset for each change list item. One row per pattern for each pattern edit. One row for a 
renamed street in street_centerline, plus one for each stop renamed. One row per new code in dom_code. 
Recalculated fields are not logged by themselves. Actions are ADD, MOD and RET. source_ref gives the 
service change and item, as in "SC 26-1 item 4".
Enterprise GIS. Approved L. Fontenot, 9/22/2025. Replaces Rev. 3 (2/2023).

--- page 3 of 3 ---
Western Inland Transit District
GIS-STD-07, Rev. 4
7. Closing a release
When edits are done, fill in the release_info row: counts of bus_stop records with status A, T and R, active 
patterns, and installed assets. Then set status to READY with your user name and the date. Before closing, 
confirm that:

every stop in pattern_stop exists in bus_stop and is A or T;

every A or T stop is on at least one active pattern;

stop points fall on the correct side of the street for their direction and sit in travel order along each 
pattern line;

routes, has_shelter, has_bench, stop_count, length_mi, lat and lon agree with the tables and geometry 
they come from;

every code used is in dom_code.
Enterprise GIS. Approved L. Fontenot, 9/22/2025. Replaces Rev. 3 (2/2023).
```

## SC26-2\_ExhibitA\_Route11.pdf

[Open the file](inputs/SC26-2_ExhibitA_Route11.pdf) · PDF, 32 KB

```
2,000 ft
N
Route 11 now (removed segment)
Route 11 effective 5/10/2026
Stop discontinued
New stop (item no.)
Existing stop on new route
2079
2080
2091
2092
Item 22
Item 23
Item 24
Item 25
University Ave
Iowa Ave
Blaine St
Canyon Crest Dr
Chicago Ave
Watkins Dr
Exhibit A: Route 11 Reroute, University Ave to Blaine St
Service Change 26-2, effective May 10, 2026
Western Inland Transit District, Service Planning. Drawn A. Graham, 3/11/2026. Both directions use the same streets.
Planning exhibit, not for measurement. West end of route (Market St) is off the sheet and does not change.
```

## SC26-2\_FieldShots.csv

[Open the file](inputs/SC26-2_FieldShots.csv) · CSV table, 2 KB

| shot\_no | item | date | time | lat\_nad83 | lon\_nad83 | horiz\_acc\_ft | landing\_perp\_in | landing\_parallel\_in | landing\_slope\_pct | surface | photo | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11 | 2026-03-04 | 08:12 | 33.95604257 | -117.39403050 | 0.21 | 99 | 62 | 1.4 | concrete | IMG\_4411.jpg |   |
| 2 | 12 | 2026-03-04 | 08:46 | 33.96102470 | -117.39068503 | 0.21 | 100 | 66 | 1.1 | concrete | IMG\_4412.jpg |   |
| 3 | 13 | 2026-03-04 | 09:04 | 33.92302276 | -117.43157370 | 0.09 | 98 | 61 | 1.6 | concrete | IMG\_4413.jpg |   |
| 4 | 14 | 2026-03-04 | 09:25 | 33.92130114 | -117.43383885 | 4.57 | 72 | 60 | 1.8 | asphalt | IMG\_4414.jpg | Float, poor sky. Re-shot below. |
| 5 | 14 | 2026-03-04 | 09:31 | 33.92128204 | -117.43381615 | 0.24 | 72 | 60 | 1.8 | asphalt | IMG\_4415.jpg | Re-shot, fixed. Use this one. |
| 6 | 15 | 2026-03-04 | 10:04 | 33.92855479 | -117.42418114 | 0.25 | 102 | 64 | 0.9 | concrete | IMG\_4416.jpg |   |
| 7 | 16 | 2026-03-04 | 10:41 | 33.91326021 | -117.44543950 | 0.07 | 97 | 61 | 1.5 | concrete | IMG\_4417.jpg |   |
| 8 | 17 | 2026-03-04 | 11:07 | 33.91286057 | -117.44574392 | 0.27 | 98 | 63 | 1.2 | concrete | IMG\_4418.jpg |   |
| 9 | 22 | 2026-03-04 | 11:43 | 33.98340352 | -117.33961259 | 0.17 | 101 | 60 | 1.7 | concrete | IMG\_4419.jpg |   |
| 10 | 23 | 2026-03-05 | 07:55 | 33.98337110 | -117.33655363 | 0.10 | 96 | 66 | 3.4 | concrete | IMG\_4420.jpg |   |
| 11 | 24 | 2026-03-05 | 08:09 | 33.98356024 | -117.33661184 | 0.09 | 100 | 62 | 1.3 | concrete | IMG\_4421.jpg |   |
| 12 | 25 | 2026-03-05 | 08:33 | 33.98361456 | -117.33966456 | 4.65 | 98 | 64 | 1.0 | concrete | IMG\_4422.jpg | Float, poor sky. Re-shot below. |
| 13 | 25 | 2026-03-05 | 08:39 | 33.98359546 | -117.33964186 | 0.24 | 98 | 64 | 1.0 | concrete | IMG\_4423.jpg | Re-shot, fixed. Use this one. |
| 14 | 26 | 2026-03-05 | 08:57 | 33.97560211 | -117.35568696 | 0.08 | 99 | 61 | 1.6 | concrete | IMG\_4424.jpg |   |
| 15 | 31 | 2026-03-05 | 09:25 | 33.93540953 | -117.44412093 | 0.25 | 98 | 62 | 1.2 | concrete | IMG\_4425.jpg |   |

## SC26-2\_StopChanges\_S2.xlsx

[Open the file](inputs/SC26-2_StopChanges_S2.xlsx) · Excel workbook, 15 KB

**Sheet: Stop Changes**

| Stop Changes, Sector 2 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Service Change 26-2, effective Sunday, May 10, 2026. Prepared by A. Graham, Service Planning, 3/13/2026. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Type | Stop ID | On street / cross street | Dir | Position now | Position new | Routes now (NEW: routes to serve) | Detail | GIS Stop ID | GIS Posted | GIS Note |
| 1 | DISC | 2008 | Magnolia Ave / Prospect Ave | SB | NS |   | 10 | Stop balancing. |   |   |   |
| 2 | DISC | 2064 | Magnolia Ave / Prospect Ave | NB | NS |   | 10 | Stop balancing. |   |   |   |
| 3 | DISC | 2059 | Magnolia Ave / Larchwood Pl | NB | NS |   | 10 | Stop balancing. |   |   |   |
| 4 | DISC | 2013 | Magnolia Ave / Palm Ave | SB | NS |   | 10, 116 | Stop balancing. |   |   |   |
| 5 | DISC | 2016 | Magnolia Ave / Beatty Dr | SB | NS |   | 10, 116 | Stop balancing. |   |   |   |
| 6 | DISC | 2055 | Magnolia Ave / Beatty Dr | NB | NS |   | 10, 116 | Stop balancing. |   |   |   |
| 7 | DISC | 2019 | Magnolia Ave / Elizabeth St | SB | FS |   | 10 | Stop balancing. |   |   |   |
| 8 | DISC | 2052 | Magnolia Ave / Elizabeth St | NB | NS |   | 10 | Stop balancing. |   |   |   |
| 9 | DISC | 2029 | Magnolia Ave / Everest Ave | SB | FS |   | 10, 14 | Stop balancing. |   |   |   |
| 10 | DISC | 2043 | Magnolia Ave / Everest Ave | NB | NS |   | 10, 14 | Stop balancing. |   |   |   |
| 11 | RELO | 2057 | Magnolia Ave / Merrill Ave | NB | NS | NS | 10, 116 | Move pole about 70 ft south, same corner, to clear new driveway. |   |   |   |
| 12 | RELO | 2012 | Magnolia Ave / Jurupa Ave | SB | NS | FS | 10 | Nearside to farside for signal priority. |   |   |   |
| 13 | RELO | 2024 | Magnolia Ave / Monroe St | SB | NS | MB | 10 | Move south to midblock at medical office frontage. Property owner agreement signed 2/24. Shelter, bench and can move with the pole. |   |   |   |
| 14 | RELO | 2025 | Magnolia Ave / Jackson St | SB | NS | FS | 10 | Nearside to farside for signal priority. |   |   |   |
| 15 | RELO | 2047 | Magnolia Ave / Adams St | NB | NS | FS | 10 | Nearside to farside for signal priority. |   |   |   |
| 16 | NEW | new | Magnolia Ave / Gibson St | SB |   | NS | 10, 14 | New stop, replaces Everest Ave pair. Sits between Van Buren Blvd and Castleman St on both routes. |   |   |   |
| 17 | NEW | new | Magnolia Ave / Gibson St | NB |   | NS | 10, 14 | New stop, replaces Everest Ave pair. Sits between Van Buren Blvd and Castleman St on both routes. |   |   |   |
| 18 | DISC | 2079 | University Ave / Iowa Ave | EB | FS |   | 11 | Off route with Route 11 reroute. |   |   |   |
| 19 | DISC | 2080 | University Ave / Canyon Crest Dr | EB | NS |   | 11 | Off route with Route 11 reroute. |   |   |   |
| 20 | DISC | 2091 | University Ave / Canyon Crest Dr | WB | FS |   | 11 | Off route with Route 11 reroute. |   |   |   |
| 21 | DISC | 2092 | University Ave / Iowa Ave | WB | NS |   | 11 | Off route with Route 11 reroute. |   |   |   |
| 22 | NEW | new | Blaine St / Iowa Ave | EB |   | FS | 11 | New stop for Route 11 reroute. See R11 Sequence tab. |   |   |   |
| 23 | NEW | new | Blaine St / Rustin Ave | EB |   | NS | 11 | New stop for Route 11 reroute. See R11 Sequence tab. |   |   |   |
| 24 | NEW | new | Blaine St / Rustin Ave | WB |   | FS | 11 | New stop for Route 11 reroute. See R11 Sequence tab. |   |   |   |
| 25 | NEW | new | Blaine St / Iowa Ave | WB |   | NS | 11 | New stop for Route 11 reroute. See R11 Sequence tab. |   |   |   |
| 26 | RELO | 2074 | University Ave / Kansas Ave | EB | NS | FS | 11 | Nearside to farside. City bike lane project. |   |   |   |
| 27 | DISC | 2195 | Arlington Ave / Victoria Ave | WB | FS |   | 116 | Route 116 ends. No other service. |   |   |   |
| 28 | DISC | 2196 | Arlington Ave / Indiana Ave | WB | NS |   | 116 | Route 116 ends. No other service. |   |   |   |
| 29 | DISC | 2197 | Arlington Ave / Indiana Ave | EB | NS |   | 116 | Route 116 ends. No other service. |   |   |   |
| 30 | DISC | 2199 | Arlington Ave / Victoria Ave | EB | NS |   | 116 | Route 116 ends. No other service. |   |   |   |
| 31 | RELO | 2149 | Van Buren Blvd / Cypress Ave | NB | NS | NS | 14 | Pull pole forward about 45 ft, same corner. Sight distance. |   |   |   |
| 32 | PAD | 2037 | Tyler St / Mall Loop Dr | NB | FS |   | 10 | New 5 x 8 ft concrete pad accepted 2/9, meets ADA. |   |   |   |
| 33 | PAD | 2171 | Central Ave / Victoria Ave | EB | NS |   | 16 | New 5 x 8 ft concrete pad accepted 2/10, meets ADA. |   |   |   |
| 34 | PAD | 2180 | Central Ave / Glenhaven Ave | WB | NS |   | 16 | New 5 x 8 ft concrete pad accepted 2/10, meets ADA. |   |   |   |
| 35 | PAD | 2155 | Arlington Ave / Phoenix Ave | EB | NS |   | 14 | New 5 x 8 ft concrete pad accepted 2/12, meets ADA. |   |   |   |
| 36 | PAD | 2162 | Brockton Ave / Jurupa Ave | SB | NS |   | 16 | New 5 x 8 ft concrete pad accepted 2/17, meets ADA. |   |   |   |
| 37 | PAD | 2130 | Canyon Crest Dr / Country Club Dr | NB | NS |   | 13 | New 5 x 8 ft concrete pad accepted 2/18, meets ADA. |   |   |   |
| 38 | REOPEN | 2108 | Chicago Ave / Le Conte Dr | SB | NS |   | 12 | Gas main work complete. Stop back in service 3/2. |   |   |   |
| 39 | TEMP | 2192 | Brockton Ave / Tequesquite Ave | NB | NS |   | 16 | Closed 4/27 to 8/14/2026 for storm drain work. Nearest open stop is Fourteenth St. |   |   |   |
| 40 | STREET |   | Mall Loop Dr |   |   |   | 10, 14 | Mall Loop Dr is now Heritage Grove Way, both segments, Tyler St to Magnolia Ave. City street name change notice SN-26-04, effective 2/2/2026. City signs are up. |   |   |   |
| DISC = discontinue.  RELO = relocate pole.  NEW = new pole.  PAD = landing pad work.  TEMP = temporary closure.  STREET = street renamed. |   |   |   |   |   |   |   |   |   |   |   |
| Coordinates and landing measurements for all NEW and RELO poles are in the field shots file (M. Flores, 3/4 and 3/5). |   |   |   |   |   |   |   |   |   |   |   |
| Yellow columns are for GIS. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pattern Changes**

| Pattern Changes, Sector 2 |   |   |   |   |
|---|---|---|---|---|
| Service Change 26-2, effective Sunday, May 10, 2026. Prepared by A. Graham, Service Planning, 3/13/2026. |   |   |   |   |
| Item | Pattern | Change | Detail | New description |
| P1 | 11-E | Reroute | From University Ave, left on Iowa Ave, right on Blaine St to Watkins Dr. No longer uses University Ave east of Iowa Ave or Canyon Crest Dr. Terminals unchanged. New stop list on R11 Sequence tab. See Exhibit A. | Downtown to Blaine/Watkins via University Ave, Iowa Ave |
| P2 | 11-W | Reroute | From Blaine/Watkins, west on Blaine St, left on Iowa Ave, right on University Ave. Terminals unchanged. New stop list on R11 Sequence tab. See Exhibit A. | Blaine/Watkins to Downtown via Iowa Ave, University Ave |
| P3 | 116-N | End | School tripper ends. Last trip Friday 5/8. |   |
| P4 | 116-S | End | School tripper ends. Last trip Friday 5/8. |   |
| P5 | 10-S | Timepoint | Timepoint moves from Magnolia / Jurupa (2012) to Magnolia / Central (2015). |   |
| P6 | 10-N | Timepoint | Timepoint moves from Magnolia / Jurupa (2058) to Magnolia / Central (2056). |   |
| P7 | 10-S, 10-N, 14-S, 14-N | Stop list | Stops in and out per Stop Changes tab. No change to the line of travel. No other timepoint changes. |   |
| Routes 12, 13 and 16: no pattern changes this round. |   |   |   |   |

**Sheet: R11 Sequence**

| Route 11 Stop Sequence, Effective 5/10/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Service Change 26-2, effective Sunday, May 10, 2026. Prepared by A. Graham, Service Planning, 3/13/2026. |   |   |   |   |   |
| Pattern | Seq | Stop ID or item | Location | Dir | Timepoint |
| 11-E | 1 | 2069 | University Ave / Market St | EB | TP |
| 11-E | 2 | 2070 | University Ave / Lime St | EB |   |
| 11-E | 3 | 2071 | University Ave / Vine St | EB |   |
| 11-E | 4 | 2072 | University Ave / Park Ave | EB |   |
| 11-E | 5 | 2074 | University Ave / Kansas Ave | EB |   |
| 11-E | 6 | 2077 | University Ave / Chicago Ave | EB | TP |
| 11-E | 7 | 2078 | University Ave / Cranford Ave | EB |   |
| 11-E | 8 | 2115 | Iowa Ave / University Ave | NB |   |
| 11-E | 9 | 2117 | Iowa Ave / Linden St | NB |   |
| 11-E | 10 | 2118 | Iowa Ave / Blaine St | NB | TP |
| 11-E | 11 | Item 22 | Blaine St / Iowa Ave | EB |   |
| 11-E | 12 | Item 23 | Blaine St / Rustin Ave | EB |   |
| 11-E | 13 | 2085 | Blaine St / Canyon Crest Dr | EB |   |
| 11-E | 14 | 2086 | Blaine St / Watkins Dr | EB | TP |
| 11-W | 1 | 2087 | Blaine St / Watkins Dr | WB | TP |
| 11-W | 2 | 2088 | Blaine St / Canyon Crest Dr | WB |   |
| 11-W | 3 | Item 24 | Blaine St / Rustin Ave | WB |   |
| 11-W | 4 | Item 25 | Blaine St / Iowa Ave | WB | TP |
| 11-W | 5 | 2103 | Iowa Ave / Linden St | SB |   |
| 11-W | 6 | 2104 | Iowa Ave / University Ave | SB |   |
| 11-W | 7 | 2094 | University Ave / Cranford Ave | WB |   |
| 11-W | 8 | 2095 | University Ave / Chicago Ave | WB | TP |
| 11-W | 9 | 2096 | University Ave / Kansas Ave | WB |   |
| 11-W | 10 | 2097 | University Ave / Park Ave | WB |   |
| 11-W | 11 | 2001 | University Ave / Vine St | WB |   |
| 11-W | 12 | 2002 | University Ave / Lime St | WB |   |
| 11-W | 13 | 2003 | University Ave / Market St | WB | TP |

**Sheet: Amenities**

| Amenity Moves and Installs, Sector 2 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Service Change 26-2, effective Sunday, May 10, 2026. Prepared by D. Riley, Facilities, 3/12/2026. |   |   |   |   |   |   |   |   |
| Item | Asset tag | Type | From stop | Action | To stop | Date | Condition | Note |
| A1 | BEN-0344 | Bench | 2008 | MOVE | 2009 | 2026-05-07 | Good |   |
| A2 | SHL-0141 | Shelter | 2064 | MOVE | Item 17 | 2026-05-06 | Good |   |
| A3 | BEN-0391 | Bench | 2064 | MOVE | Item 17 | 2026-05-06 | Fair |   |
| A4 | BEN-0385 | Bench | 2059 | YARD |   | 2026-05-07 | Fair | Bay 1 |
| A5 | TRC-0233 | Trash can | 2059 | YARD |   | 2026-05-07 | Good |   |
| A6 | BEN-0350 | Bench | 2016 | MOVE | Item 16 | 2026-05-06 | Good |   |
| A7 | SHL-0134 | Shelter | 2055 | MOVE | 2051 | 2026-05-06 | Good |   |
| A8 | BEN-0380 | Bench | 2055 | MOVE | 2054 | 2026-05-06 | Good |   |
| A9 | TRC-0230 | Trash can | 2055 | YARD |   | 2026-05-07 | Poor |   |
| A10 | BEN-0376 | Bench | 2052 | SCRAP |   | 2026-05-07 | Poor | Frame cracked |
| A11 | BEN-0359 | Bench | 2029 | YARD |   | 2026-05-07 | Good | Bay 1 |
| A12 | INF-0052 | Info case | 2043 | YARD |   | 2026-05-07 | Good |   |
| A13 | SHL-0148 | Shelter | 2079 | MOVE | Item 22 | 2026-05-08 | Poor |   |
| A14 | BEN-0400 | Bench | 2079 | MOVE | Item 22 | 2026-05-08 | Poor |   |
| A15 | TRC-0250 | Trash can | 2079 | MOVE | Item 22 | 2026-05-08 | Fair |   |
| A16 | SHL-0149 | Shelter | 2080 | MOVE | 2184 | 2026-05-08 | Fair |   |
| A17 | BEN-0401 | Bench | 2080 | MOVE | Item 23 | 2026-05-08 | Good |   |
| A18 | INF-0059 | Info case | 2080 | MOVE | 2118 | 2026-05-08 | Fair |   |
| A19 | BEN-0416 | Bench | 2091 | MOVE | Item 24 | 2026-05-08 | Good |   |
| A20 | TRC-0252 | Trash can | 2092 | MOVE | 2110 | 2026-05-08 | Poor |   |
| A21 | BEN-0492 | Bench | 2196 | MOVE | 2137 | 2026-05-07 | Good |   |
| A22 | BEN-0493 | Bench | 2199 | YARD |   | 2026-05-07 | Good | Bay 2 |
| A23 | SHL-0124 | Shelter | 2044 | SCRAP |   | 2026-02-20 | Poor | Vehicle strike 2/20 |
| A24 | SHL-0214 | Shelter |   | INSTALL | 2044 | 2026-03-11 | Good | Replaces SHL-0124 |
| A25 | SHL-0215 | Shelter |   | INSTALL | Item 25 | 2026-05-08 | Good |   |
| A26 | BEN-0507 | Bench |   | INSTALL | Item 25 | 2026-05-08 | Good |   |
| A27 | EPD-0001 | E-paper display |   | INSTALL | 2069 | 2026-04-14 | Good |   |
| A28 | EPD-0002 | E-paper display |   | INSTALL | 2004 | 2026-04-14 | Good |   |
| A29 | EPD-0003 | E-paper display |   | INSTALL | 2001 | 2026-04-15 | Good |   |
| A30 | EPD-0004 | E-paper display |   | INSTALL | 2035 | 2026-04-15 | Good |   |
| A31 | EPD-0005 | E-paper display |   | INSTALL | 2036 | 2026-04-16 | Good |   |
| A32 | EPD-0006 | E-paper display |   | INSTALL | 2077 | 2026-04-16 | Good |   |
| YARD = to storage.  SCRAP = disposed.  INSTALL = new asset. |   |   |   |   |   |   |   |   |
| E-paper arrival displays are a new asset type for us. Tag prefix and type code EPD. All six go on existing poles. |   |   |   |   |   |   |   |   |
| Assets on relocated poles (RELO items) go with the pole and are not listed here. |   |   |   |   |   |   |   |   |

## WITD\_StopInventory\_S2\_2026-05.gpkg

[Open the file](inputs/WITD_StopInventory_S2_2026-05.gpkg) · map data, 184 KB

**Table: bus\_stop** (203 rows)

| fid | geom | stop\_id | legacy\_id | stop\_name | on\_street | cross\_street | direction | position | status | lat | lon | ada\_status | pad\_surface | has\_shelter | has\_bench |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 2001 |   | University Ave @ Vine St | University Ave | Vine St | WB | FS | A | 33.9786 | -117.369 | Y | CON | Y | Y |
| 2 | (binary) | 2002 | RV0650 | University Ave @ Lime St | University Ave | Lime St | WB | FS | A | 33.9799 | -117.372 | N | CON | N | N |
| 3 | (binary) | 2003 | RV0152 | University Ave @ Market St | University Ave | Market St | WB | NS | A | 33.9819 | -117.376 | Y | CON | N | N |
| 4 | (binary) | 2004 | RV0161 | Market St @ University Ave | Market St | University Ave | SB | FS | A | 33.9818 | -117.376 | N | CON | N | N |
| 5 | (binary) | 2005 | RV0428 | Market St @ Tenth St | Market St | Tenth St | SB | NS | A | 33.9803 | -117.377 | Y | CON | N | N |
| 6 | (binary) | 2006 | RV0114 | Market St @ Twelfth St | Market St | Twelfth St | SB | NS | A | 33.9778 | -117.379 | Y | CON | Y | Y |
| 7 | (binary) | 2007 | RV0244 | Market St @ Fourteenth St | Market St | Fourteenth St | SB | NS | A | 33.976 | -117.38 | Y | CON | N | N |
| 8 | (binary) | 2008 |   | Magnolia Ave @ Prospect Ave | Magnolia Ave | Prospect Ave | SB | NS | A | 33.9733 | -117.382 | N | CON | N | Y |
| 9 | (binary) | 2009 |   | Magnolia Ave @ Ramona Dr | Magnolia Ave | Ramona Dr | SB | FS | A | 33.9705 | -117.384 | Y | CON | N | N |
| 10 | (binary) | 2010 | RV0400 | Magnolia Ave @ Terracina Dr | Magnolia Ave | Terracina Dr | SB | NS | A | 33.9689 | -117.385 | N | CON | N | N |
| 11 | (binary) | 2011 |   | Magnolia Ave @ Bandini Ave | Magnolia Ave | Bandini Ave | SB | FS | A | 33.9661 | -117.387 | N | ASP | N | Y |
| 12 | (binary) | 2012 | RV0146 | Magnolia Ave @ Jurupa Ave | Magnolia Ave | Jurupa Ave | SB | NS | A | 33.9615 | -117.39 | N | ASP | N | Y |
| 13 | (binary) | 2013 |   | Magnolia Ave @ Palm Ave | Magnolia Ave | Palm Ave | SB | NS | A | 33.9589 | -117.392 | Y | CON | N | N |
| 14 | (binary) | 2014 |   | Magnolia Ave @ Merrill Ave | Magnolia Ave | Merrill Ave | SB | NS | A | 33.9567 | -117.394 | Y | CON | Y | Y |
| 15 | (binary) | 2015 | RV0135 | Magnolia Ave @ Central Ave | Magnolia Ave | Central Ave | SB | NS | A | 33.9545 | -117.395 | Y | CON | N | N |

… (188 more rows and more columns in the original file)

**Table: route\_pattern** (16 rows)

| fid | geom | pattern\_id | route | direction | description | status | eff\_date | end\_date | stop\_count | length\_mi | edit\_by | edit\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 10-S | 10 | SB | Vine St to Tyler Mall via Magnolia Ave | A | 2025-08-24 |   | 31 | 7.79 | tbanks | 2025-07-16 |
| 2 | (binary) | 10-N | 10 | NB | Tyler Mall to Vine St via Magnolia Ave | A | 2025-08-24 |   | 32 | 7.79 | tbanks | 2025-07-16 |
| 3 | (binary) | 11-E | 11 | EB | Downtown to Blaine/Watkins via University Ave, Canyon Crest Dr | A | 2024-09-08 |   | 14 | 3.64 | tbanks | 2024-08-14 |
| 4 | (binary) | 11-W | 11 | WB | Blaine/Watkins to Downtown via Canyon Crest Dr, University Ave | A | 2024-09-08 |   | 13 | 3.64 | tbanks | 2024-08-14 |
| 5 | (binary) | 12-S | 12 | SB | Iowa/Columbia to Chicago/Central via University Ave | A | 2026-01-11 |   | 15 | 3.59 | tbanks | 2025-12-03 |
| 6 | (binary) | 12-N | 12 | NB | Chicago/Central to Iowa/Columbia via University Ave | A | 2026-01-11 |   | 15 | 3.59 | tbanks | 2025-12-03 |
| 7 | (binary) | 13-S | 13 | SB | Blaine/Watkins to Canyon Crest/Central via Campus | A | 2025-08-24 |   | 9 | 2.32 | tbanks | 2025-07-16 |
| 8 | (binary) | 13-N | 13 | NB | Canyon Crest/Central to Blaine/Watkins via Campus | A | 2025-08-24 |   | 10 | 2.32 | tbanks | 2025-07-16 |
| 9 | (binary) | 14-S | 14 | SB | Arlington/Magnolia to Tyler Mall via Van Buren Blvd | A | 2026-01-11 |   | 17 | 6.38 | tbanks | 2025-12-03 |
| 10 | (binary) | 14-N | 14 | NB | Tyler Mall to Arlington/Magnolia via Van Buren Blvd | A | 2026-01-11 |   | 18 | 6.38 | tbanks | 2025-12-03 |
| 11 | (binary) | 16-S | 16 | SB | Downtown to Canyon Crest/Central via Brockton Ave | A | 2024-01-14 |   | 21 | 6.56 | tbanks | 2023-11-29 |
| 12 | (binary) | 16-N | 16 | NB | Canyon Crest/Central to Downtown via Brockton Ave | A | 2024-01-14 |   | 21 | 6.56 | tbanks | 2023-11-29 |
| 13 | (binary) | 116-N | 116 | NB | School tripper AM, Victoria/Arlington to Magnolia/Jurupa | A | 2023-09-10 |   | 8 | 2.19 | tbanks | 2023-08-09 |
| 14 | (binary) | 116-S | 116 | SB | School tripper PM, Magnolia/Jurupa to Victoria/Arlington | A | 2023-09-10 |   | 8 | 2.19 | tbanks | 2023-08-09 |
| 15 | (binary) | 15-S | 15 | SB | Chicago/MLK to Canyon Crest/Central | R | 2019-09-08 | 2025-08-24 | 0 | 2.07 | tbanks | 2025-07-16 |

… (1 more rows in the original file)

**Table: street\_centerline** (207 rows)

| fid | geom | seg\_id | street\_name | from\_street | to\_street | func\_class | edit\_by | edit\_date |
|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 4001 | University Ave | Market St | Lemon St | ART | gboudreaux | 2023-10-04 |
| 2 | (binary) | 4002 | University Ave | Lemon St | Lime St | ART | gboudreaux | 2023-10-04 |
| 3 | (binary) | 4003 | University Ave | Lime St | Vine St | ART | gboudreaux | 2023-10-04 |
| 4 | (binary) | 4004 | University Ave | Vine St | Park Ave | ART | gboudreaux | 2023-10-04 |
| 5 | (binary) | 4005 | University Ave | Park Ave | Kansas Ave | ART | gboudreaux | 2023-10-04 |
| 6 | (binary) | 4006 | University Ave | Kansas Ave | Chicago Ave | ART | gboudreaux | 2023-10-04 |
| 7 | (binary) | 4007 | University Ave | Chicago Ave | Cranford Ave | ART | gboudreaux | 2023-10-04 |
| 8 | (binary) | 4008 | University Ave | Cranford Ave | Iowa Ave | ART | gboudreaux | 2023-10-04 |
| 9 | (binary) | 4009 | University Ave | Iowa Ave | Canyon Crest Dr | ART | gboudreaux | 2023-10-04 |
| 10 | (binary) | 4010 | Market St | University Ave | Tenth St | ART | gboudreaux | 2023-10-04 |
| 11 | (binary) | 4011 | Market St | Tenth St | Twelfth St | ART | gboudreaux | 2023-10-04 |
| 12 | (binary) | 4012 | Market St | Twelfth St | Fourteenth St | ART | gboudreaux | 2023-10-04 |
| 13 | (binary) | 4013 | Magnolia Ave | Fourteenth St | Prospect Ave | ART | gboudreaux | 2023-10-04 |
| 14 | (binary) | 4014 | Magnolia Ave | Prospect Ave | Ramona Dr | ART | gboudreaux | 2023-10-04 |
| 15 | (binary) | 4015 | Magnolia Ave | Ramona Dr | Terracina Dr | ART | gboudreaux | 2023-10-04 |

… (192 more rows in the original file)

**Table: pattern\_stop** (232 rows)

| fid | pattern\_id | seq | stop\_id | timepoint |
|---|---|---|---|---|
| 1 | 10-S | 1 | 2001 | 1 |
| 2 | 10-S | 2 | 2002 | 0 |
| 3 | 10-S | 3 | 2003 | 1 |
| 4 | 10-S | 4 | 2004 | 1 |
| 5 | 10-S | 5 | 2005 | 0 |
| 6 | 10-S | 6 | 2006 | 0 |
| 7 | 10-S | 7 | 2007 | 0 |
| 8 | 10-S | 8 | 2008 | 0 |
| 9 | 10-S | 9 | 2009 | 0 |
| 10 | 10-S | 10 | 2010 | 0 |
| 11 | 10-S | 11 | 2011 | 0 |
| 12 | 10-S | 12 | 2012 | 1 |
| 13 | 10-S | 13 | 2013 | 0 |
| 14 | 10-S | 14 | 2014 | 0 |
| 15 | 10-S | 15 | 2015 | 0 |

… (217 more rows in the original file)

**Table: stop\_amenity** (247 rows)

| fid | asset\_tag | amenity\_type | stop\_id | status | condition | placed\_date | remarks | edit\_by | edit\_date |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BEN-0342 | BEN | 2001 | I | G | 2012-03-14 |   | gboudreaux | 2024-03-06 |
| 2 | BEN-0343 | BEN | 2006 | I | F | 2024-10-02 |   | tbanks | 2025-03-19 |
| 3 | BEN-0344 | BEN | 2008 | I | G | 2021-08-11 |   | tbanks | 2025-03-19 |
| 4 | BEN-0345 | BEN | 2011 | I | G | 2023-05-17 |   | tbanks | 2024-10-09 |
| 5 | BEN-0346 | BEN | 2012 | I | P | 2015-06-02 |   | tbanks | 2025-03-19 |
| 6 | BEN-0349 | BEN | 2014 | I | P | 2016-10-19 |   | gboudreaux | 2024-03-06 |
| 7 | BEN-0350 | BEN | 2016 | I | G | 2021-08-11 |   | gboudreaux | 2024-03-06 |
| 8 | BEN-0353 | BEN | 2020 | I | G | 2021-08-11 |   | gboudreaux | 2024-03-06 |
| 9 | BEN-0354 | BEN | 2024 | I | G | 2015-06-02 |   | gboudreaux | 2024-03-06 |
| 10 | BEN-0357 | BEN | 2025 | I | F | 2023-05-17 |   | tbanks | 2024-10-09 |
| 11 | BEN-0359 | BEN | 2029 | I | G | 2023-05-17 |   | tbanks | 2024-10-09 |
| 12 | BEN-0360 | BEN | 2031 | I | F | 2016-10-19 |   | tbanks | 2024-10-09 |
| 13 | BEN-0361 | BEN | 2033 | I | G | 2016-10-19 |   | gboudreaux | 2025-03-19 |
| 14 | BEN-0364 | BEN | 2037 | I | G | 2012-03-14 |   | tbanks | 2025-03-19 |
| 15 | BEN-0367 | BEN | 2038 | I | G | 2018-04-25 |   | tbanks | 2025-03-19 |

… (232 more rows in the original file)

**Table: dom\_code** (34 rows)

| fid | domain | code | description |
|---|---|---|---|
| 1 | status | A | Active |
| 2 | status | T | Temporarily closed |
| 3 | status | R | Retired |
| 4 | direction | NB | Northbound |
| 5 | direction | SB | Southbound |
| 6 | direction | EB | Eastbound |
| 7 | direction | WB | Westbound |
| 8 | position | NS | Nearside |
| 9 | position | FS | Farside |
| 10 | position | MB | Midblock |
| 11 | ada\_status | Y | Meets landing pad requirement |
| 12 | ada\_status | N | Does not meet |
| 13 | ada\_status | U | Not measured |
| 14 | pad\_surface | CON | Concrete |
| 15 | pad\_surface | ASP | Asphalt |

… (19 more rows in the original file)

**Table: edit\_log** (20 rows)

| fid | edit\_date | editor | table\_name | record\_id | action | fields\_changed | source\_ref | note |
|---|---|---|---|---|---|---|---|---|
| 1 | 2025-07-16 | tbanks | bus\_stop | 2167 | RET | status, date\_retired, remarks | SC 25-3 item 7 |   |
| 2 | 2025-07-16 | tbanks | bus\_stop | 2116 | RET | status, date\_retired, remarks | SC 25-3 item 8 | Route 15 ended |
| 3 | 2025-07-16 | tbanks | route\_pattern | 15-S | RET | status, end\_date | SC 25-3 item P1 | Stop list removed |
| 4 | 2025-07-16 | tbanks | route\_pattern | 15-N | RET | status, end\_date | SC 25-3 item P1 | Stop list removed |
| 5 | 2025-07-16 | tbanks | route\_pattern | 10-S | MOD | stop list, eff\_date | SC 25-3 item P2 |   |
| 6 | 2025-07-16 | tbanks | route\_pattern | 10-N | MOD | stop list, eff\_date | SC 25-3 item P2 |   |
| 7 | 2025-07-16 | tbanks | route\_pattern | 13-S | MOD | stop list, eff\_date | SC 25-3 item P3 |   |
| 8 | 2025-07-16 | tbanks | route\_pattern | 13-N | MOD | stop list, eff\_date | SC 25-3 item P3 |   |
| 9 | 2025-12-02 | tbanks | bus\_stop | 2200 | ADD | all | SC 26-1 item 1 | New pole |
| 10 | 2025-12-02 | tbanks | bus\_stop | 2201 | ADD | all | SC 26-1 item 2 | New pole |
| 11 | 2025-12-02 | tbanks | bus\_stop | 2202 | ADD | all | SC 26-1 item 3 | New pole |
| 12 | 2025-12-02 | tbanks | bus\_stop | 2108 | MOD | status, remarks | SC 26-1 item 4 | Gas main work |
| 13 | 2025-12-02 | tbanks | bus\_stop | 2073 | RET | status, date\_retired, remarks | SC 26-1 item 5 |   |
| 14 | 2025-12-02 | tbanks | bus\_stop | 2083 | RET | status, date\_retired, remarks | SC 26-1 item 6 |   |
| 15 | 2025-12-02 | tbanks | bus\_stop | 2203 | ADD | all | SC 26-1 item 7 | New pole |

… (5 more rows in the original file)

**Table: release\_info** (3 rows)

| fid | release | service\_change | effective\_date | active\_stops | temp\_closed | retired\_stops | active\_patterns | installed\_amenities | status | closed\_by | closed\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025-08 | SC 25-3 | 2025-08-24 | 183 | 0 | 16 | 14 | 237 | READY | tbanks | 2025-07-18 |
| 2 | 2026-01 | SC 26-1 | 2026-01-11 | 183 | 1 | 19 | 14 | 241 | READY | tbanks | 2026-01-08 |
| 3 | 2026-05 | SC 26-2 | 2026-05-10 |   |   |   |   |   | OPEN |   |   |
