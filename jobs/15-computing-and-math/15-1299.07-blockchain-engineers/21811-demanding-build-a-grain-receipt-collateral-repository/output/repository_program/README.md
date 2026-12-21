# Running the repository program

`build_repository.py` needs Python 3.9 or later and one package: `pip install openpyxl`.

## Each month

1. Wait until the Record Cut-off for the month has passed: 12:00 noon Central on the third Business Day after the Measurement Date.
2. Take the extracts, all complete to the same time. Put them in a new folder with the Bank's new ledger. Keep the file name beginnings shown below.
3. Run the program against the **same master file** as last month:

```
python3 build_repository.py \
  --inputs  extracts/2026-09 \
  --master  registry_master.db \
  --release verdigris_collateral_repository.db \
  --extract-time "2026-09-04 06:00" \
  --statement 2026-08-31
```

Repeat `--statement` for more than one date. Leave it out to refresh the repository without making a statement.

| File name | When needed |
|---|---|
| `wbr2_getlogs*.json` | Every month. Whole ledger, first block to latest |
| `elevator_wms_receipts*.csv` | Every month |
| `warehouse_licence_standing*.csv`, `participant_accounts*.csv` | Every month. Whole record, old entries included |
| `*pledged_receipts_ledger*.xlsx` | Every month. Same layout as July: a `Pledged` sheet with its date in row 2, `Loans`, `Posted prices` |
| `wbr1_block_archive*.jsonl`, `wbr1_listener_capture*.jsonl`, `registry_event_interface*.json` | First run only. WBR-1 is closed |

The August 2026 release was made with all the files in one folder, `--extract-time "2026-08-10 06:00"`, `--statement 2026-06-30` and `--statement 2026-07-31`.

## What may leave the Registry

Only the file named by `--release`. It holds only receipts the Bank is or has been Holder of Record of, and withholds names as clause 6 requires. The program scans it before writing it and refuses if it finds anything it should not.

**Never send the master file.** It holds every raw extract. The same goes for the optional `--internal` file, which shows every receipt and every name for the Registry's own use. Back up the master file after each run and keep it six years (clause 3.2).

## How statements stay reproducible

- The master file only grows. The input files themselves are kept inside it.
- A statement counts only what was recorded by its Record Cut-off.
- Each statement is stored with a SHA-256 checksum. Every run recomputes all of them and stops if one differs.
- Once a statement is made, a price or principal restated in a later ledger is reported on screen and not used for that date.

## If it stops

A `STOPPED` message means nothing was changed and no file was written. The message says what was found. The usual ones:

| Message | What to do |
|---|---|
| Record Cut-off is later than the extracts | Take fresh extracts after the cut-off |
| Loaded earlier, is missing from ... | The WBR-2 extract is not complete. Take it again |
| ... was X when first loaded and is Y in the new extract | A past record has been changed at source. Find out why; do not edit the master file |
| WBR-2 quantity differs ... in a way not yet understood | Look at the receipt before going on |
| The Bank has not supplied prices and principal | Ask the Bank for them |
| RELEASE REFUSED | Do not release. Find what would have been disclosed |

Reading the repository: open the `read_me` table in it, or see `position_query.sql`.
