Silvia,

`prekit.zip` is ready, with the program, `prekit.ini`, the unit tests and the three files for January 15. Asset 2176 matches Daniel's worked example column by column, and so does tote R3-10. I also recalculated every stop, pick and tote with a separate script, and everything agreed.

**Last night's poll**

41 machines were due today: 23 SERVICE, 13 SKIP and 5 EXCEPTION. The drivers count the exceptions by hand:

| Tote | Asset | Reason | What happened |
|---|---|---|---|
| R2-12 | 2153 | BAD_READ | The call dropped partway and there was no retry |
| R3-04 | 2162 | NO_READ | The modem sent a stored read from January 11 |
| R4-04 | 2188 | NO_BASELINE | Refurbished January 14; the handheld has not synced yet |
| R4-07 | 2199 | NO_READ | Nothing came in |
| R4-13 | 2214 | COUNTER_BACK | Nearly every counter is below last service, so the board was probably swapped or cleared |

For Dakota:
- **Near misses:** 2194 (34.9%) and 2123 (34.5%) are skips just under the 35% line.
- **Unmapped selection:** 2124 has sold 9 from selection 160, which is not in the planogram.
- **Strawberry Pop-Tarts:** they are out with no substitute, so they print as SHORT on 2116, 2181, 2189 and 2205.

**Before Monday night**
1. Set the folders in `prekit.ini`. I didn't know your paths, so it looks for the poll and the four exports in a folder called `input` beside the program.
2. Run it once on the warehouse PC and print one route from Excel. I ran it on Python 3.12, but on Linux, and checked the pages in LibreOffice, not in Windows or Excel. The sheets come to 28 letter pages.

Task Scheduler settings are in `--help`.

**One question for Dakota and Daniel**

Should a product change still count as a changeover if a par change follows it before the next service? As written, the rule compares only the last two planogram rows, so the driver would not be told to pull the old product. I kept the rule as signed, and the log warns when this happens. It does not affect these files.

**Where the rules left room**
- A need of 0 is flagged HOLD.
- If a substitute is also out, the column is SHORT.
- A SKU missing from `products.csv` is treated as OUT and logged.

If you open the picks file by double-clicking, Excel shows selection 01 as 1. The file itself is correct.
