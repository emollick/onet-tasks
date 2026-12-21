# Schedule B numbers: how to run

Python 3.9 or later, with `openpyxl` and `PyYAML` (`pip install openpyxl pyyaml`).

    python3 run.py

Reads `../../inputs`, rebuilds `../capability.sqlite` and `../memo_numbers.csv`, and prints every number.
Takes about a minute. Other folders: `python3 run.py <inputs folder> <output folder>`.
The storm model uses fixed random seeds, so a second run gives the same numbers.

It stops with `CHECK FAILED` if the exports disagree with each other (time zones, carrier records
against our call records, house counts).

| File | What it does |
|---|---|
| `run.py` | Build, checks, every number. Schedule B limits are typed in at the top, from the PDF. |
| `load.py` | Reads the exports and the grower list. All times are stored in UTC. |
| `schema.sql`, `views.sql` | Tables; then farm alarms, months, storms, trunk load, lost messages, lost-house times. |
| `simulate.py` | The dispatcher and trunk in a storm. |
| `sample_queries.sql` | Queries to start from. |

`memo_numbers.csv` (also table `result`) lists each memo number with its basis and the table or view behind it.
`sim_result` has every storm that was modelled.

## Next customer

1. Fresh exports: put them in an inputs folder under the same names.
2. Grower list: `load_prospect()` in `load.py` reads the Harpers Ford layout. Change the column names there if
   the new list differs. The `prospect_*` tables are keyed by customer, so lists can sit side by side.
3. In `run.py`: `CUSTOMER`, `GROWER_LIST`, `REQUIREMENTS`, the design event, and the 3- and 10-minute limits
   (180 and 600 seconds, also in `views.sql`).
4. Sections 4 and 5 of the storm model are about Harpers Ford's duty phones and wired farms. Rewrite those.

## How the main things are counted

- **Farm alarm:** one gateway incident. Starts at the first house's alarm time less its controller delay.
  Left out if it ended in under 3 minutes.
- **First ring:** the carrier's ring time. Before the March 24 cutover there is no carrier record, so call start
  plus 3 seconds, unless the call was busy or failed.
- **Dead controller clocks (12 alarms):** start worked back from arrival time.
- **Lost message:** a hole in a controller's message count. Resends are not counted twice. A message lost at
  the very end of a count cannot be seen.
- **Storm model:** 500 storms per set-up. Pick-up rates come from all our calls since September 2025, call lengths
  from calls since the shorter message went live on June 9. A phone already on one of our calls is busy.
  A set-up passes when at least 95 storms in 100 meet the line. With the real arrivals and answers of
  August 27 it gives 407 refused calls and 20 late farms; the real day had 362 and 24.
