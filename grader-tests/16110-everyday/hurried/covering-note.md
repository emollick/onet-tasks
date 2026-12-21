Agnieszka,

The SHIPMENT_EVENT scripts and design sheet are ready for Homer's FRTTST run. **I had no Oracle database here, so none of the scripts has been run or even compiled.** Thursday's run is their first test, and it should include the backout. The plans in the sheet are what I expect to see, not measurements.

**What changes**
- **Partitions:** the table is split by month on EVENT_DTM, converted online while inserts continue. Oracle creates each new month itself.
- **Purge:** it now drops whole months. The first run on September 13 removes March to August 2024, about 56 million rows, and leaves 25 partitions.
- **Indexes:** there are eight, the DBS-014 limit. Six are new and two are kept. Together they come to about 27 GB, against 38 GB today.
- **Dock board:** it reads one day at a terminal in place of the whole table, and uses a temporary table that is safe with pooled connections. Procedure names and parameters are unchanged.

**What to know before September 13**
1. **The purge can't be undone.** The backout keeps every row written since the deploy, but purged rows don't come back.
2. **Retention is already overdue.** March, April and May 2024 are past the 60-day limit, and June 2024 passes it on August 30. Records may want to know.
3. **Timing is unknown.** I set 4 a.m. as the point to cancel if the conversion hasn't finished. Please adjust it once Homer has times from FRTTST.
4. **Keep the freed space.** The backout needs 45 GB in OPS_DATA and 42 GB in OPS_IDX, so nobody should reuse it until you accept the change.
5. **Dock board connections:** recycle the pool after script 03, and before any backout. Otherwise users can get a one-time error.
6. **Standby:** the change writes at least 75 GB of redo, so Homer should check archive space first.

**Please confirm with the LoadPoint application owner:** are appointments ever booked more than 45 days ahead, for example by a direct load? The board now looks back 46 days for bookings, so an earlier one would not show.

I put Ethan down as author and dated everything August 19.

Files are in output/:
- 01_convert.sql
- 02_indexes.sql
- 03_packages.sql
- 04_purge_and_checks.sql
- 90_backout.sql
- SHIPMENT_EVENT_design_sheet.docx
