Judith, Tammy, the Q4 database and the tie-out are done. All 19 completed jobs are posted through 12/31, and tract totals did not move from Q3. Stands have no gaps or overlaps and still match the tract lines.

**Tammy: harvest acres**
- Book from the Acres GIS column on the Harvest sheet. Stand before, type and origin year are on each row.

| Activity | Acres GIS | Acres reported |
|---|---|---|
| Final harvest | 391.1 | 406.0 |
| First thinning | 153.3 | 154.0 |
| Salvage | 3.1 | 3.0 |

- **LT-25-37, Coldwater:** this is the only row off by more than 5%. The cut measures 48.4 ac off the 12/18 Sentinel-2 scene, against the 60 ac contract number. I kept the 60 as reported acres and noted what it is.
- **CW-009:** 69.4 ac were cut. The 2.8 ac wet pocket is still standing, but it is under 5 ac, so it stays in the stand with a remark. The Acres sheet therefore shows all 72.2 ac as cutover; don't deplete from that figure.

**Judith and cruise crews: new stand numbers**

| Old stand | Now |
|---|---|
| SP-005 | SP-005 (not thinned, 40.9 ac), SP-025 (thinned, 60.6 ac) |
| SP-022 | SP-022 (uncut, 26.8 ac), SP-026 (cut, 62.9 ac) |
| WO-008 | WO-008 (uncut W end, 29.7 ac), WO-022 (cut, 36.8 ac), WO-023 (uncut E end, 24.1 ac) |
| TB-009 | TB-009 (uncut, 43.0 ac), TB-024 (cut, 39.9 ac) |
| CW-001 | CW-001 (uncut, 51.3 ac), CW-019 (cut, 48.4 ac) |
| TB-021 and TB-022 | TB-025 (planted as one block, 126.1 ac) |

- CW-012 is now typed PH, per Hector's cruise.
- The WO-009 beetle spot is a remark only.

**Judgment calls**
- SP-014 planting is not posted. It stays site-prepped until Q1, per Donald.
- I used 2026-01-12 as the edit date on everything. If you want the release date instead, it needs changing in `stands` and `edit_log`.
- Where new lines meet existing ones, I added a matching vertex to five neighbors: CW-004, SP-014, SP-021, TB-014 and WO-011. Their lines and acres did not change, so I did not log them as edits.

Files are in output/:
- LLT_Stands_2025Q4.gpkg
- LLT_TieOut_2025Q4.xlsx
