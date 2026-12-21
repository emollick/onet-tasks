Paul, release 4.2 of the usage mart now passes all 25 cases and ties to Anna's register. I marked the Release tab Y for Friday, subject to Anna's review of the log.

| | Cycle 1, as Samuel left them | Cycle 2, corrected |
|---|---|---|
| Anna's 25 cases | 10 passed, 15 failed | 25 passed |
| 3 cases I added | 3 failed | 3 passed |
| Net billed, year to date | $156,957.69 | $163,160.94, equal to the register |
| Largest gallon difference from the register, any property and period | 7,448,873 | 0.1 |

**Defects:** there were 11, all corrected and closed. Nine are in `02_load.sql` and two are in `03_views.sql`. `01_tables.sql` is unchanged. Nothing was adjusted to make a number tie. I also recalculated usage from the spec separately from the scripts, and it matches the corrected mart.

**For Anna:**
- T10 failed for two separate reasons: the superseded read was kept (D03), and the rollover amount was wrong for a 5-dial register (D04). Correcting only one of them still fails the case.
- The amounts in the Effect column are for each defect alone, with the other ten corrected, so they won't add up to the cycle 1 differences.

**Added cases:**
- **T26:** the latest read is the one kept.
- **T27:** gallons on the CUFT meters.
- **T28:** the vacant-unit view, which was empty before.

**One change in how the build behaves:** the old script treated any unit of measure it didn't recognize as gallons, which is how the 14 CUFT meters at P-1063 were understated. A unit that isn't in spec 3.5 now stops the build, and the previous mart stays as it was. If a new unit ever appears in staging, the nightly run will fail until it is added to the spec and the script.

**Your comparison run:** you can use an empty mart file or an existing 4.2 one. I also built over a file that already had doubled invoices, and it came out the same as a fresh build.

The run dates and change log lines are dated September 15, under Ruth's name.

Files are in output/:
- 01_tables.sql
- 02_load.sql
- 03_views.sql
- test_log_r42.xlsx
