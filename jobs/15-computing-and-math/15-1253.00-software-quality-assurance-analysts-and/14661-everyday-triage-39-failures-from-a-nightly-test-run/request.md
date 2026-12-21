# Handover: nightly triage, run of Tuesday 12 May 2026

From: Tyler Bryant, QA, Shades Valley Motor Lines, Birmingham
To: whoever has the nightly from today

I moved to the driver app this morning. Last night was the first nightly on DockLine 4.18.0-rc2 and it went badly: 39 of 190 tests did not pass. Monday's run on rc1 had 4. I have not started on it.

Find out what broke each one. Hand back `triage_2026-05-12_rc2.xlsx`, filled in to the same layout as Monday's `triage_2026-05-11_rc1.xlsx` (the Routing tab stays as it is). Julia Wheeler takes it into the 14:00 triage call, and the people on the Routing tab work straight from it.

In the folder:

- `results_2026-05-12.xml`: test results
- `dockline-app_2026-05-12.log`: application log, from the deploy to the end of the run
- `deploy_2026-05-11.log`: Monday evening's deploy
- `dockline-qa_rev40.yaml`, `dockline-qa_rev41.yaml`: QA config under rc1 and rc2
- `rc1_to_rc2.patch`: every code change between the two builds
- Monday's triage workbook

How I keep it, and how I want it kept:

- One row per test that failed or errored. No grouping, no "various".
- A source is the thing that has to be corrected, not the message the test printed. Forty tests do not mean forty sources.
- If a test would still fail after its source is corrected, put the second source under Also.
- Evidence is a file and a line, a config key or a request ID. Someone should be able to open it and see it.
- "Correct before rerun" is the actual change: which key, which value, which line, which script.
- Where the files only point to a source and do not prove it, say so in that row and say what would settle it.
- If a source would follow the build into production, say so and copy Wanda Snyder.

Do not correct anything yourself. QA stays as it is until the call.

Tyler
