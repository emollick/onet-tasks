# perf_results.db

SQLite. One place for the results of every DockLine load run, so runs can be compared without going back to the raw files. Raw files stay on `\\hmf-qa\perf`; only the step results go in here.

Kept by: QA (Julie Cook). Last updated September 17, 2026.

## Tables

| Table | One row for each | Notes |
|---|---|---|
| `run` | load run | `run_id` is `R-` plus year and month, such as `R-2026-09` |
| `run_step` | load step in a run | `hold_start` and `hold_end` are local Missoula time. `hold_minutes` is net of any excluded time; say what was excluded in `note` |
| `txn` | DockLine transaction | `jmeter_label` is the label in the `.jtl` file |
| `step_result` | transaction in a step | see below |
| `step_resource` | server and metric in a step | `cpu_pct` for each server, `connections` for DLDB01; average and maximum over the hold |
| `requirement` | requirement in a version of HMF-IS-0417 | earlier versions stay in. `applies_to`, `measure` and `unit` are free text; use the existing words where they fit |

## Working out step_result

- Use samples that **start** inside the hold period, less any excluded time. `timeStamp` in the `.jtl` is the start of the sample, in epoch milliseconds (UTC).
- Labels starting `00_` are sign-in and token calls. They are not loaded.
- `samples` is all samples, `errors` is those with `success` = false, `error_pct` is errors / samples x 100, to 2 decimals.
- `avg_ms`, the percentiles and `max_ms` come from successful samples only.
- Percentiles are nearest rank: sort ascending, take the value at position ceiling(p x n).
- `per_hour` is successful samples / `hold_minutes` x 60.
- There is no row for all transactions together. Add up `samples` and `errors` when you need a total.

## Comparing runs

Compare by `virtual_users`, not by `step_no`. The steps have not always been the same.

## Please

- Do not change rows from earlier runs.
- POD upload has been in the script since June 2026. There is nothing for it in `R-2026-03`.
