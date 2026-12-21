# sysdata: how it works

Oscar Ross, last touched 2 Feb 2026

SQLite file that holds job history, interface volumes and server samples so we can
answer "what can it take / what does it do now" without going back to three
different tools. I started it on Monday 3 November 2025, so November is short by two days.
`.schema` shows the layout.

## Where the data comes from

Anita Vega's team drops three CSVs. They kick off at 5:45 am on the 1st and reach
back to 6 pm the evening before the month starts, so there is always some overlap with what is already loaded.
Where a row is already there, the later extract wins (the last hour of each extract is
only part of an hour, the next one has the full figure).

| File | Table | Key | Times in the file |
|---|---|---|---|
| job_history_YYYYMM.csv | job_run | RunNo | Eastern, local clock |
| iface_hourly_YYYYMM.csv | interface_hour | interface + hour | UTC |
| host_perf_YYYYMM.csv | host_hour | host + hour | UTC |

Everything is stored in UTC. Everything is reported in Eastern. It has all been EST
so far, but the clocks change on 8 March.

- `Route` in the interface file goes through `interface_alias` to get the interface ID. Route
  names change when the integration team redeploys.
- If two routes for the same interface report the same hour, they are two parts of that hour.
  Add msgs, records and errors, weight avg_ms by msgs, take the larger max_ms and max_depth.
- Hours with no traffic are not in the interface file at all.
- Blank server samples mean the agent was down. Keep the row, leave the values null.
- One job_run row per attempt. Status is OK, FAIL or CANC (operator cancelled).
- Put a row in `load_log` for every file loaded.

## Ops day

Noon to noon, Eastern, named for the day it starts. The stream that cuts off at 6 pm Monday and
finishes Tuesday morning is Monday's. No stream on Saturdays or when the
DC is closed, though the backups still run.

## Definitions used in the monthly pull

**Interfaces and Hosts** go by local calendar month. **Batch and Stream** go by ops day.

- p95: nearest rank. Sort ascending, take the value at position ceil(0.95 x n). No interpolation.
- p95 hour records: over hours with traffic only.
- Peak hour: most records in one clock hour. Error rate: errors / records.
- Peak window (Hosts): hours starting 18:00 through 01:00.
- Memory %: against `host.mem_gb`. Hosts uses month-end disk figures = last sample in the month that isn't blank.
- Elapsed, finish times: successful attempts only. If a job ran OK twice on one ops day, the last one counts.
- First-attempt success: ops days where the job's first attempt ended OK / ops days it ran.
- Waves / Labels / Load plan complete: last finish among the WAVE / LABEL / ROUTE stage jobs.
- Stream start is ORDCUT's start. Stream end is the last finish among jobs with `in_stream = 1`.
- Latest finish (Batch) is latest relative to its own ops day, not the latest date.

## January

- **Integration upgrade, Sat 17 Jan, about 9:30 am.** MERCH_WMS_ORD comes through as
  MERCH_WMS_ORD2 from then on. Same interface (IF030). Both names show up in the 9 am hour.
- **New job WAVEDEL** from 12 Jan: "Wave build - deli", WAVE stage, in the stream.
- **wmsdb01 disk** went from 2,000 to 2,600 GB on the night of 14 Jan. The samples carry the allocated size.
- **Ice storm.** Stores loaded up 21-23 Jan and the DC was closed Sunday the 25th.
  On the 23rd routing was rebuilt after a good first build because roads were closing. All of that is real
  load, so it stays in. Carolyn wants to see it.
- 14 Jan, 2 pm: a vendor resent a big batch of ASNs. Also real, also stays in.
- DC was closed New Year's Day.
