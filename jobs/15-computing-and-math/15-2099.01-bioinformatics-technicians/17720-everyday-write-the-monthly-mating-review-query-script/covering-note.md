Kathryn,

The script and the November workbook are ready. I ran it on Python 3.11 against last night's snapshot, which it opens read-only. A separate rebuild of all three tabs from the database matched it row for row.

**Bull codes it couldn't match (for Linh)**

These are from all services in the 120-day window, in the nine enrolled herds:

| Code | Services | Herds |
|---|---|---|
| 083HO12092 | 1 | H119 |
| 083JE04079 | 5 (1 as embryo sire) | H112, H137 |
| 583JE04079 | 1 | H112 |
| 097HO12965 | 4 | H103, H107, H119 |
| 597HO12965 | 2 | H108, H137 |

The two JE04079 codes look like one bull's conventional and sexed codes, and so do the two HO12965 codes. If so, that's three bulls to load, but Linh should confirm.

**One to settle before the reps go out:** H119 tag 3386 carries HH3, and her latest service (October 11) was to 097HO12965. She isn't on the At-risk tab because we have no results for that bull. If Linh loads him and his published results this week, rerun on the next snapshot.

**November workbook**

| Tab | Rows | Breakdown |
|---|---|---|
| Carriers | 218 | All Carrier, none Affected |
| At-risk services | 16 | 11 pregnant, 5 not confirmed |
| Needs sample | 104 | 73 never sampled, 12 in lab, 11 ID hold, 8 resample |

**For Astrid**
- **Angus bulls:** 15 carrier females were last bred to one of three Angus bulls with no published results. They aren't on the At-risk tab, but the script lists them on screen.
- **Preg checks:** only checks dated after the service count toward it.

**For Dennis**
- The usage note is at the top of the script. It needs only openpyxl, not pandas.
- If he runs it for specific herds, the codes are added to the file name, as in Linh's October file.
- A herd code that is mistyped or not enrolled stops the run with a message.
- I tested switching on HH7 in a copy of the database, and it needed no script change.

**Enrollment changes coming up**
- H144 joins December 1, so it will appear in the December run.
- H121's enrollment ends December 31, so it will drop out in January. If they're renewing, the end date needs updating before then.

Files are in output/:
- mating_review.py
- mating_review_2026-11-16.xlsx
