# Chippewa Bend receipts dashboard: month-end run

Builds one HTML file from the month's files. Needs Python 3 with openpyxl, both already on `mrl-ops-01`. No network.

## Each month

1. After midnight Central on the last day, put these in `inputs/` beside the script (create the folder the first time):

   | File | What to do |
   |---|---|
   | `receipt_events_chippewa_bend.csv` | Replace with a fresh full export, deployment to now. Pull it after the month has closed. |
   | `contract_state_YYYY-MM-DD.json` | Add the one for the last day of the month, e.g. `contract_state_2026-11-30.json`. Same layout as October's, read at the last block before midnight Central (05:59:55Z or so in winter, 04:59:55Z in summer). Leave last month's in place and the opening is checked too. |
   | `chippewa_bend_reference.xlsx` | Add a sheet named `Bids YYYY-MM-DD` with the closing bids for the month, laid out like October's, and put the same date in its title row. Add any new members or wallets to Accounts, and any license changes to Facilities as a new line with its effective date. |

2. Run it for the month being reported:

       python3 build_dashboard.py 2026-11

   It writes `Chippewa_Bend_Receipts_2026-11.html` in the current folder. `--inputs DIR` and `--out DIR` change the folders.

3. Compare the opening line on screen with last month's closing, read any `CHECK:` lines, open the page, and send only the HTML file. The workbook and the export identify members.

Nothing in the script needs editing from month to month. The trend always shows the last 13 month-ends.

## If it says STOPPED

Nothing was written. The message says what to fix. The usual ones:

- **Replay does not match the contract.** The export is incomplete or was pulled too early. Pull it again. If it still differs, ask Daniel.
- **Holders are not in the Accounts sheet.** A new member or a new phone. Add the address, type and member number.
- **No Bids sheet for the month**, or its title carries another date. Old bids are never reused.
- **Not the last block before midnight Central.** The state file was read at the wrong block.

## How the numbers are made

- Repeated rows are dropped on `tx_hash` + `log_index`, and events replay in block order, then log index.
- Months close at midnight Central, daylight saving included.
- A void (reason 3) and the receipt issued in the same transaction both go to Corrections, each in its own location and commodity.
- Capacity is the license line in force at month-end, plus temporary storage if month-end falls inside its approval dates.
- Pledged value is bushels times the posted bid at the receipt's location, rounded to the cent on each receipt. A pledged receipt with no posted bid is left out of the value, and both the page and the script say so.
- Age is month-end minus the date on the receipt.
- The build fails if a member name or a ledger address would appear in the page.

Files to keep together: `build_dashboard.py`, `dashboard_template.html`, `millrace_logo.svg`.
