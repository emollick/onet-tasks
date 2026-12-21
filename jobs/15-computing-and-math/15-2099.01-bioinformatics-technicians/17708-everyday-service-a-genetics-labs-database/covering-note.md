Hi Ruth,

The March service is ready for Saturday. On a copy of last night's backup, `integrity_check` says ok and `foreign_key_check` returns nothing. All 60 Virgin River plates now return wells in the Plate review lookup.

**What went wrong**
- The February 21 load stopped partway and was rerun from the start, so 3,500 wells went in twice.
- The well index was off during both loads, so it had no Virgin River wells in it. That is why Hannah's pages were empty.

**What the script does**
- It deletes the 3,500 second copies, which were identical to the first.
- It points 333 wells at their merged extractions and puts 54 wells on hold.
- It clears 7,734 `app_event` rows and drops `stg_vra_plates`. `stg_mb_2603` stays because its load is still open.
- It swaps three repeat indexes for three that the slow screens need.
- The file goes from 12.61 MB to 9.05 MB.

**Screen times**

I used the searches in the slow log, with both versions on my machine:

| Screen | Before, typical (slowest) | After, typical (slowest) |
|---|---|---|
| Project board | 1.8 s (2.3 s) | 4 ms (5 ms) |
| Site history | 0.65 s (1.1 s) | 4 ms (6 ms) |
| ASV browser | 2.0 s (3.2 s) | 3 ms (3 ms) |
| Freezer rack map | 1.1 s (1.3 s) | 1 ms (1 ms) |

These are database times only. The lab box is slower (its log shows up to 9.9 s), but all four should still open well under 500 ms.

**Wells on hold, for Hannah**

Six extraction numbers are in neither the extraction table nor the merge list. Each covers the same three wells on three plates:

| Extraction | Wells | Plates | Sample to check first |
|---|---|---|---|
| 7221 | E04, E05, E06 | VRA_220829_07, VRA_220913_08, VRA_220928_09 | VRA-22-0072 |
| 7281 | F10, F11, F12 | VRA_221128_13, VRA_221212_14, VRA_221227_15 | VRA-23-0002 |
| 7296 | C10, C11, C12 | VRA_230111_16, VRA_230126_17, VRA_230210_18 | VRA-23-0017 |
| 7448 | A04, A05, A06 | VRA_231009_34, VRA_231023_35, VRA_231107_36 | VRA-23-0169 |
| 7570 | D10, D11, D12 | VRA_240405_46, VRA_240422_47, VRA_240506_48 | VRA-24-0045 |
| 7642 | B07, B08, B09 | VRA_240819_55, VRA_240902_56, VRA_240917_57 | VRA-24-0117 |

The last column is a lead, not a match. Those are the only six Virgin River samples with no extraction, and they fit the gaps in the numbering. The notebooks need to confirm them. 23 of the 54 wells are detections, and none of the 54 will show on the plates or in exports while on hold.

**Please redo after Saturday**
- **Full exports:** the ones mboyd ran on February 27 and March 13 have no Virgin River wells in them.
- **Site history:** detection counts for Virgin River sites have been wrong since February 21. Some were doubled, and merged tubes showed zero.

**Running it on Saturday**
- Stop the app and take a fresh copy first.
- The script prints some failures at the start, which is expected. If it stops before "Repair committed", nothing has changed.
- It finds its rows from the data. I tested it with an extra plate added, and it ends by listing every well it put on hold.
- I tested on SQLite 3.45.1, and the lab box has 3.40.1. I expect no difference, but I couldn't test that version here.
- I dated the serviced copy March 16. The live file will get Saturday's date.

Files are in output/:
- service_2026-03.sql
- tinaja_2026-03-16_serviced.db
