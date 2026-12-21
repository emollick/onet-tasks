Cheyenne,

The storm database and its data dictionary are done and ready for Alan. All 68 surveyed structures and outfalls, 63 pipes, 5 drainage areas and 180 cleaning log entries are in.

I don't have QGIS on this machine. I tested the file with GDAL, the library QGIS uses to read it: every layer, list and pick list opens, and values not on a pick list are refused. Alan should open it once in QGIS before it goes on the server, mainly to check the map symbols and drop-downs.

**Peggy's overdue list as of October 1: 14 structures.** I worked it out separately from the raw files and got the same 14.

| Outfall | Overdue |
|---|---|
| OF-001 | CB-4, CB-7 |
| OF-002 | CB-12, CB-16A |
| OF-003 | CB-19, CB-22, CB-26, TD-2 |
| OF-004 | CR-1, CB-27, CB-30, S4-11 (no old number or cleaning record) |
| OF-005 | CB-37, S5-03 (no old number) |

- **Running the list:** she opens `v_overdue_cleaning`. Each quarter she changes the date in `report_settings`.
- **CB-15:** it counts under OF-003, because the dye test showed it drains there.

**Pipes falling the wrong way: three.**
- CB-11 to MH-5 is off by 0.46 ft.
- CB-4 to MH-3 is off by 0.36 ft.
- MH-14 to CR-1 is off by 0.32 ft. This one is on the OF-004 main.

Seven other pipes have no slope, because S3-07 and S5-04 were never opened. Those two also have no inspection for this year, and the SWPPP requires one.

**Questions for Gerald, ideally before Peggy runs her list**
1. Has anything been cleaned since August 12? That is the last entry in his log, and the list assumes nothing has.
2. Is the "basin by scale house, no number" S5-03? I assumed so and marked it. S5-03 is overdue either way.
3. Where is the "wheel wash sump"? I couldn't match it, so the entry is kept without a structure.

CB-31 and CB-32 are in as removed, with their history but no map location. They never got crew tags, so their old numbers serve as their IDs. The other calls are on the dictionary's last tab, "Exceptions and calls", including two small questions for Lawrence and Pamela.

Files are in output/:
- EBMT_Storm.gpkg
- EBMT_Storm_data_dictionary.xlsx
