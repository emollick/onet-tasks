Roger,

`namelist.wps`, `namelist.input` and the run schedule workbook are ready. All four chains fit the dates and the allocation. WRF and WPS are not installed here, so I checked only that both namelists read cleanly in Fortran. I suggest Lars does a short start with real.exe and wrf.exe before the closure on 25 September.

| | Planned | Limit |
|---|---|---|
| Jobs | 4 chains of 22 three-month jobs | 4 running at once |
| Longest job | 16.8 h | 19.2 h |
| Last finish | Thu 15 Oct, 07:54 | Fri 30 Oct |
| Core-hours | 141,235 | 180,000 |
| Storage | 13.5 TB | 20 TB |
| D02 to basin | 203.8 km | 200 km |
| D01 to D02 | 600 km | 600 km |

- **Domains:** D01 is 154 × 161 points and D02 is 160 × 181, centered on 37.50° N, 80.925° W. I measured clearances on the model grid. Over the ground, the 600 km is about 598 km to the north and south, and the workbook says so.
- **Run time margin:** Run times are scaled from one pilot day plus the plan's 5 percent. Jobs would exceed the planning limit if they ran 14 percent slower. The core-hours would run out at 27 percent slower. Time for real.exe is not included, because the pilot files do not show it.

**For Lars**
- **D02 input:** `namelist.wps` now covers the full period for D02. The pilot had only the start time, but the 6-hourly surface updates need every time.
- **Settings the launcher leaves alone:** These are set to hold for every job.
  - `run_days` is 0, so the end date controls each job.
  - Restarts are written daily, because jobs last 90, 91 or 92 days.
  - Nudging runs to 50,000 h, beyond the longest chain (48,240 h).
- **Restart clean-up:** Old restart sets must be deleted as the jobs run. Keeping them all would add 8.8 TB and exceed the 20 TB.
- **Run directories:** Each chain needs its own. Chains A and B overlap from April to September 2015, and CTL and PGW use the same file names.
- **File names after a restart:** I expect the first wrfout and wrfhrly files of each restarted job to begin one output interval after 00 UTC. No data are lost, but scripts that look for 00:00 names should allow for it.

**To settle before 28 September**
1. Who adds the warmer-climate changes to the met_em files, and by when? Both PGW chains are planned to start at 06:00 that day.
2. Will Homer charge the met_em files to the project? His notice says input is not charged, but it puts them under `/project/26-0417`. My rough figure with all input charged is 18 TB, still inside the limit.
3. Is Debra content with the Noah-MP vegetation option? As I understand it, the pilot setting (`dveg = 4`) does not use the 6-hourly vegetation fraction, and Noah-MP computes its own albedo. I kept it, because the plan says options as in the pilot.

The workbook is ready to send to Ms. Reynolds. It includes a domain map and a list of every setting changed from the pilot, with its plan section.

Files are in output/:
- namelist.wps
- namelist.input
- 26-0417_Run_Schedule.xlsx
