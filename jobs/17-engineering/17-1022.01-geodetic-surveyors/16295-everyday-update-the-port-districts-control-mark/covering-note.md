Theresa, `CRPD_Control_DB_2026Q2.xlsx` is ready: release 2026.2, dated July 10. All 21 visits, KG's final positions and heights, state plane values, the change log and the cover are in. The SC-07 pre-release checks pass.

**Arthur, for Slip 6:**
- **Came off ACTIVE:**
  - CRPD 13 and CRPD 35 are DESTROYED.
  - CRPD 22, CRPD 47 and CRPD 56 are on HOLD. CRPD 22 was good in April, but a loader hit it in June.
- **Went ACTIVE:** CRPD 41 was found again, and the four new marks are in.
- **Already off, now worse:** CRPD 28 went from HOLD to LOST after a second NOT FOUND.
- **Nearest ACTIVE marks:** SLIP 6 (CR-066) and CRPD 44 (CR-044), about 1,075 ft apart. Both have new 2026 positions and leveled heights.
- **Levels only:** CRPD 12 is still ACTIVE, but a new salt dome blocks the sky, so its `GPS_SUITABLE` is now N.

| Status | 2026.1 | 2026.2 |
|---|---|---|
| ACTIVE | 55 | 55 |
| HOLD | 5 | 6 |
| LOST | 1 | 2 |
| DESTROYED | 3 | 5 |
| Total | 64 | 68 |

**Kwame:**
- **New IDs:** CRPD 13 RESET is CR-065, SLIP 6 is CR-066, DOTY S is CR-067 and AVE O is CR-068.
- **New descriptions:** COE 22, CRPD 41 and CRPD 44 have complete new ones, plus the four new marks.
- **Please check CRPD 52.** It sits about 146 ft south of CRPD 12, so the salt dome is probably just north of it. Nobody visited it this quarter, so I left `GPS_SUITABLE` at Y.

**Tiffany:** Tabs, headers and column order are unchanged, and there are no formulas.

**Calls I made:**
- **TORRENCE height:** KG's new GNSS height (179.093 m) is loaded with `CURRENT` = N. The 1991 leveled height (179.090 m) stays current, per SC-07.
- **CRPD 17:** I corrected the stamping and year set from 1987 to 1978. The rubbing, the 1978 description and the original recovery record all agree.
- **State plane:** My method reproduces all 81 existing positions exactly. If someone checks the new rows with software using the stock EPSG:3435 definition, some northings may differ by 0.001 ft because of a rounded latitude of origin in that definition.
